def company_due_dates(entity):
    if entity == "Proprietorship":
        return [
            {"form": "ITR", "due_date": "31 July"}
        ]

    if entity == "LLP":
        return [
            {"form": "Form 11", "due_date": "30 May"},
            {"form": "Form 8", "due_date": "30 October"},
            {"form": "ITR-5", "due_date": "31 July"}
        ]

    if entity == "Private Limited":
        return [
            {"form": "AOC-4", "due_date": "30 days from AGM"},
            {"form": "MGT-7 / 7A", "due_date": "60 days from AGM"},
            {"form": "DIR-3 KYC", "due_date": "30 September"},
            {"form": "ITR-6", "due_date": "31 October"}
        ]

    return []
