"""
Application Configuration
Single Source of Truth
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# ==========================================================
# Project Root
# ==========================================================

# Resolves to:
# SupportSenseAI/
BASE_DIR = Path(__file__).resolve().parents[3]

# ==========================================================
# OpenAI
# ==========================================================

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

OPENAI_BASE_URL = os.getenv("OPENAI_BASE_URL")

OPENAI_MODEL = os.getenv(
    "OPENAI_MODEL",
    "gpt-4o-mini"
)

# ==========================================================
# Gemini
# ==========================================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)

# ==========================================================
# Embeddings
# ==========================================================

EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL",
    "text-embedding-3-small"
)

# ==========================================================
# AI Settings
# ==========================================================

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

# ==========================================================
# Knowledge Base Paths
# ==========================================================

KNOWLEDGE_BASE_DIR = BASE_DIR / "knowledge_base"

PROCESSED_DIR = KNOWLEDGE_BASE_DIR / "processed"

UPLOAD_DIR = KNOWLEDGE_BASE_DIR / "uploads"

# ==========================================================
# Chroma
# ==========================================================

CHROMA_DB_PATH = os.getenv(
    "CHROMA_DB_PATH",
    str(PROCESSED_DIR)
)

CHROMA_COLLECTION = os.getenv(
    "CHROMA_COLLECTION",
    "supportsense"
)

# ==========================================================
# FAISS
# ==========================================================

FAISS_INDEX_PATH = os.getenv(
    "FAISS_INDEX_PATH",
    str(PROCESSED_DIR / "faiss.index")
)

FAISS_DOCUMENTS_PATH = os.getenv(
    "FAISS_DOCUMENTS_PATH",
    str(PROCESSED_DIR / "documents.pkl")
)

FAISS_METADATA_PATH = os.getenv(
    "FAISS_METADATA_PATH",
    str(PROCESSED_DIR / "metadata.pkl")
)

# ==========================================================
# Uploads
# ==========================================================

KNOWLEDGE_UPLOAD_PATH = os.getenv(
    "KNOWLEDGE_UPLOAD_PATH",
    str(UPLOAD_DIR)
)

# ==========================================================
# LLM Provider
# ==========================================================

LLM_PROVIDER = os.getenv(
    "LLM_PROVIDER",
    "openai"
)