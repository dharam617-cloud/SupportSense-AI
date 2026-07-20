"""
SupportSense AI
Enterprise FastAPI Application
"""


from fastapi import FastAPI

from app.routers.health import router as health_router
from app.routers.providers import router as providers_router
from app.routers.analytics import router as analytics_router
from app.routers.admin import router as admin_router
from app.routers.chat import router as chat_router
from app.api.knowledge import router as knowledge_router
# ------------------------------------------------------------------
# FastAPI App
# ------------------------------------------------------------------

app = FastAPI(
    title="SupportSense AI API",
    description="Enterprise IT Support Resolution Agent for ApexIT Solutions",
    version="1.0.0"
)


app.include_router(health_router)
app.include_router(providers_router)
app.include_router(analytics_router)
app.include_router(admin_router)
app.include_router(chat_router)
app.include_router(knowledge_router)


@app.get("/")
def root():

    return {
        "application": "SupportSense AI",
        "company": "ApexIT Solutions",
        "version": "1.0.0",
        "status": "Running"
    }
