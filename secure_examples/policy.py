def evaluate_record(record: dict, policy: dict) -> str:
    """Evaluate a synthetic record using a small deterministic rule set."""
    if not isinstance(record, dict) or not isinstance(policy, dict):
        return "DENY"

    if not {"category", "value"}.issubset(record):
        return "DENY"

    categories = policy.get("allowed_categories")
    maximum = policy.get("maximum_value")
    if not isinstance(categories, list) or not categories:
        return "DENY"
    if any(not isinstance(item, str) or not item.strip() for item in categories):
        return "DENY"
    if type(maximum) is not int or maximum <= 0:
        return "DENY"

    category = record["category"]
    value = record["value"]
    if not isinstance(category, str) or not category.strip():
        return "DENY"
    if type(value) is not int or value <= 0:
        return "DENY"
    if category not in categories or value > maximum:
        return "DENY"

    return "ALLOW"
