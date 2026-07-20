"""
Enterprise Knowledge Ingestion Service

Purpose:
    Orchestrates the complete knowledge ingestion pipeline.

Responsibilities:
    - Load documents
    - Chunk documents
    - Generate embeddings
    - Store vectors in FAISS
"""

from pathlib import Path

from app.logging.logger import logger

from app.safety.exceptions import ValidationError

from app.rag.loader import EnterpriseDocumentLoader
from app.rag.chunker import DocumentChunker
from app.rag.vector_store import EnterpriseVectorStore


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

            logger.info("=" * 70)
            logger.info("Knowledge Ingestion Started")
            logger.info("=" * 70)

            filename = Path(file_path).name

            logger.info(
                f"Loading document : {filename}"
            )

            # ---------------------------------------------
            # Load Document
            # ---------------------------------------------

            documents = self.loader.load_document(
                file_path
            )

            logger.info(
                f"Loaded {len(documents)} page(s)."
            )

            # ---------------------------------------------
            # Chunk Document
            # ---------------------------------------------

            logger.info(
                "Chunking document..."
            )

            chunks = self.chunker.split_documents(
                documents
            )

            logger.info(
                f"Created {len(chunks)} chunks."
            )

            # ---------------------------------------------
            # Store in FAISS
            # ---------------------------------------------

            logger.info(
                "Saving chunks to FAISS..."
            )

            store_result = self.vector_store.store_documents(
                chunks
            )

            logger.info(
                "Knowledge ingestion completed successfully."
            )

            return {

                "status": "SUCCESS",

                "document": filename,

                "pages": len(documents),

                "chunks": len(chunks),

                "vector_store": "FAISS",

                "stored_chunks": store_result["stored_chunks"],

                "message": "Document successfully ingested."

            }

        except Exception as ex:

            logger.exception(str(ex))

            raise ValidationError(
                str(ex)
            )