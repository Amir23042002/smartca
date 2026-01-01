def section_44AD(data):
    """
    Section 44AD – Presumptive Taxation
    Slab-based & CA-safe implementation
    """

    # -------------------------
    # CONFIG / SLABS
    # -------------------------
    MAX_TURNOVER = 2_00_00_000   # ₹2 crore
    DIGITAL_RATE = 0.06          # 6%
    CASH_RATE = 0.08             # 8%
    DIGITAL_THRESHOLD = 50       # %

    # -------------------------
    # INPUTS
    # -------------------------
    turnover = data.get("turnover", 0)
    digital_percent = data.get("digital_receipts_percent", 0)

    reasons = []

    # -------------------------
    # ELIGIBILITY CHECK
    # -------------------------
    if turnover <= 0:
        reasons.append("Invalid or zero turnover")
        return {
            "eligible": False,
            "reasons": reasons,
            "presumptive_income": None
        }

    if turnover > MAX_TURNOVER:
        reasons.append("Turnover exceeds ₹2 crore limit under Section 44AD")
        return {
            "eligible": False,
            "reasons": reasons,
            "presumptive_income": None
        }

    # -------------------------
    # RATE SLAB LOGIC
    # -------------------------
    if digital_percent >= DIGITAL_THRESHOLD:
        rate = DIGITAL_RATE
        rate_reason = "More than 50% receipts through digital/banking mode"
    else:
        rate = CASH_RATE
        rate_reason = "Digital receipts below 50% threshold"

    presumptive_income = turnover * rate

    # -------------------------
    # FINAL RESULT
    # -------------------------
    return {
        "eligible": True,
        "rate": rate,
        "rate_reason": rate_reason,
        "presumptive_income": presumptive_income,
        "reasons": []
    }
