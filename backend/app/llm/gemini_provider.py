"""
Gemini Provider
SupportSense AI
"""

import time

from google import genai

from app.core import config
from app.llm.base_provider import BaseLLMProvider
from app.llm.models import LLMResponse


class GeminiProvider(BaseLLMProvider):
    """
    Google Gemini implementation.
    """

    PROVIDER_NAME = "Gemini"

    def __init__(self):

        self.client = genai.Client(
            api_key=config.GEMINI_API_KEY
        )

        self.model = config.GEMINI_MODEL

    def generate(
        self,
        prompt: str,
        system_prompt: str,
    ) -> LLMResponse:

        start_time = time.perf_counter()

        response = self.client.models.generate_content(
            model=self.model,
            contents=f"{system_prompt}\n\n{prompt}"
        )

        elapsed = round(
            time.perf_counter() - start_time,
            2
        )

        return LLMResponse(
            answer=response.text,
            provider=self.PROVIDER_NAME,
            model=self.model,
            fallback_used=False,
            response_time=elapsed
        )