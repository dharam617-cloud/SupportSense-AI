"""
Admin Router
SupportSense AI
"""

import platform

from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse

from app.services.knowledge_service import knowledge_service
from app.services.analytics_service import analytics_service
from app.services.knowledge_upload_service import (
    knowledge_upload_service,
)
from app.safety.exceptions import ValidationError
from app.core.settings import settings
from app.logging.logger import logger

router = APIRouter(
    tags=["Admin"]
)


@router.get("/admin")
def admin():

    metrics = analytics_service.get_metrics()

    return {

        "application": {

            "name": settings.APP_NAME,

            "company": settings.COMPANY_NAME,

            "version": settings.APP_VERSION

        },

        "system": {

            "backend": "Healthy",

            "python": platform.python_version(),

            "platform": platform.system(),

            "vector_database": settings.VECTOR_DATABASE,

            "embedding_model": settings.EMBEDDING_MODEL

        },

        "providers": [

            {

                "name": settings.PRIMARY_PROVIDER,

                "status": "Healthy",

                "priority": 1

            },

            {

                "name": settings.SECONDARY_PROVIDER,

                "status": "Healthy",

                "priority": 2

            }

        ],

        "knowledge": knowledge_service.get_stats(),

        "analytics": metrics["usage"]

    }


####################################################################
# Existing Upload Endpoint
####################################################################

@router.post("/admin/upload-knowledge")
async def upload_knowledge(
    file: UploadFile = File(...)
):

    try:

        logger.info(
            f"Knowledge upload requested : {file.filename}"
        )

        result = await knowledge_upload_service.upload_document(
            file
        )

        return JSONResponse(
            status_code=200,
            content=result
        )

    except ValidationError as ex:

        logger.exception(str(ex))

        return JSONResponse(
            status_code=400,
            content={
                "status": "FAILED",
                "message": str(ex)
            }
        )

    except Exception as ex:

        logger.exception(str(ex))

        return JSONResponse(
            status_code=500,
            content={
                "status": "FAILED",
                "message": str(ex)
            }
        )


####################################################################
# NEW BULK IMPORT ENDPOINT
####################################################################

@router.post("/admin/bulk-import")
async def bulk_import():

    try:

        logger.info(
            "Bulk Knowledge Import Started."
        )

        result = knowledge_upload_service.bulk_import_documents()

        return JSONResponse(
            status_code=200,
            content=result
        )

    except ValidationError as ex:

        logger.exception(str(ex))

        return JSONResponse(
            status_code=400,
            content={
                "status": "FAILED",
                "message": str(ex)
            }
        )

    except Exception as ex:

        logger.exception(str(ex))

        return JSONResponse(
            status_code=500,
            content={
                "status": "FAILED",
                "message": str(ex)
            }
        )