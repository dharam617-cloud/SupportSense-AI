from backend.app.rag.loader import EnterpriseDocumentLoader

loader = EnterpriseDocumentLoader()

documents = loader.load_document(
    "knowledge_base/pdfs/VPN_Troubleshooting_Guide.pdf"
)

print("=" * 60)

print("Document Type :", type(documents))

print("Documents     :", len(documents))

print("=" * 60)

print(documents[0].page_content[:1000])

print("=" * 60)

print("Loader Test Passed Successfully")