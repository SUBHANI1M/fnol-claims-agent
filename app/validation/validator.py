MANDATORY_FIELDS = {
    "policy_number",
    "insured_name",
    "date_of_loss",
    "incident_description",
}

def validate_fnol(fields):
    missing = [
        f for f in MANDATORY_FIELDS
        if not getattr(fields, f, None)
    ]

    if not missing:
        return {
            "is_valid": True,
            "status": "PASS",
            "missing_fields": []
        }

    return {
        "is_valid": False,
        "status": "SOFT_FAIL",
        "missing_fields": missing
    }
