def check_44AD_lock_in(data):
    """
    Section 44AD(4) & 44AD(5)
    """

    reasons = []

    opted_years = data.get("opted_44AD_years", 0)
    exit_now = data.get("exit_44AD", False)

    audit_required = False

    if exit_now and opted_years < 5:
        audit_required = True
        reasons.append(
            "As per Section 44AD(4), assessee exiting before 5 years "
            "is required to maintain books and get audit done u/s 44AB"
        )

    return {
        "audit_required": audit_required,
        "reasons": reasons
    }
