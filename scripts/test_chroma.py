from backend.app.rag.vector_store import EnterpriseVectorStore
from langchain_core.documents import Document

doc = Document(
    page_content="This is a Chroma test document.",
    metadata={"source": "unit_test"},
)

print(type(doc))
print(doc)
print(doc.page_content)
print(doc.metadata)

store = EnterpriseVectorStore()

store.add_documents([doc])

print("SUCCESS")