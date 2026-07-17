"""
Enterprise Chat Service

Coordinates the entire AI request pipeline.
"""

from backend.app.safety.validators import validate_prompt

from backend.app.services.conversation_service import (
    get_conversation_history,
)

from backend.app.services.prompt_builder import (
    build_prompt,
)

from backend.app.services.response_formatter import (
    format_response,
)

from backend.app.core.openai_client import ask_ai


def chat(
    user_prompt: str,
):
    """
    Enterprise AI Pipeline
    """

    # Step 1
    validate_prompt(user_prompt)

    # Step 2
    history = get_conversation_history()

    # Step 3
    system_prompt, prompt = build_prompt(
        user_prompt,
        history,
    )

    # Step 4
    ai_response = ask_ai(
        prompt,
        system_prompt,
    )

    # Step 5
    return format_response(
        ai_response
    )