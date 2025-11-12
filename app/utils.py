#from app.config import app_config
from openai import AsyncClient
from markitdown import MarkItDown
from langchain_text_splitters import TokenTextSplitter

LLM_BASE_URL="https://cloudnative.tezign.com/litellm/api/v1"
LLM_API_KEY="sk-zH3JJzBxxyRfBT_zoLHAnA"
llm_client = AsyncClient(
    base_url=LLM_BASE_URL,
    api_key=LLM_API_KEY,
)

md = MarkItDown()

text_splitter = TokenTextSplitter.from_tiktoken_encoder(
    chunk_size=1024, chunk_overlap=64
)
