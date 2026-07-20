from app.rag.vector_store import EnterpriseVectorStore

vector_store = EnterpriseVectorStore()

results = vector_store.search(
    query="How do I troubleshoot VPN connection issues?",
    top_k=3
)

print("\n" + "=" * 60)
print("SEARCH RESULTS")
print("=" * 60)

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("-" * 40)
    print(f"Score    : {result['score']}")
    print(f"Metadata : {result['metadata']}")
    print(f"Document :\n{result['document'][:300]}")

print("\n" + "=" * 60)