def apply_routing_rules(validation: dict, confidence: float) -> str:
    """
    Determines FNOL routing path.
    """

    if not validation["is_valid"]:
        return "EXCEPTION_INCOMPLETE_FNOL"

    if confidence >= 0.85:
        return "STRAIGHT_THROUGH_PROCESSING"

    return "MANUAL_REVIEW"
