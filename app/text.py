from app.utils import llm_client
from app.prompts import system_prompt_for_text


async def analyze_text(file_path: str, query: str):
    """
    Analyze the text at the given file path using the provided query.
    This function is a placeholder and should be replaced with actual analysis logic.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        text_content = f.read()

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
