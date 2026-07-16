"""
Module: retry.py

Purpose:
    Retry helper with exponential backoff.

Author:
    Dharmendra Singh

Project:
    SupportSense AI
"""

import time
from typing import Callable, Any

from backend.app.common.constants import MAX_RETRIES
from backend.app.logging.logger import logger
from backend.app.safety.exceptions import RetryLimitExceeded


def retry_operation(operation: Callable[..., Any], *args, **kwargs):
    """
    Execute an operation with retry and exponential backoff.
    """

    delay = 1

    last_exception = None

    for attempt in range(1, MAX_RETRIES + 1):

        try:

            logger.info(f"Retry Attempt {attempt}")

            return operation(*args, **kwargs)

        except Exception as ex:

            last_exception = ex

            logger.warning(
                f"Attempt {attempt} failed: {str(ex)}"
            )

            if attempt < MAX_RETRIES:

                time.sleep(delay)

                delay *= 2

    logger.error("Maximum retry attempts exceeded.")

    raise RetryLimitExceeded(
        str(last_exception)
    )