def combined_advice(income, gst, penalty):
    response = []

    if income:
        response.append("Income tax planning done")

    if gst:
        response.append("GST compliance required")

    if penalty and penalty["total_penalty"] > 0:
        response.append("Avoid delay, penalties are increasing")

    return response
