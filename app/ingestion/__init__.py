from app.ingestion.pdf_loader import extract_text_from_pdf
from app.ingestion.ocr import extract_text_with_ocr
from app.ingestion.text_quality import is_low_quality_text


def ingest_pdf(pdf_path: str) -> str:
    text = extract_text_from_pdf(pdf_path)

    if not text or is_low_quality_text(text):
        ocr_text = extract_text_with_ocr(pdf_path)
        return ocr_text or ""

    return text
