"""
OpenAI Provider
SupportSense AI
"""

import time

from app.llm.base_provider import BaseLLMProvider
from app.llm.models import LLMResponse
from app.core.openai_client import ask_ai


class OpenAIProvider(BaseLLMProvider):
    """
    OpenAI implementation of the Base LLM Provider.
    """

    PROVIDER_NAME = "OpenAI"
    MODEL_NAME = "gpt-4o-mini"

    def generate(
        self,
        prompt: str,
        system_prompt: str,
    ) -> LLMResponse:

        start_time = time.perf_counter()

        answer = ask_ai(
            prompt=prompt,
            system_prompt=system_prompt
        )

        elapsed = round(
            time.perf_counter() - start_time,
            2
        )

        return LLMResponse(
            answer=answer,
            provider=self.PROVIDER_NAME,
            model=self.MODEL_NAME,
            fallback_used=False,
            response_time=elapsed
        )