from langchain_openai import OpenAIEmbeddings

from backend.app.core.config import (
    OPENAI_API_KEY,
    OPENAI_BASE_URL,
)

print("Step 1")

emb = OpenAIEmbeddings(
    api_key=OPENAI_API_KEY,
    base_url=OPENAI_BASE_URL,
)

print("Step 2")

result = emb.embed_query("Hello World")

print("Step 3")

print(len(result))