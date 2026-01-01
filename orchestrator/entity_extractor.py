import re
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_entities(text: str) -> dict:
    data = {}
    t = text.lower()
    doc = nlp(text)

    # ==================================================
    # MONEY / TURNOVER (Income Tax)
    # ==================================================
    for ent in doc.ents:
        if ent.label_ == "MONEY":
            amt = re.sub(r"[^\d.]", "", ent.text)
            if amt:
                data["turnover"] = int(float(amt))

    m = re.search(r'(\d+(?:\.\d+)?)\s*(crore|lakh|lac)', t)
    if m:
        val = float(m.group(1))
        unit = m.group(2)
        data["turnover"] = int(val * (10_000_000 if unit == "crore" else 100_000))

    # ==================================================
    # DIGITAL RECEIPTS %
    # ==================================================
    m = re.search(r'(\d+)\s*%.*(digital|online)', t)
    if m:
        data["digital_receipts_percent"] = int(m.group(1))

    # ==================================================
    # GST CALCULATION — SALES VALUE
    # ==================================================
    m = re.search(r'(sales|sale|billing|turnover)\s*(\d+(?:\.\d+)?)\s*(crore|lakh|lac)?', t)
    if m:
        val = float(m.group(2))
        unit = m.group(3)
        data["sales"] = int(val * (10_000_000 if unit == "crore" else 100_000)) if unit else int(val)

    # ==================================================
    # GST RATE (STRICT)
    # ==================================================
    m = re.search(r'(5|12|18|28)\s*%', t)
    if m:
        data["gst_rate"] = int(m.group(1))

    # ==================================================
    # INPUT TAX CREDIT (ITC)
    # ==================================================
    m = re.search(r'(itc|input credit)\s*(₹?\s*\d+)', t)
    if m:
        data["input_itc"] = int(re.sub(r"[^\d]", "", m.group(2)))

    # ==================================================
    # INTERSTATE / INTRASTATE
    # ==================================================
    if "interstate" in t:
        data["interstate"] = True
    elif "intrastate" in t or "within state" in t:
        data["interstate"] = False

    # ==================================================
    # GST RETURN TYPE (Penalty)
    # ==================================================
    if any(x in t for x in ["gstr 3b", "gstr-3b", "3b return"]):
        data["return_type"] = "GSTR-3B"

    if any(x in t for x in ["gstr 1", "gstr-1"]):
        data["return_type"] = "GSTR-1"

    # ==================================================
    # DAYS LATE
    # ==================================================
    m = re.search(r'(\d+)\s*(days|din)', t)
    if m:
        data["days_late"] = int(m.group(1))

    # ==================================================
    # TAX PAYABLE (GST Penalty)
    # ==================================================
    m = re.search(r'(tax payable|tax|amount)\s*(₹?\s*\d+)', t)
    if m:
        data["tax_payable"] = int(re.sub(r"[^\d]", "", m.group(2)))

    # ==================================================
    # NIL RETURN
    # ==================================================
    data["nil_return"] = "nil return" in t

    # ==================================================
    # COMPANY ENTITY (Company Law)
    # ==================================================
    if any(x in t for x in ["private limited", "pvt ltd", "pvt. ltd"]):
        data["entity"] = "Private Limited"
    elif "llp" in t:
        data["entity"] = "LLP"
    elif any(x in t for x in ["proprietor", "sole proprietorship", "sole owner"]):
        data["entity"] = "Proprietorship"

    # ==================================================
    # PARTNERS / DIRECTORS
    # ==================================================
    m = re.search(r'(\d+)\s*(partners|directors)', t)
    if m:
        data["partners_or_directors"] = int(m.group(1))

    # ==================================================
    # BUSINESS SCALE INTENT
    # ==================================================
    if any(x in t for x in ["scale", "expand", "grow", "funding", "investor"]):
        data["scaling_intent"] = True

    # ==================================================
    # MISSED ROC FORMS
    # ==================================================
    missed = []
    if "aoc-4" in t:
        missed.append("AOC-4")
    if "mgt-7" in t:
        missed.append("MGT-7")
    if "dir-3" in t:
        missed.append("DIR-3 KYC")

    if missed:
        data["missed_forms"] = missed

    return data
