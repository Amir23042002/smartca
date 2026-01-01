def quarterly_compliances(data: dict):
    entity = data.get("entity")
    gst_required = data.get("gst_required", False)

    if gst_required:
        return [
            {"task": "GSTR-1", "due_date": "13th of next month"}
        ]

    return []
