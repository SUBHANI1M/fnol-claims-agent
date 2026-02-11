LABEL_KEYWORDS = {
    "DATE OF BIRTH",
    "FEIN",
    "CONTACT",
    "PHONE",
    "EMAIL",
    "INSURED VEHICLE",
    "POLICY",
    "LOSS",
    "ADDRESS",
    "NAME"
}


def is_label_like(value: str | None) -> bool:
    if not value:
        return True
    value = value.upper().strip()
    return any(keyword in value for keyword in LABEL_KEYWORDS)


def calculate_field_confidence(fields):
    """
    Returns per-field confidence + rejection reason
    """
    results = {}

    for field, value in fields.model_dump().items():
        if value is None:
            results[field] = {
                "value": None,
                "confidence": 0.0,
                "reason": "not_found"
            }
        elif isinstance(value, str) and is_label_like(value):
            results[field] = {
                "value": None,
                "confidence": 0.0,
                "reason": "label_detected"
            }
        else:
            results[field] = {
                "value": value,
                "confidence": 0.9,
                "reason": "extracted"
            }

    return results


def calculate_confidence(fields) -> float:
    field_conf = calculate_field_confidence(fields)
    total = sum(v["confidence"] for v in field_conf.values())
    return round(total / len(field_conf), 2)
