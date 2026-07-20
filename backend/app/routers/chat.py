"""
Chat Router
SupportSense AI
"""

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.services.rag_service import EnterpriseRAGService
from app.services.analytics_service import analytics_service

router = APIRouter(
    tags=["Chat"]
)

rag_service = EnterpriseRAGService()


class ChatRequest(BaseModel):
    question: str


@router.post("/chat")
def chat(request: ChatRequest):

    try:

        response = rag_service.generate_answer(
            query=request.question
        )

        analytics_service.record_request(
            provider=response["provider"],
            response_time=response["response_time"],
            fallback=response["fallback"],
            success=True
        )

        return {
            "question": request.question,
            "response": response
        }

    except Exception as ex:

        analytics_service.record_request(
            provider="Unknown",
            response_time=0.0,
            fallback=False,
            success=False
        )

        raise HTTPException(
            status_code=500,
            detail=str(ex)
        )