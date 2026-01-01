def generate_combined_advice(income_tax_result, gst_result=None, gst_penalty_result=None):
    """
    Generate CA-style combined advisory insights
    """

    advice = {
        "alerts": [],
        "tax_saving": [],
        "compliance": [],
        "recommendations": []
    }

    # -------------------------
    # INCOME TAX ANALYSIS
    # -------------------------
    if income_tax_result:
        old_tax = income_tax_result.get("old_regime_tax")
        new_tax = income_tax_result.get("new_regime_tax")

        if old_tax and new_tax:
            if new_tax < old_tax:
                saving = round(old_tax - new_tax, 2)
                advice["tax_saving"].append(
                    f"New tax regime is beneficial. You can save approximately ₹{saving} compared to old regime."
                )
            else:
                advice["tax_saving"].append(
                    "Old tax regime appears more beneficial based on current income details."
                )

        if income_tax_result.get("audit_required"):
            advice["alerts"].append(
                "Audit is applicable due to exit from presumptive taxation before 5 years. Maintain books carefully."
            )
        else:
            advice["recommendations"].append(
                "Continuing under Section 44AD helps avoid audit and reduces compliance burden."
            )

    # -------------------------
    # GST REGISTRATION / RETURNS
    # -------------------------
    if gst_result:
        if gst_result.get("gst_required"):
            advice["compliance"].append(
                "GST registration is mandatory. Ensure timely filing of GSTR-1 and GSTR-3B to avoid penalties."
            )
        else:
            advice["recommendations"].append(
                "GST registration is not mandatory based on current turnover."
            )

    # -------------------------
    # GST PENALTY IMPACT
    # -------------------------
    if gst_penalty_result:
        penalty = gst_penalty_result.get("total_penalty", 0)

        if penalty > 0:
            advice["alerts"].append(
                f"GST late filing has resulted in penalty of approximately ₹{penalty}. Repeated delays may cause cashflow issues."
            )
            advice["recommendations"].append(
                "Set reminders or opt for quarterly compliance support to avoid future late fees."
            )

    # -------------------------
    # FINAL CA ADVICE
    # -------------------------
    if not advice["alerts"]:
        advice["recommendations"].append(
            "Overall compliance status looks healthy. Continue timely filings to stay penalty-free."
        )

    return advice
