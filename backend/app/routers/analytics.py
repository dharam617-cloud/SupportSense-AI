from fastapi import APIRouter

from app.services.analytics_service import analytics_service

router = APIRouter(
    tags=["Analytics"]
)


@router.get("/analytics")
def analytics():

    return analytics_service.get_metrics()