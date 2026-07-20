"""
Knowledge API

Provides endpoints for querying the enterprise knowledge base.
"""

from fastapi import APIRouter

from app.logging.logger import logger
from app.rag.vector_store import EnterpriseVectorStore

router = APIRouter(
    prefix="/knowledge",
    tags=["Knowledge"]
)

vector_store = EnterpriseVectorStore()


@router.get("/stats")
def get_statistics():
    """
    Return vector store statistics.
    """
    logger.info("Knowledge statistics requested.")
    return vector_store.get_statistics()


@router.get("/documents")
def list_documents():
    """
    Return indexed documents.
    """
    logger.info("Knowledge document inventory requested.")
    return vector_store.list_documents()


@router.get("/health")
def health_check():
    """
    Return vector store health.
    """
    logger.info("Knowledge health requested.")
    return vector_store.health_check()


@router.get("/info")
def get_vector_store_info():
    """
    Return vector store configuration.
    """
    logger.info("Knowledge info requested.")
    return vector_store.get_vector_store_info()