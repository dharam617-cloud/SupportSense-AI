"""
Enterprise Document Chunker

Single Responsibility:
Split LangChain Documents into semantic chunks.
"""

from langchain.text_splitter import RecursiveCharacterTextSplitter

from backend.app.logging.logger import logger


class DocumentChunker:
    """
    Enterprise Document Chunker.
    """

    def __init__(
        self,
        chunk_size: int = 1000,
        chunk_overlap: int = 200,
    ):

        self.splitter = RecursiveCharacterTextSplitter(

            chunk_size=chunk_size,

            chunk_overlap=chunk_overlap,

            separators=[
                "\n\n",
                "\n",
                ". ",
                " ",
                "",
            ],
        )

    def split_documents(
        self,
        documents,
    ):

        logger.info(
            f"Chunking {len(documents)} document(s)."
        )

        chunks = self.splitter.split_documents(
            documents
        )

        logger.info(
            f"Generated {len(chunks)} chunks."
        )

        return chunks