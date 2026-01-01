def check_basic_eligibility(data):
    """
    Common eligibility checks for Income Tax
    """

    reasons = []

    if not data.get("resident", False):
        reasons.append("Assessee must be resident in India")

    if data.get("assessee_type") not in ["individual", "HUF", "firm"]:
        reasons.append("Only Individual, HUF or Firm allowed")

    return reasons
