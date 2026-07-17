from backend.app.rag.vector_store import EnterpriseVectorStore

print("Creating Vector Store...")

store = EnterpriseVectorStore()

print("SUCCESS")

print(store.collection.count())