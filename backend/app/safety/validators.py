"""
Module: validators.py

Purpose:
    Validation utilities for SupportSense AI.

Author:
    Dharmendra Singh

Project:
    SupportSense AI

Company:
    ApexIT Solutions
"""

from backend.app.common.constants import (
    MAX_PROMPT_LENGTH,
    INVALID_PROMPT,
    PROMPT_TOO_LONG
)

from backend.app.safety.exceptions import ValidationError


def validate_prompt(prompt: str) -> str:
    """
    Validate a user prompt before sending it to the AI.

    Args:
        prompt (str): User input prompt.

    Returns:
        str: Cleaned prompt.

    Raises:
        ValidationError
    """

    if prompt is None:
        raise ValidationError(INVALID_PROMPT)

    prompt = prompt.strip()

    if len(prompt) == 0:
        raise ValidationError(INVALID_PROMPT)

    if len(prompt) > MAX_PROMPT_LENGTH:
        raise ValidationError(PROMPT_TOO_LONG)

    return prompt