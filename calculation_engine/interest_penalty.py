def gst_late_fee(return_type, days_late, nil_return=False):
    if days_late <= 0:
        return 0

    if return_type not in ["GSTR-3B", "GSTR-1"]:
        return 0

    # Daily late fee
    if nil_return:
        daily_fee = 20
        max_fee = 2000
    else:
        daily_fee = 50
        max_fee = 10000

    late_fee = daily_fee * days_late
    return min(late_fee, max_fee)


def gst_interest(tax_payable, days_late):
    if tax_payable <= 0 or days_late <= 0:
        return 0

    annual_rate = 0.18
    interest = tax_payable * annual_rate * (days_late / 365)

    return round(interest, 2)
