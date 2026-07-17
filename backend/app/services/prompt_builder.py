"""
Prompt Builder
"""

from backend.app.common.constants import SYSTEM_PROMPT


def build_prompt(
    user_prompt: str,
    history: list,
) -> tuple[str, str]:

    """
    Build prompt for AI.
    """

    return (
        SYSTEM_PROMPT,
        user_prompt,
    )