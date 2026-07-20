from fastapi import APIRouter

router = APIRouter(
    tags=["Providers"]
)


@router.get("/providers")
def providers():

    return {
        "providers": [
            {
                "name": "OpenAI",
                "status": "Healthy",
                "priority": 1
            },
            {
                "name": "Gemini",
                "status": "Healthy",
                "priority": 2
            }
        ]
    }