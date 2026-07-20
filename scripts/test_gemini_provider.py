from app.core import config
from app.llm.gemini_provider import GeminiProvider

print(f"Configured Model: {config.GEMINI_MODEL}")

provider = GeminiProvider()

response = provider.generate(
    prompt="Say hello in one sentence.",
    system_prompt="You are a helpful assistant."
)

print("\n===== GEMINI RESPONSE =====")
print(response.answer)