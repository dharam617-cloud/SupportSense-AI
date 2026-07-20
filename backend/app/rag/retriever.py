"""
Enterprise Retriever
SupportSense AI
"""

from app.rag.vector_store import EnterpriseVectorStore
from app.logging.logger import get_logger

logger = get_logger(__name__)


class EnterpriseRetriever:
    """
    Retrieves the most relevant document chunks
    from the enterprise vector store.
    """

    def __init__(self):

        self.vector_store = EnterpriseVectorStore()

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
    ) -> list[dict]:
        """
        Retrieve relevant document chunks.
        """

        logger.info(
            f"Retrieving context for query: {query}"
        )

        results = self.vector_store.search(
            query=query,
            top_k=top_k,
        )

        logger.info(
            f"Retrieved {len(results)} chunk(s)."
        )

        return results