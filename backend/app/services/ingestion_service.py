"""
Enterprise Knowledge Ingestion Service

Single Responsibility:
Orchestrate the document ingestion pipeline.
"""

from pathlib import Path

from backend.app.logging.logger import logger

from backend.app.safety.exceptions import ValidationError

from backend.app.rag.loader import EnterpriseDocumentLoader
from backend.app.rag.chunker import DocumentChunker
from backend.app.rag.vector_store import EnterpriseVectorStore


class EnterpriseIngestionService:
    """
    Enterprise Knowledge Ingestion Service.
    """

    def __init__(self):

        self.loader = EnterpriseDocumentLoader()

        self.chunker = DocumentChunker()

        self.vector_store = EnterpriseVectorStore()

    def ingest_document(
        self,
        file_path: str,
    ) -> dict:

        try:

            logger.info("=" * 60)
            logger.info("Knowledge Ingestion Started")
            logger.info("=" * 60)

            filename = Path(file_path).name

            logger.info(
                f"Loading {filename}"
            )

            documents = self.loader.load_document(
                file_path
            )

            logger.info(
                "Chunking document..."
            )

            chunks = self.chunker.split_documents(
                documents
            )

            logger.info(
                "Saving chunks to Chroma..."
            )

            self.vector_store.add_documents(
                chunks
            )

            logger.info(
                "Knowledge ingestion completed."
            )

            return {

                "status": "SUCCESS",

                "document": filename,

                "pages": len(documents),

                "chunks": len(chunks),

                "message": "Document successfully ingested."

            }

        except Exception as ex:

            logger.exception(str(ex))

            raise ValidationError(
                str(ex)
            )