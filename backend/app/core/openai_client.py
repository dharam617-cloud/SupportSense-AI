"""
OpenAI Client

Single responsibility:
Talk to the AI model.
"""

from openai import (
    OpenAI,
    AuthenticationError,
    APIConnectionError,
    APITimeoutError,
    RateLimitError,
)

from backend.app.core.config import (
    OPENAI_API_KEY,
    OPENAI_BASE_URL,
    OPENAI_MODEL,
    AI_TEMPERATURE,
    AI_MAX_TOKENS,
)

from backend.app.logging.logger import logger

from backend.app.safety.exceptions import (
    AIServiceUnavailable,
    ConfigurationError,
)


def get_openai_client():
    return OpenAI(
        api_key=OPENAI_API_KEY,
        base_url=OPENAI_BASE_URL,
    )


def ask_ai(
    prompt: str,
    system_prompt: str,
) -> str:
    """
    Send prompt to GPT.
    Returns only the response text.
    """

    try:

        logger.info(
            f"Sending request to OpenAI | Model={OPENAI_MODEL}"
        )

        client = get_openai_client()

        response = client.chat.completions.create(
            model=OPENAI_MODEL,
            temperature=AI_TEMPERATURE,
            max_tokens=AI_MAX_TOKENS,
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": prompt,
                },
            ],
        )

        logger.info(
            "OpenAI request completed successfully."
        )

        content = response.choices[0].message.content

        return content or ""

    except AuthenticationError as ex:

        logger.exception(str(ex))
        raise ConfigurationError(str(ex))

    except (
        APIConnectionError,
        APITimeoutError,
        RateLimitError,
    ) as ex:

        logger.exception(str(ex))
        raise AIServiceUnavailable(str(ex))

    except Exception as ex:

        logger.exception(str(ex))
        raise AIServiceUnavailable(str(ex))