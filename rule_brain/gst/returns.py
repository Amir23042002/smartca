def gst_return_obligation(data):
    composition = data.get("composition_scheme", False)
    turnover = data.get("turnover", 0)

    if composition:
        return {
            "scheme": "Composition",
            "returns": ["CMP-08 (Quarterly)", "GSTR-4 (Annual)"]
        }

    frequency = "Quarterly" if turnover <= 50000000 else "Monthly"

    return {
        "scheme": "Regular",
        "returns": [f"GSTR-1 ({frequency})", "GSTR-3B (Monthly)"]
    }
