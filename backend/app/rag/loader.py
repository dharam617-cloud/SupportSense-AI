"""
Enterprise Document Loader

Single Responsibility:
Load PDF and TXT documents from disk.
"""

from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader,
)

from pypdf.errors import (
    PdfReadError,
    EmptyFileError,
    PdfStreamError,
)

from backend.app.logging.logger import logger

from backend.app.safety.exceptions import (
    ValidationError,
)


class EnterpriseDocumentLoader:
    """
    Enterprise Document Loader.

    Responsibilities
    ----------------
    - Validate document
    - Load PDF
    - Load TXT
    """

    SUPPORTED_TYPES = {
        ".pdf",
        ".txt",
    }

    def load_document(
        self,
        file_path: str,
    ):
        """
        Load a supported document.

        Returns
        -------
        list[Document]
        """

        path = Path(file_path)

        if not path.exists():

            raise ValidationError(
                f"File not found: {file_path}"
            )

        extension = path.suffix.lower()

        if extension not in self.SUPPORTED_TYPES:

            raise ValidationError(
                f"Unsupported file type: {extension}"
            )

        logger.info(
            f"Loading document: {path.name}"
        )

        if extension == ".pdf":

            loader = PyPDFLoader(str(path))

        else:

            loader = TextLoader(
                str(path),
                encoding="utf-8",
            )

        try:

            documents = loader.load()

        except (
            PdfReadError,
            EmptyFileError,
            PdfStreamError,
        ) as ex:

            logger.exception(str(ex))

            raise ValidationError(
                "The PDF is corrupted or unreadable."
            ) from ex

        except Exception as ex:

            logger.exception(str(ex))

            raise ValidationError(
                str(ex)
            ) from ex

        logger.info(
            f"Loaded {len(documents)} document(s)."
        )

        return documents