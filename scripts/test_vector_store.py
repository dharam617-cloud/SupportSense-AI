from app.rag.vector_store import EnterpriseVectorStore

store = EnterpriseVectorStore()

print("Dimension :", store.dimension)
print("Vectors   :", store.index.ntotal)