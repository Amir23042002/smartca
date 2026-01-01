def apply_experience(result):
    advice = []

    if result.get("section_applied") == "44AD" and result["presumptive_income"] > 800000:
        advice.append("High income under 44AD – cash flow planning important")

    return advice
