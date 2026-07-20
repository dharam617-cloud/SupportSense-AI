from app.llm.llm_manager import LLMManager

manager = LLMManager()

response = manager.generate(
    prompt="Say hello in one sentence.",
    system_prompt="You are a helpful assistant."
)

print("\n===== RESPONSE =====")
print("Answer :", response.answer)
print("Provider :", response.provider)
print("Model :", response.model)
print("Fallback :", response.fallback_used)
print("Time :", response.response_time)