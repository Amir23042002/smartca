from datetime import date, timedelta

def generate_compliance_calendar(user_profile):
    """
    Generate upcoming compliance obligations (next 30 days)
    """

    today = date.today()
    next_30_days = today + timedelta(days=30)

    calendar = {
        "urgent": [],
        "upcoming": [],
        "info": []
    }

    # =========================
    # GST COMPLIANCE
    # =========================
    if user_profile.get("gst_registered"):
        # GSTR-3B (Monthly)
        gstr_3b_due = date(today.year, today.month, 20)

        if today <= gstr_3b_due <= next_30_days:
            calendar["urgent"].append(
                f"GSTR-3B due on {gstr_3b_due.strftime('%d %b %Y')} (Late fee ₹50/day)"
            )

        # GSTR-1 (Quarterly – assumed)
        gstr_1_due = date(today.year, today.month, 13)

        if today <= gstr_1_due <= next_30_days:
            calendar["upcoming"].append(
                f"GSTR-1 due on {gstr_1_due.strftime('%d %b %Y')}"
            )

    # =========================
    # INCOME TAX COMPLIANCE
    # =========================
    itr_due = date(today.year, 7, 31)

    if today <= itr_due <= next_30_days:
        calendar["urgent"].append(
            f"Income Tax Return due on {itr_due.strftime('%d %b %Y')} (Late fee u/s 234F)"
        )
    else:
        calendar["info"].append(
            f"Next ITR due date: {itr_due.strftime('%d %b %Y')}"
        )

    # =========================
    # FINAL CLEANUP
    # =========================
    if not calendar["urgent"] and not calendar["upcoming"]:
        calendar["info"].append(
            "No major compliance due in the next 30 days."
        )

    return calendar
