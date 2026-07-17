"""
Enterprise Embedding Generator

Single Responsibility:
Generate embeddings for text.
"""

from backend.app.core.config import EMBEDDING_MODEL

from backend.app.core.openai_client import (
    get_openai_client,
)

from backend.app.logging.logger import logger

from backend.app.safety.exceptions import (
    AIServiceUnavailable,
)


class EmbeddingGenerator:

    """
    Enterprise Embedding Generator.
    """

    def __init__(self):

        self.client = get_openai_client()

    def generate(
        self,
        text: str,
    ) -> list:

        try:

            logger.info(
                "Generating embedding."
            )

            response = self.client.embeddings.create(

                model=EMBEDDING_MODEL,

                input=text,

            )

            logger.info(
                f"Embedding generated successfully. Dimensions={len(response.data[0].embedding)}"
            )

            return response.data[0].embedding

        except Exception as ex:

            logger.exception(str(ex))

            raise AIServiceUnavailable(
                str(ex)
            )