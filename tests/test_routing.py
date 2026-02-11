from app.ingestion import ingest_pdf
from app.extraction.orchestrator import extract_fields
from app.explainability.reasoning import calculate_confidence
from app.routing.router import route_claim


if __name__ == "__main__":
    pdf_path = "data/sample_docs/sample_fnol.pdf"

    text = ingest_pdf(pdf_path)
    result = extract_fields(text)

    fields = result["fields"]
    validation = result["validation"]
    confidence = calculate_confidence(fields)

    routing_decision = route_claim(validation, confidence)

    print("\nRouting Decision:")
    for k, v in routing_decision.items():
        print(f"{k}: {v}")
