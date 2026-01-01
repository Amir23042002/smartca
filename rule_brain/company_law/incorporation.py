def incorporation_requirements(entity):
    if entity == "Proprietorship":
        return {
            "documents": ["PAN", "Aadhaar", "Bank Account"],
            "timeline": "1–2 days",
            "govt_fees": 0
        }

    if entity == "LLP":
        return {
            "documents": [
                "PAN of Partners",
                "Aadhaar of Partners",
                "Address Proof",
                "LLP Agreement"
            ],
            "timeline": "7–10 days",
            "govt_fees": 2000
        }

    if entity == "Private Limited":
        return {
            "documents": [
                "PAN & Aadhaar of Directors",
                "Address Proof",
                "MOA & AOA"
            ],
            "timeline": "10–15 days",
            "govt_fees": 6000
        }

    return {}
