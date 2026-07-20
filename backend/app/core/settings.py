"""
SupportSense AI
Application Configuration

Centralized application settings used throughout the project.
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Application-wide configuration."""

    # ---------------------------------------------------------
    # Application
    # ---------------------------------------------------------

    APP_NAME: str = "SupportSense AI"
    COMPANY_NAME: str = "ApexIT Solutions"
    APP_VERSION: str = "1.0.0"

    # ---------------------------------------------------------
    # AI Configuration
    # ---------------------------------------------------------

    VECTOR_DATABASE: str = "FAISS"
    EMBEDDING_MODEL: str = "text-embedding-3-small"

    # ---------------------------------------------------------
    # Providers
    # ---------------------------------------------------------

    PRIMARY_PROVIDER: str = "OpenAI"
    SECONDARY_PROVIDER: str = "Gemini"

    # ---------------------------------------------------------
    # Environment
    # ---------------------------------------------------------

    ENVIRONMENT: str = "Development"


settings = Settings()