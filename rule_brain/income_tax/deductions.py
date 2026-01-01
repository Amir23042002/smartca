def applicable_deductions(data):
    """
    Deductions are generally NOT allowed under 44AD
    except Chapter VIA in limited cases.
    """

    return {
        "allowed": False,
        "message": "No business deductions allowed under Section 44AD"
    }
