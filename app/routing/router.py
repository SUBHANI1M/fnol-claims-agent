def route_claim(validation: dict, confidence: float) -> dict:
    missing_fields = validation.get("missing_fields", [])

    if validation.get("is_valid") and confidence >= 0.8:
        route = "AUTO_APPROVAL"
    elif confidence >= 0.4:
        route = "MANUAL_REVIEW"
    else:
        route = "REJECT"

    return {
        "route": route,
        "confidence": confidence,
        "missing_fields": missing_fields,
    }
