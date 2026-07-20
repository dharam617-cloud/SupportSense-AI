"""
Enterprise Embedding Generator

Single Responsibility:
Generate embeddings for text.
"""

from app.core.config import EMBEDDING_MODEL

from app.core.openai_client import (
    get_openai_client,
)

from app.logging.logger import logger

from app.safety.exceptions import (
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
    def generate_batch(
        self,
        texts: list[str],
    ) -> list[list[float]]:
        """
        Generate embeddings for multiple texts in a single API call.
        """

        try:

            logger.info(
                f"Generating embeddings for {len(texts)} text(s)."
            )

            response = self.client.embeddings.create(

                model=EMBEDDING_MODEL,

                input=texts,

            )

            embeddings = [

                item.embedding

                for item in response.data

            ]

            logger.info(
                f"Generated {len(embeddings)} embeddings successfully."
            )

            return embeddings

        except Exception as ex:

            logger.exception(str(ex))

            raise AIServiceUnavailable(
                str(ex)
            )