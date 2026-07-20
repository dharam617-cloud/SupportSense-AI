from app.llm.provider_config import ProviderConfig

config = ProviderConfig(
    name="openai",
    priority=1,
    supports_streaming=True,
    max_context=128000,
    cost_per_1m_tokens=0.15
)

print(config)