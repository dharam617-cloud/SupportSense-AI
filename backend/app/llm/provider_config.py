"""
Provider Configuration
SupportSense AI
"""

from dataclasses import dataclass


@dataclass
class ProviderConfig:
    """
    Configuration and capabilities of an LLM provider.
    """

    name: str

    priority: int = 1

    enabled: bool = True

    healthy: bool = True

    supports_streaming: bool = False

    supports_vision: bool = False

    max_context: int = 8192

    cost_per_1m_tokens: float = 0.0