from backend.app.services.ingestion_service import (
    EnterpriseIngestionService
)

service = EnterpriseIngestionService()

result = service.ingest_document(
    "knowledge_base/pdfs/VPN_Troubleshooting_Guide.pdf"
)

print()

print("=" * 60)

print("INGESTION REPORT")

print("=" * 60)

for key, value in result.items():

    print(f"{key}: {value}")

print("=" * 60)