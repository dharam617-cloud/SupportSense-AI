from backend.app.rag.embeddings import EmbeddingGenerator

generator = EmbeddingGenerator()

embedding = generator.generate(

    "VPN is not connecting."

)

print(type(embedding))

print(len(embedding))

print()

print(embedding[:10])