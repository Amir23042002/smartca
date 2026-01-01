def monthly_compliances(data: dict):
    entity = data.get("entity")
    gst_required = data.get("gst_required", False)

    compliances = []

    # GST monthly return – sirf agar GST required ho
    if gst_required:
        compliances.append({
            "task": "GSTR-3B",
            "due_date": "20th of next month"
        })

    # TDS – sirf company / LLP
    if entity in ["Private Limited", "LLP"]:
        compliances.append({
            "task": "TDS Payment",
            "due_date": "7th of next month"
        })

    return compliances
