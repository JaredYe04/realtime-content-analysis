from fastapi import FastAPI
import aiohttp
import tempfile
import uuid
import os
import magic
from pydantic import BaseModel

from app.image import analyze_image
from app.utils import md, text_splitter

app = FastAPI()


class ContentAnalysisRequest(BaseModel):
    file_url: str
    query: str


# @app.post("/")
# async def realtime_content_analysis(payload: ContentAnalysisRequest):
#     # Create a temporary directory
#     temp_dir = tempfile.gettempdir()

#     # Generate a unique filename with UUID
#     unique_filename = f"{uuid.uuid4()}"
#     file_extension = os.path.splitext(payload.file_url)[1]
#     if not file_extension:
#         file_extension = ".tmp"  # Default extension if none found

#     # Create the full file path
#     temp_file_path = os.path.join(temp_dir, unique_filename + file_extension)

#     async with aiohttp.ClientSession() as session:
#         async with session.get(payload.file_url) as response:
#             if response.status != 200:
#                 return {"error": f"Failed to download file: HTTP {response.status}"}

#             # Read response content and save to file
#             content = await response.read()
#             with open(temp_file_path, "wb") as f:
#                 f.write(content)

#     # Detect MIME type
#     mime_type = magic.Magic(mime=True).from_file(temp_file_path)

#     if mime_type.startswith("image/"):
#         result = await analyze_image(temp_file_path, payload.query)
#     elif mime_type.startswith("text/") or mime_type in [
#         "application/json",
#         "application/markdown",
#     ]:
#         result = await analyze_text(temp_file_path, payload.query)
#     elif mime_type.startswith("application/pdf"):
#         result = await analyze_pdf(temp_file_path, payload.query)
#     elif mime_type.startswith(
#         "application/vnd.openxmlformats-officedocument.presentationml"
#     ):
#         result = await analyze_ppt(temp_file_path, payload.query)
#     elif mime_type.startswith(
#         "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
#     ):
#         result = await analyze_doc(temp_file_path, payload.query)
#     elif (
#         mime_type.startswith(
#             "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
#         )
#         or mime_type.startswith("application/vnd.ms-excel")
#         or mime_type.startswith("application/excel")
#     ):
#         result = await analyze_excel(temp_file_path, payload.query)
#     elif mime_type.startswith("audio/"):
#         result = {"error": f"Unsupported file type: {mime_type}"}
#     elif mime_type.startswith("video/"):
#         result = {"error": f"Unsupported file type: {mime_type}"}
#     else:
#         result = {"error": f"Unsupported file type: {mime_type}"}

#     # Clean up the temporary file
#     try:
#         os.remove(temp_file_path)
#     except Exception as e:
#         print(f"Error removing temporary file: {e}")

#     return result


class ConvertRequest(BaseModel):
    file_url: str


@app.post("/convert")
async def convert(payload: ConvertRequest):
    # Create a temporary directory
    temp_dir = tempfile.gettempdir()

    # Generate a unique filename with UUID
    unique_filename = f"{uuid.uuid4()}"
    file_extension = os.path.splitext(payload.file_url)[1]
    if not file_extension:
        file_extension = ".tmp"  # Default extension if none found

    # Create the full file path
    temp_file_path = os.path.join(temp_dir, unique_filename + file_extension)

    async with aiohttp.ClientSession() as session:
        async with session.get(payload.file_url) as response:
            if response.status != 200:
                return {"error": f"Failed to download file: HTTP {response.status}"}

            # Read response content and save to file
            content = await response.read()
            with open(temp_file_path, "wb") as f:
                f.write(content)

    # Detect MIME type
    mime_type = magic.Magic(mime=True).from_file(temp_file_path)

    if mime_type.startswith("image/"):
        result = {"content": await analyze_image(temp_file_path)}

    elif mime_type.startswith("text/") or mime_type in [
        "application/json",
        "application/markdown",
    ]:
        result = md.convert(temp_file_path)
        text_content = result.text_content
        result = {"content": text_content}

    elif mime_type.startswith("application/pdf"):
        result = md.convert(temp_file_path)
        text_content = result.text_content
        result = {"content": text_content}

    elif mime_type.startswith(
        "application/vnd.openxmlformats-officedocument.presentationml"
    ):
        result = md.convert(temp_file_path)
        text_content = result.text_content
        result = {"content": text_content}

    elif mime_type.startswith(
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    ):
        result = md.convert(temp_file_path)
        text_content = result.text_content
        result = {"content": text_content}

    elif (
        mime_type.startswith(
            "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        or mime_type.startswith("application/vnd.ms-excel")
        or mime_type.startswith("application/excel")
    ):
        result = md.convert(temp_file_path)
        text_content = result.text_content
        result = {"content": text_content}

    elif mime_type.startswith("audio/"):
        result = {"error": f"Unsupported file type: {mime_type}"}

    elif mime_type.startswith("video/"):
        result = {"error": f"Unsupported file type: {mime_type}"}

    else:
        result = {"error": f"Unsupported file type: {mime_type}"}

    # Clean up the temporary file
    try:
        os.remove(temp_file_path)
    except Exception as e:
        print(f"Error removing temporary file: {e}")

    if "content" in result:
        # chunking
        result["chunks"] = text_splitter.split_text(result["content"])

    result["mime_type"] = mime_type

    return result
