"""
Module: response.py

Purpose:
    Standard API response format.

Author:
    Dharmendra Singh

Project:
    SupportSense AI
"""

from datetime import datetime
from uuid import uuid4


def success_response(
    message: str,
    data=None
):

    return {

        "success": True,

        "message": message,

        "timestamp": datetime.utcnow().isoformat(),

        "request_id": str(uuid4()),

        "data": data

    }


def error_response(
    message: str,
    error_code="UNKNOWN_ERROR"
):

    return {

        "success": False,

        "timestamp": datetime.utcnow().isoformat(),

        "request_id": str(uuid4()),

        "error": {

            "code": error_code,

            "message": message

        }

    }