from app.rag.embeddings import EmbeddingGenerator

generator = EmbeddingGenerator()

texts = [
    "SupportSense AI",
    "Password reset procedure",
    "VPN troubleshooting guide"
]

embeddings = generator.generate_batch(texts)

print(f"Generated {len(embeddings)} embeddings")

for i, embedding in enumerate(embeddings, start=1):
    print(f"Embedding {i} Dimension: {len(embedding)}")