from app.rag.retriever import EnterpriseRetriever

retriever = EnterpriseRetriever()

results = retriever.retrieve(
    query="How do I fix VPN authentication failed?",
    top_k=3,
)

print("\n" + "=" * 60)
print("RETRIEVER RESULTS")
print("=" * 60)

for i, result in enumerate(results, start=1):
    print(f"\nResult {i}")
    print("-" * 40)
    print(f"Score: {result['score']}")
    print(f"Metadata: {result['metadata']}")
    print(f"Document:\n{result['document'][:300]}")

print("\n" + "=" * 60)