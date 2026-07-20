"""
Module: logger.py

Purpose:
    Centralized application logger.

Author:
    Dharmendra Singh

Project:
    SupportSense AI
"""

import logging
import os

from app.common.constants import LOG_FILE, LOG_LEVEL


os.makedirs("data/logs", exist_ok=True)


logger = logging.getLogger("SupportSenseAI")

logger.setLevel(LOG_LEVEL)

formatter = logging.Formatter(

    "%(asctime)s | %(levelname)s | %(filename)s | %(message)s"

)

file_handler = logging.FileHandler(LOG_FILE)

file_handler.setFormatter(formatter)

console_handler = logging.StreamHandler()

console_handler.setFormatter(formatter)

if not logger.handlers:

    logger.addHandler(file_handler)

    logger.addHandler(console_handler)
def get_logger(name: str = "SupportSenseAI"):
    """
    Returns the configured application logger.
    """

    return logger