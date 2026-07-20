"""
Enterprise RAG Service
SupportSense AI
"""

from app.rag.retriever import EnterpriseRetriever
from app.logging.logger import get_logger
from app.llm.llm_manager import LLMManager

logger = get_logger(__name__)


class EnterpriseRAGService:
    """
    Enterprise Retrieval-Augmented Generation Service.

    Responsibilities:
    - Retrieve relevant knowledge
    - Build context
    - Call Enterprise LLM Manager
    - Return a structured response
    """

    def __init__(self):

        self.retriever = EnterpriseRetriever()
        self.llm = LLMManager()

    def build_context(
        self,
        query: str,
        top_k: int = 5,
    ):
        """
        Retrieve relevant document chunks and return
        both formatted context and raw retrieval results.
        """

        results = self.retriever.retrieve(
            query=query,
            top_k=top_k,
        )

        if not results:
            return (
                "No relevant knowledge found.",
                []
            )

        context = "\n\n".join(
            result["document"]
            for result in results
        )

        return (
            context,
            results
        )

    def generate_answer(
        self,
        query: str,
        top_k: int = 5,
    ):
        """
        Generate an enterprise AI response.
        """

        logger.info(
            f"Generating answer for query: {query}"
        )

        context, retrieved_chunks = self.build_context(
            query=query,
            top_k=top_k,
        )

        system_prompt = """
You are SupportSense AI, an Enterprise IT Support Assistant.

Answer ONLY using the provided context.

If the answer is not available in the context,
reply exactly:

'I could not find this information in the knowledge base.'

Be professional, concise and helpful.
"""

        prompt = f"""
Context:
{context}

User Question:
{query}

Answer:
"""

        llm_response = self.llm.generate(
            prompt=prompt,
            system_prompt=system_prompt,
        )

        logger.info(
            "Answer generated successfully."
        )

        return {
            "answer": llm_response.answer,
            "provider": llm_response.provider,
            "model": llm_response.model,
            "fallback": llm_response.fallback_used,
            "response_time": llm_response.response_time,
            "sources": retrieved_chunks,
            "chunks_used": len(retrieved_chunks),
        }