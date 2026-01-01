def company_penalties(entity, missed_forms):
    penalties = []

    for form in missed_forms:
        if entity == "LLP" and form == "Form 11":
            penalties.append({
                "form": "Form 11",
                "penalty": "₹100 per day (No maximum cap)"
            })

        if entity == "Private Limited" and form == "AOC-4":
            penalties.append({
                "form": "AOC-4",
                "penalty": "₹100 per day (Max ₹2,00,000)"
            })

        if entity == "Private Limited" and form == "MGT-7":
            penalties.append({
                "form": "MGT-7",
                "penalty": "₹100 per day (Max ₹2,00,000)"
            })

        if entity == "Private Limited" and form == "DIR-3 KYC":
            penalties.append({
                "form": "DIR-3 KYC",
                "penalty": "₹5,000 late fee"
            })

    return penalties
