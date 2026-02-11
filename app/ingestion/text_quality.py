def is_low_quality_text(text: str) -> bool:
    """
    Detects whether extracted text is likely from a scanned PDF.
    """
    if not text:
        return True

    text = text.strip()

    # Very short text or mostly labels = bad
    if len(text) < 500:
        return True

    # Too many single-letter tokens (OCR artifacts)
    tokens = text.split()
    single_chars = sum(1 for t in tokens if len(t) == 1)

    if single_chars / max(len(tokens), 1) > 0.2:
        return True

    return False
