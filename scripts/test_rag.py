from app.services.rag_service import EnterpriseRAGService

rag = EnterpriseRAGService()

question = "How do I fix VPN authentication failed?"

print("\n" + "=" * 60)
print("QUESTION")
print("=" * 60)
print(question)

print("\nGenerating answer...\n")

answer = rag.generate_answer(question)

print("=" * 60)
print("AI ANSWER")
print("=" * 60)
print(answer)
print("=" * 60)