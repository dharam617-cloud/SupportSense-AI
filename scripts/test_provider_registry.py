from app.llm.provider_registry import ProviderRegistry
from app.llm.openai_provider import OpenAIProvider

registry = ProviderRegistry()

registry.register(
    "openai",
    OpenAIProvider()
)

print()

print("Registered Providers:")
print(registry.list())

print()

provider = registry.get("openai")

print(type(provider).__name__)