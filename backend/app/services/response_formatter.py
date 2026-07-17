"""
Response Formatter
"""

from datetime import datetime


def format_response(
    response: str,
):

    return {

        "success": True,

        "response": response,

        "timestamp": datetime.utcnow().isoformat()

    }