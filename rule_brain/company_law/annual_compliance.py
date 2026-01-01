def annual_compliances(entity):
    if entity == "Proprietorship":
        return [
            "Income Tax Return",
            "GST Return (if applicable)"
        ]

    if entity == "LLP":
        return [
            "Form 11 (30 May)",
            "Form 8 (30 Oct)",
            "ITR-5"
        ]

    if entity == "Private Limited":
        return [
            "AOC-4",
            "MGT-7 / 7A",
            "DIR-3 KYC",
            "ITR-6"
        ]

    return []
