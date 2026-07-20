"""
LLM Manager
SupportSense AI

Manages multiple LLM providers with automatic fallback.
"""

import logging
from typing import List

from app.llm.models import LLMResponse
from app.llm.openai_provider import OpenAIProvider
from app.llm.gemini_provider import GeminiProvider
from app.llm.provider_registry import ProviderRegistry

logger = logging.getLogger(__name__)


class LLMManager:
    """
    Manages multiple LLM providers and automatic fallback.
    """

    def __init__(self):

        # Create provider registry
        self.registry = ProviderRegistry()

        # Register available providers
        self.registry.register(
            "openai",
            OpenAIProvider()
        )

        self.registry.register(
            "gemini",
            GeminiProvider()
        )

        # Provider priority (highest first)
        self.priority: List[str] = [
            "openai",
            "gemini"
        ]

    def generate(
        self,
        prompt: str,
        system_prompt: str
    ) -> LLMResponse:
        """
        Generate a response using the highest-priority available provider.
        Automatically falls back if a provider fails.
        """

        last_exception = None

        for provider_name in self.priority:

            provider = self.registry.get(provider_name)

            try:

                logger.info(
                    f"Trying provider: {provider_name}"
                )

                response = provider.generate(
                    prompt=prompt,
                    system_prompt=system_prompt
                )

                # Mark if this was a fallback provider
                response.fallback_used = (
                    provider_name != self.priority[0]
                )

                logger.info(
                    f"Provider succeeded: {provider_name}"
                )

                return response

            except Exception as e:

                logger.exception(
                    f"Provider '{provider_name}' failed."
                )

                last_exception = e

        raise RuntimeError(
            f"All LLM providers failed. Last error: {last_exception}"
        )