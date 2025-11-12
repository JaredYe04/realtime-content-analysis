from app.utils import llm_client, md
from app.prompts import system_prompt_for_text


async def analyze_with_naive_markitdown(file_path: str, query: str):
    """
    Analyze the markdown file using a naive approach.
    This function is a placeholder and should be replaced with actual analysis logic.
    """

    result = md.convert(file_path)
    text_content = result.text_content

    response = await llm_client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt_for_text()},
            {
                "role": "user",
                "content": f"User query:\n```{query}```\n\nRaw text:\n```{text_content}```",
            },
        ],
    )

    return {"content": response.choices[0].message.content}
