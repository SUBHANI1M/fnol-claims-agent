from datetime import datetime
from app.extraction.regex_extractor import extract_with_regex
from app.schemas.output_schema import FNOLExtractedFields
from app.validation.validator import validate_fnol


def _parse_date(value):
    if not value:
        return None
    for fmt in ("%m/%d/%Y", "%d/%m/%Y"):
        try:
            return datetime.strptime(value, fmt).date()
        except Exception:
            continue
    return None


def _parse_amount(value):
    if not value:
        return None
    try:
        return float(value.replace(",", ""))
    except Exception:
        return None


def extract_fields(text: str):
    extracted = extract_with_regex(text or "")

    fields = FNOLExtractedFields(
        policy_number=extracted.get("policy_number"),
        insured_name=extracted.get("insured_name"),
        date_of_loss=_parse_date(extracted.get("date_of_loss")),
        claim_type=extracted.get("claim_type"),
        estimated_damage_amount=_parse_amount(extracted.get("estimated_damage_amount")),
        incident_description=extracted.get("incident_description"),
    )

    validation = validate_fnol(fields)
    return fields, validation
