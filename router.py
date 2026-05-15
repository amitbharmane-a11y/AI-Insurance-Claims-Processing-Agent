MANDATORY_FIELDS = [
    "Policy Number",
    "Claim Type",
    "Estimated Damage"
]


def check_missing_fields(data):

    missing = []

    for field in MANDATORY_FIELDS:
        if field not in data or not data[field]:
            missing.append(field)

    return missing


def determine_route(data, missing_fields):

    description = str(data.get("Description", "")).lower()

    claim_type = str(data.get("Claim Type", "")).lower()

    estimated_damage = data.get("Estimated Damage", 0)

    if any(word in description for word in ["fraud", "inconsistent", "staged"]):
        return (
            "Investigation Flag",
            "Suspicious keywords found in description."
        )

    if claim_type == "injury":
        return (
            "Specialist Queue",
            "Injury claim detected."
        )

    if missing_fields:
        return (
            "Manual Review",
            "Mandatory fields are missing."
        )

    try:
        if float(estimated_damage) < 25000:
            return (
                "Fast-track",
                "Damage estimate below threshold."
            )
    except:
        pass

    return (
        "Manual Review",
        "Requires human validation."
    )