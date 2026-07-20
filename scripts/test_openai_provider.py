from app.llm.openai_provider import OpenAIProvider

provider = OpenAIProvider()

response = provider.generate(
    prompt="Say hello in one sentence.",
    system_prompt="You are a helpful assistant."
)

print("\n===== RESPONSE =====\n")
print(response)