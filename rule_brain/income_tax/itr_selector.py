def select_itr(data):
    """
    Decide correct ITR form based on business, presumptive taxation & audit.
    """

    presumptive = data.get("presumptive", False)
    audit_required = data.get("audit_required", False)
    has_salary = data.get("has_salary", False)
    business_income = data.get("business_income", False)

    reasons = []

    # Audit cases
    if audit_required:
        reasons.append("Audit applicable u/s 44AB")
        return {
            "itr": "ITR-3",
            "reasons": reasons
        }

    # Presumptive taxation
    if presumptive and business_income:
        reasons.append("Presumptive taxation u/s 44AD/44ADA")
        return {
            "itr": "ITR-4",
            "reasons": reasons
        }

    # Business + salary (non-presumptive)
    if business_income:
        reasons.append("Business income without presumptive taxation")
        return {
            "itr": "ITR-3",
            "reasons": reasons
        }

    # Default fallback
    reasons.append("No business income detected")
    return {
        "itr": "ITR-1",
        "reasons": reasons
    }
