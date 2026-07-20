"""
SupportSense AI
Knowledge Base API
"""

from fastapi import APIRouter

from app.services.knowledge_service import knowledge_service

router = APIRouter(
    tags=["Knowledge Base"]
)


@router.get("/knowledge/stats")
def knowledge_stats():
    return knowledge_service.get_stats()


@router.get("/knowledge/documents")
def knowledge_documents():
    return knowledge_service.get_documents()


@router.get("/knowledge/health")
def knowledge_health():
    return knowledge_service.get_health()


@router.get("/knowledge/info")
def knowledge_info():
    return knowledge_service.get_info()