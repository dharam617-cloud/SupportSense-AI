"""
Application Configuration
"""

import os

from dotenv import load_dotenv

load_dotenv()


OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")

OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-4o-mini"
)

AI_TEMPERATURE = float(
    os.getenv(
        "AI_TEMPERATURE",
        "0.2"
    )
)

AI_MAX_TOKENS = int(
    os.getenv(
        "AI_MAX_TOKENS",
        "1000"
    )
)

AI_TIMEOUT = int(
    os.getenv(
        "AI_TIMEOUT",
        "60"
    )
)