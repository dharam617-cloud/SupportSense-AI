"""
SupportSense AI
Enterprise Knowledge Service
Single Source of Truth
"""

from app.rag.vector_store import EnterpriseVectorStore


class KnowledgeService:

    def __init__(self):
        self.vector_store = EnterpriseVectorStore()

    def get_stats(self):

        stats = self.vector_store.get_statistics()

        return {
            "documents": stats["total_documents"],
            "chunks": stats["total_chunks"],
            "vector_database": stats["vector_store"]
        }

    def get_documents(self):

        documents = self.vector_store.list_documents()

        result = []

        for doc in documents:

            result.append({
                "name": doc["document"],
                "type": "PDF",
                "status": "Indexed",
                "chunks": doc["chunks"]
            })

        return result

    def get_health(self):
        return self.vector_store.health_check()

    def get_info(self):
        return self.vector_store.get_vector_store_info()


knowledge_service = KnowledgeService()