import chromadb
import uuid

print("=" * 60)
print("Native Chroma Test")
print("=" * 60)

client = chromadb.PersistentClient(
    path="./knowledge_base/processed"
)

print("Client Created")

collection = client.get_or_create_collection(
    name="supportsense"
)

print("Collection Ready")

doc_id = str(uuid.uuid4())

collection.add(
    ids=[doc_id],
    documents=[
        "This is the first SupportSense AI document."
    ],
    metadatas=[
        {
            "source": "unit_test"
        }
    ]
)

print("Document Stored")

results = collection.query(
    query_texts=[
        "SupportSense"
    ],
    n_results=1,
)

print()

print(results)

print()

print("SUCCESS")