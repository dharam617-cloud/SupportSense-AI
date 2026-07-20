"""
LLM Response Models
SupportSense AI
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class LLMResponse:
    """
    Standard response returned by every LLM provider.
    """

    answer: str
    provider: str
    model: str
    fallback_used: bool = False
    response_time: Optional[float] = None