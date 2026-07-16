"""
Module: constants.py

Purpose:
    Central location for project-wide constants.

Author:
    Dharmendra Singh

Project:
    SupportSense AI

Company:
    ApexIT Solutions
"""

from enum import Enum


# ==========================================================
# Project Information
# ==========================================================

PROJECT_NAME = "SupportSense AI"
COMPANY_NAME = "ApexIT Solutions"
API_VERSION = "1.0.0"


# ==========================================================
# AI Configuration
# ==========================================================

DEFAULT_MODEL = "gpt-4o-mini"

MAX_PROMPT_LENGTH = 4000

REQUEST_TIMEOUT = 60

MAX_RETRIES = 3


# ==========================================================
# API Response Messages
# ==========================================================

SUCCESS = "Success"

FAILED = "Failed"

AI_UNAVAILABLE = "AI service temporarily unavailable."

INVALID_PROMPT = "Prompt cannot be empty."

PROMPT_TOO_LONG = "Prompt exceeds maximum allowed length."

VALIDATION_FAILED = "Validation failed."


# ==========================================================
# Logging
# ==========================================================

LOG_FILE = "data/logs/supportsense.log"

LOG_LEVEL = "INFO"


# ==========================================================
# API Status
# ==========================================================

class APIStatus(str, Enum):

    SUCCESS = "success"

    ERROR = "error"

    WARNING = "warning"