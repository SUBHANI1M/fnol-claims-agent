def classify_document(text: str) -> str:
    text_upper = text.upper()

    if "AUTOMOBILE LOSS NOTICE" in text_upper:
        return "ACORD_FNOL_AUTO"

    if "PROPERTY LOSS NOTICE" in text_upper:
        return "ACORD_FNOL_PROPERTY"

    return "UNKNOWN"
