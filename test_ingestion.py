from app.ingestion.ingest_pdf import ingest_pdf
from app.extraction.orchestrator import extract_fields
from app.explainability.reasoning import calculate_confidence

text = ingest_pdf("data/sample_docs/sample_fnol.pdf")
fields = extract_fields(text)
confidence = calculate_confidence(fields)

print(fields)
print("Confidence:", confidence)
