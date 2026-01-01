def recommend_entity(turnover, owners, liability_concern=False):
    reasons = []

    if owners == 1 and turnover <= 2000000:
        return {
            "entity": "Proprietorship",
            "reasons": ["Single owner", "Low compliance", "Low cost"]
        }

    if owners <= 2 and turnover <= 4000000:
        return {
            "entity": "LLP",
            "reasons": ["Limited liability", "Lower compliance than Pvt Ltd"]
        }

    return {
        "entity": "Private Limited",
        "reasons": [
            "Scalable structure",
            "Better funding options",
            "Limited liability"
        ]
    }
