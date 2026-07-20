"""
Provider Registry
SupportSense AI
"""

from typing import Dict

from app.llm.base_provider import BaseLLMProvider


class ProviderRegistry:
    """
    Registers and manages all LLM providers.
    """

    def __init__(self):

        self._providers: Dict[str, BaseLLMProvider] = {}

    def register(
        self,
        name: str,
        provider: BaseLLMProvider
    ) -> None:

        self._providers[name] = provider

    def get(
        self,
        name: str
    ) -> BaseLLMProvider:

        return self._providers[name]

    def list(self):

        return list(self._providers.keys())