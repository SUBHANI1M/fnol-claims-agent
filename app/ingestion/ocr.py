import fitz
import pytesseract
from PIL import Image


def extract_text_with_ocr(pdf_path: str) -> str:
    try:
        text_output = []
        pdf = fitz.open(pdf_path)

        for page in pdf:
            pix = page.get_pixmap(dpi=300)
            img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
            text = pytesseract.image_to_string(img)
            if text.strip():
                text_output.append(text)

        return "\n".join(text_output)

    except Exception as e:
        print(f"[OCR ERROR] {e}")
        return ""
