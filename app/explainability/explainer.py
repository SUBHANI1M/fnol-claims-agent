from typing import Dict
from app.schemas.output_schema import FNOLExtractedFields


def explain_decision(
    fields: FNOLExtractedFields,
    validation: Dict,
    confidence: float,
    routing: Dict
) -> Dict:
    reasons = []

    # Validation-based explanations
    if not validation["is_valid"]:
        missing = validation.get("missing_fields", [])
        if missing:
            reasons.append(
                f"Mandatory fields missing: {', '.join(missing)}"
            )

    # Confidence-based explanations
    if confidence < 0.4:
        reasons.append(
            f"Low extraction confidence ({confidence:.2f})"
        )

    # Routing explanation
    reasons.append(
        f"Claim routed to '{routing['route']}' based on validation and confidence"
    )

    return {
        "summary": " | ".join(reasons),
        "details": {
            "missing_fields": validation.get("missing_fields", []),
            "confidence": confidence,
            "route": routing["route"]
        }
    }
