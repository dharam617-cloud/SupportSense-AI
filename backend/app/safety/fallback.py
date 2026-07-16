"""
Module: fallback.py

Purpose:
    Returns graceful fallback responses.

Author:
    Dharmendra Singh
"""

from backend.app.logging.logger import logger


FALLBACK_RESPONSES = {

    "vpn": """
VPN Troubleshooting

• Check internet connectivity.

• Restart VPN client.

• Verify credentials.

• Contact IT Support if issue persists.
""",

    "outlook": """
Outlook Troubleshooting

• Restart Outlook.

• Check internet connection.

• Re-login.

• Verify mailbox quota.
""",

    "sap": """
SAP Troubleshooting

• Verify SAP credentials.

• Check VPN connectivity.

• Contact SAP Administrator.
"""
}


def get_fallback_response(prompt: str) -> str:

    logger.warning("Fallback response generated.")

    prompt = prompt.lower()

    for keyword in FALLBACK_RESPONSES:

        if keyword in prompt:

            return FALLBACK_RESPONSES[keyword]

    return """
The AI service is currently unavailable.

Please try again later.

If the issue is urgent, contact your IT Helpdesk.
"""