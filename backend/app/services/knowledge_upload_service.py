"""
Enterprise Knowledge Upload Service

Purpose:
    Handles PDF upload and triggers ingestion.
"""

from pathlib import Path
import shutil

from fastapi import UploadFile

from app.logging.logger import logger
from app.safety.exceptions import ValidationError
from app.services.ingestion_service import EnterpriseIngestionService
from app.core import config


class KnowledgeUploadService:

    def __init__(self):

        self.ingestion_service = EnterpriseIngestionService()

        self.upload_directory = Path(
            config.KNOWLEDGE_UPLOAD_PATH
        )

        self.upload_directory.mkdir(
            parents=True,
            exist_ok=True
        )

    ####################################################################
    # Existing Single File Upload
    ####################################################################

    async def upload_document(
        self,
        file: UploadFile
    ) -> dict:

        if not file.filename:

            raise ValidationError(
                "No file selected."
            )

        if not file.filename.lower().endswith(".pdf"):

            raise ValidationError(
                "Only PDF documents are supported."
            )

        destination = self.upload_directory / file.filename

        logger.info(
            f"Uploading knowledge document: {file.filename}"
        )

        with open(destination, "wb") as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        logger.info(
            "Upload completed."
        )

        result = self.ingestion_service.ingest_document(
            str(destination)
        )

        logger.info(
            "Knowledge ingestion completed."
        )

        return {

            "status": "SUCCESS",

            "message": "Knowledge uploaded successfully.",

            "result": result

        }

    ####################################################################
    # NEW - Bulk Import PDFs
    ####################################################################

    def bulk_import_documents(self):

        pdf_directory = Path("knowledge_base/pdfs")

        if not pdf_directory.exists():

            raise ValidationError(
                "knowledge_base/pdfs folder not found."
            )

        pdf_files = sorted(
            pdf_directory.glob("*.pdf")
        )

        if len(pdf_files) == 0:

            raise ValidationError(
                "No PDF documents found."
            )

        processed = []
        failed = []

        logger.info(
            f"Bulk import started. Total PDFs : {len(pdf_files)}"
        )

        for pdf in pdf_files:

            try:

                logger.info(
                    f"Processing : {pdf.name}"
                )

                result = self.ingestion_service.ingest_document(
                    str(pdf)
                )

                processed.append({

                    "file": pdf.name,

                    "status": "SUCCESS",

                    "result": result

                })

                logger.info(
                    f"{pdf.name} imported successfully."
                )

            except Exception as ex:

                logger.exception(str(ex))

                failed.append({

                    "file": pdf.name,

                    "status": "FAILED",

                    "reason": str(ex)

                })

        logger.info(
            "Bulk import completed."
        )

        return {

            "status": "SUCCESS",

            "documents_found": len(pdf_files),

            "documents_imported": len(processed),

            "documents_failed": len(failed),

            "processed": processed,

            "failed": failed

        }


knowledge_upload_service = KnowledgeUploadService()