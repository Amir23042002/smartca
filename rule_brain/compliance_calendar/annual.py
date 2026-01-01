def annual_compliances(entity: str):
    compliances = []

    if entity in ["Private Limited", "LLP"]:
        compliances.extend([
            {"task": "AOC-4", "due_date": "30 days from AGM"},
            {"task": "MGT-7 / 7A", "due_date": "60 days from AGM"},
            {"task": "DIR-3 KYC", "due_date": "30 September"}
        ])

    if entity == "Private Limited":
        compliances.append({
            "task": "ITR-6",
            "due_date": "31 October"
        })

    return compliances
