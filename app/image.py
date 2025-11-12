import base64
import io

from PIL import Image

from app.prompts import system_prompt_for_image
from app.utils import llm_client


def process_image(image_path, max_size=(2048, 2048), include_prefix=True):
    """
    Reads an image, resizes it while preserving aspect ratio, and converts to base64 PNG string

    Args:
        image_path (str): Path to the image file
        max_size (tuple): Maximum dimensions (width, height)
        include_prefix (bool): Whether to include the data URL prefix

    Returns:
        str: Base64 encoded PNG image with or without data URL prefix
    """
    try:
        # Try to open the image with PIL (supports many formats)
        image = Image.open(image_path)

        # Check if image needs resizing
        width, height = image.size
        if width > max_size[0] or height > max_size[1]:
            # Calculate the resize ratio
            ratio = min(max_size[0] / width, max_size[1] / height)
            new_size = (int(width * ratio), int(height * ratio))
            image = image.resize(new_size, Image.LANCZOS)
            print(f"Image resized to {new_size[0]}x{new_size[1]}")
        else:
            print(f"No resizing needed. Image size: {width}x{height}")

        # Convert to PNG and then to base64
        buffered = io.BytesIO()

        # Handle transparency for different image formats
        if image.mode in ("RGBA", "LA") or (
            image.mode == "P" and "transparency" in image.info
        ):
            # Image already has alpha channel or transparency
            image.save(buffered, format="PNG")
        else:
            # Convert to RGB if not already
            rgb_image = image.convert("RGB")
            rgb_image.save(buffered, format="PNG")

        # Get base64 encoded string
        img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")

        # Add data URL prefix if requested
        if include_prefix:
            img_str = f"data:image/png;base64,{img_str}"

        return img_str

    except Exception as e:
        print(f"Error processing image: {e}")
        return None


async def analyze_image(file_path: str) -> str:
    """
    Analyze the image at the given file path using the provided query.
    This function is a placeholder and should be replaced with actual analysis logic.
    """
    image_base64 = process_image(file_path, (1024, 1024))

    if image_base64 is None:
        return {"error": "Failed to process image."}

    response = await llm_client.chat.completions.create(
        model="qwen2.5-vl-7b-instruct",
        messages=[
            {
                "role": "user",
                "content": [
                    {"type": "text", "text": system_prompt_for_image()},
                    {
                        "type": "image_url",
                        "image_url": image_base64,
                    },
                ],
            },
        ],
    )

    return response.choices[0].message.content
