print("STEP 1")

import chromadb

print("STEP 2")

client = chromadb.PersistentClient(
    path=r"C:\Temp\SupportSenseAI\chroma"
)

print("STEP 3")

collection = client.get_or_create_collection("test")

print("STEP 4")

collection.add(
    ids=["1"],
    documents=["Hello World"],
    embeddings=[[0.0] * 1536],
)

print("STEP 5")

count = collection.count()

print("COUNT =", count)