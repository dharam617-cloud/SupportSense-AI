"""
Test Automatic Provider Fallback
SupportSense AI
"""

from app.llm.llm_manager import LLMManager

manager = LLMManager()

# Get the OpenAI provider
openai_provider = manager.registry.get("openai")


# Monkey-patch OpenAI to simulate failure
def simulate_failure(*args, **kwargs):
    raise RuntimeError("Simulated OpenAI failure")


openai_provider.generate = simulate_failure


response = manager.generate(
    prompt="Say hello in one sentence.",
    system_prompt="You are a helpful assistant."
)

print("\n========== FALLBACK TEST ==========")
print(f"Provider : {response.provider}")
print(f"Model    : {response.model}")
print(f"Fallback : {response.fallback_used}")
print(f"Answer   : {response.answer}")