"""
SupportSense AI
Frontend Utility Functions
"""

from __future__ import annotations

from typing import Any, Dict, List


def format_response_time(seconds: float | int | None) -> str:
    """Format response time for display."""
    try:
        return f"{float(seconds):.2f} sec"
    except (TypeError, ValueError):
        return "N/A"


def format_confidence(confidence: float | int | None) -> str:
    """Return confidence as a percentage string."""
    try:
        value = float(confidence)
        if value > 1:
            value /= 100
        value = max(0.0, min(value, 1.0))
        return f"{value * 100:.1f}%"
    except (TypeError, ValueError):
        return "N/A"


def format_provider(provider: str | None) -> str:
    """Normalize provider names."""
    if not provider:
        return "Unknown"

    mapping = {
        "openai": "OpenAI",
        "gemini": "Google Gemini",
        "google": "Google Gemini",
        "azure": "Azure OpenAI",
    }

    return mapping.get(provider.lower(), provider.title())


def format_filename(filename: str | None) -> str:
    """Convert underscores to spaces for display."""
    if not filename:
        return "Unknown Document"

    return filename.replace("_", " ")


def truncate_preview(text: str | None, max_length: int = 200) -> str:
    """Trim long preview text."""
    if not text:
        return "No preview available."

    if len(text) <= max_length:
        return text

    return text[:max_length].rstrip() + "..."


def safe_get_meta(meta: Dict[str, Any] | None, key: str, default: Any = None) -> Any:
    """Safely retrieve metadata values."""
    if not isinstance(meta, dict):
        return default
    return meta.get(key, default)


def normalize_sources(sources: List[Any] | None) -> List[Any]:
    """Always return a list of sources."""
    if not sources:
        return []
    return sources


# ----------------------------------------------------------------------
# Example
# ----------------------------------------------------------------------
#
# from components.utils import (
#     format_response_time,
#     format_confidence,
#     format_provider,
# )
#
# response = format_response_time(1.245)
# confidence = format_confidence(0.93)
# provider = format_provider("openai")
#
