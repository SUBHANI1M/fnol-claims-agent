import pdfplumber
from typing import Optional

def extract_text_from_pdf(pdf_path: str) -> Optional[str]:
    try:
        text_chunks = []
        with pdfplumber.open(pdf_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_chunks.append(page_text)

        return "\n".join(text_chunks) if text_chunks else None

    except Exception as e:
        print(f"[PDF ERROR] {e}")
        return None
