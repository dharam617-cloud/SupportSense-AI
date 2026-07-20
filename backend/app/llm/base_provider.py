"""
Base LLM Provider Interface
SupportSense AI
"""

from abc import ABC, abstractmethod


class BaseLLMProvider(ABC):
    """
    Abstract base class for all LLM providers.
    """

    @abstractmethod
    def generate(
        self,
        prompt: str,
        system_prompt: str,
    ) -> str:
        """
        Generate an AI response.
        """
        pass