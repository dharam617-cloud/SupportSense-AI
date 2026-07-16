"""
Module: exceptions.py

Purpose:
    Custom exception classes used throughout SupportSense AI.

Author:
    Dharmendra Singh

Project:
    SupportSense AI

Company:
    ApexIT Solutions
"""


class SupportSenseError(Exception):
    """
    Base exception for the SupportSense AI application.
    """

    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


class ValidationError(SupportSenseError):
    """Raised when user input fails validation."""
    pass


class ConfigurationError(SupportSenseError):
    """Raised when application configuration is invalid."""
    pass


class AIServiceUnavailable(SupportSenseError):
    """Raised when the AI service cannot be reached."""
    pass


class RateLimitError(SupportSenseError):
    """Raised when the AI provider rate limit is exceeded."""
    pass


class RetryLimitExceeded(SupportSenseError):
    """Raised when all retry attempts have failed."""
    pass


class KnowledgeBaseError(SupportSenseError):
    """Raised when knowledge base operations fail."""
    pass