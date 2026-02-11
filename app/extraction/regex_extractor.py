import re


def normalize(text: str) -> str:
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{2,}", "\n", text)
    return text.strip()


def safe_group(match, idx: int):
    try:
        return match.group(idx).strip()
    except Exception:
        return None


def extract_with_regex(text: str) -> dict:
    if not text:
        return {}

    text = normalize(text)
    fields = {}

    # POLICY NUMBER
    m = re.search(
        r"(POLICY NUMBER|POLICY NO\.?)\s*[:\n]+\s*([A-Z0-9\-]{6,})",
        text,
        re.IGNORECASE,
    )
    fields["policy_number"] = safe_group(m, 2)

    # INSURED NAME
    m = re.search(
        r"NAME OF INSURED.*?\n([A-Z][A-Z\s]{4,})",
        text,
        re.IGNORECASE,
    )
    fields["insured_name"] = safe_group(m, 1)

    # DATE OF LOSS
    m = re.search(
        r"DATE OF LOSS.*?(\d{1,2}/\d{1,2}/\d{4})",
        text,
        re.IGNORECASE,
    )
    fields["date_of_loss"] = safe_group(m, 1)

    # CLAIM TYPE
    fields["claim_type"] = "AUTO" if "AUTOMOBILE LOSS NOTICE" in text.upper() else None

    # INCIDENT DESCRIPTION
    m = re.search(
        r"DESCRIPTION OF ACCIDENT.*?\n(.+?)(?:\nINSURED VEHICLE|\nVEH #|\Z)",
        text,
        re.IGNORECASE | re.DOTALL,
    )
    fields["incident_description"] = safe_group(m, 1)

    # DAMAGE AMOUNT
    m = re.search(
        r"(ESTIMATED DAMAGE|AMOUNT).*?\$?([\d,]+)",
        text,
        re.IGNORECASE,
    )
    amt = safe_group(m, 2)
    fields["estimated_damage_amount"] = amt

    return fields
