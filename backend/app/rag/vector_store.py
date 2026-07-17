"""
===========================================================
SupportSense AI

Enterprise Vector Store

Purpose
-------
Native ChromaDB implementation.

Version
-------
2.0
===========================================================
"""

import chromadb

from backend.app.core.config import (
    CHROMA_DB_PATH,
    CHROMA_COLLECTION,
)

from backend.app.logging.logger import logger

from backend.app.safety.exceptions import (
    AIServiceUnavailable,
)


class EnterpriseVectorStore:

    def __init__(self):

        try:

            logger.info(
                "Initializing Native Chroma Client..."
            )

            self.client = chromadb.PersistentClient(
                path=CHROMA_DB_PATH
            )

            self.collection = self.client.get_or_create_collection(
                name=CHROMA_COLLECTION
            )

            logger.info(
                f"Collection '{CHROMA_COLLECTION}' ready."
            )

        except Exception as ex:

            logger.exception(str(ex))

            raise AIServiceUnavailable(
                f"Unable to initialize Chroma: {str(ex)}"
            )