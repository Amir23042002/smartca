# calculation_engine/gst_calculator.py

def split_gst(amount, gst_rate, interstate=False):
    """
    amount: taxable value
    gst_rate: 5 / 12 / 18 / 28
    interstate: True = IGST, False = CGST+SGST
    """
    gst_amount = amount * gst_rate / 100

    if interstate:
        return {
            "igst": round(gst_amount, 2),
            "cgst": 0.0,
            "sgst": 0.0
        }
    else:
        return {
            "igst": 0.0,
            "cgst": round(gst_amount / 2, 2),
            "sgst": round(gst_amount / 2, 2)
        }


def calculate_gst_payable(
    sales,
    gst_rate,
    input_itc=0,
    interstate=False
):
    """
    Core GST payable logic
    """

    tax_split = split_gst(sales, gst_rate, interstate)

    total_output_tax = (
        tax_split["igst"] +
        tax_split["cgst"] +
        tax_split["sgst"]
    )

    net_payable = max(total_output_tax - input_itc, 0)

    return {
        "taxable_value": sales,
        "gst_rate": gst_rate,
        "output_tax": round(total_output_tax, 2),
        "input_itc": round(input_itc, 2),
        "net_gst_payable": round(net_payable, 2),
        "tax_breakup": tax_split
    }
