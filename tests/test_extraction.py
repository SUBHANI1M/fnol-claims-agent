from app.ingestion import ingest_pdf
from app.extraction.orchestrator import extract_fields
from app.explainability.reasoning import calculate_confidence

if __name__ == "__main__":
    pdf_path = "data/sample_docs/sample_fnol.pdf"

    text = ingest_pdf(pdf_path)

    print("\n--- RAW EXTRACTED TEXT (first 1500 chars) ---\n")
    print((text or "")[:1500])
    print("\n-------------------------------------------\n")

    fields, validation = extract_fields(text)
    confidence = calculate_confidence(fields)

    print("Extracted Fields:")
    for k, v in fields.model_dump().items():
        print(f"{k}: {v}")

    print("\nValidation Result:")
    print(validation)

    print("\nConfidence:", confidence)
