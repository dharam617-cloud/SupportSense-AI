"""
Application Configuration
Single Source of Truth
"""

import os
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# OpenAI
# ==========================================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")

OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-4o-mini"
)

# ==========================================
# Embeddings
# ==========================================

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "text-embedding-3-small"
)

# ==========================================
# AI Settings
# ==========================================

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

# ==========================================
# ChromaDB
# ==========================================

CHROMA_DB_PATH = os.getenv(
    "CHROMA_DB_PATH",
    "./knowledge_base/processed"
)

CHROMA_COLLECTION = os.getenv(
    "CHROMA_COLLECTION",
    "supportsense"
)
# ==========================================
# LLM Provider
# ==========================================

LLM_PROVIDER = os.getenv(
    "LLM_PROVIDER",
    "openai"
)