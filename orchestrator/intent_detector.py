def detect_intent(text: str) -> str:
    t = text.lower()
    if any(x in t for x in
            ["due date", 
             "calendar",
             "compliance list",
             "what to file"
             ]):
          return "compliance_calendar"


def detect_intent(text: str) -> str:
    t = text.lower()

    conceptual_keywords = [
        "explain", "what is", "define", "role", "objective",
        "principle", "audit", "accounting", "law", "ethics",
        "consistency", "comparability", "standard", "icai"
    ]

    if any(k in t for k in conceptual_keywords):
        return "conceptual_query"

    # existing logic below

    # ==================================================
    # COMPANY COMPLIANCE / PENALTIES (HIGHEST PRIORITY)
    # ==================================================
    if any(x in t for x in [
        "aoc-4",
        "mgt-7",
        "mgt 7",
        "dir-3",
        "dir 3 kyc",
        "compliance",
        "due date",
        "miss ho",
        "missed",
        "penalty",
        "late filing",
        "roc filing"
    ]):
        return "company_compliance"
    # =========================
    # COMPANY LAW (HIGHEST PRIORITY)
    # =========================
    if any(x in t for x in [
        "partners",
        "partner",
        "company",
        "pvt ltd",
        "private limited",
        "llp",
        "firm",
        "incorporation",
        "register company",
        "business scale",
        "start company"
    ]):
        return "company_law"

    # =========================
    # GST CALCULATION
    # =========================
    if any(x in t for x in [
        "gst calculate",
        "gst calculation",
        "gst payable",
        "gst amount",
        "cgst",
        "sgst",
        "igst",
        "itc"
    ]):
        return "gst_calculation"

    # =========================
    # GST PENALTY
    # =========================
    if any(x in t for x in [
        "late",
        "delay",
        "penalty",
        "interest",
        "gstr 3b",
        "gstr-3b",
        "gstr 1"
    ]):
        return "gst_penalty"

    # =========================
    # GST REGISTRATION
    # =========================
    if "gst" in t:
        return "gst"

    # =========================
    # INCOME TAX
    # =========================
    if any(x in t for x in [
        "44ad",
        "income tax",
        "presumptive",
        "itr"
    ]):
        return "income_tax"
    
    


    # =========================
    # DEFAULT → COMPANY LAW (BUSINESS QUESTIONS)
    # =========================
    return "company_law"
    
    