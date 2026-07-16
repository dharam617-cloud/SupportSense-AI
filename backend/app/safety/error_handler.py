"""
Module: error_handler.py

Purpose:
    Global error response utilities.

Author:
    Dharmendra Singh
"""

from backend.app.common.response import error_response
from backend.app.logging.logger import logger

from backend.app.safety.exceptions import (
    SupportSenseError,
)


def handle_exception(ex: Exception):

    if isinstance(ex, SupportSenseError):

        logger.error(str(ex))

        return error_response(
            message=str(ex),
            error_code=type(ex).__name__
        )

    logger.exception("Unexpected Error")

    return error_response(

        message="Unexpected internal server error.",

        error_code="INTERNAL_SERVER_ERROR"
    )