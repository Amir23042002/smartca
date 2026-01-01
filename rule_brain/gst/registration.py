def check_gst_registration(data):
    turnover = data.get("turnover", 0)
    interstate = data.get("interstate_supply", False)
    ecommerce = data.get("ecommerce", False)
    state = data.get("state", "other")

    threshold = 4000000 if state in ["goods"] else 2000000

    mandatory = False
    reasons = []

    if interstate:
        mandatory = True
        reasons.append("Inter-state supply attracts compulsory registration")

    if ecommerce:
        mandatory = True
        reasons.append("E-commerce supply requires compulsory GST registration")

    if turnover > threshold:
        mandatory = True
        reasons.append(f"Turnover exceeds threshold limit of ₹{threshold:,}")

    return {
        "gst_required": mandatory,
        "reasons": reasons
    }
