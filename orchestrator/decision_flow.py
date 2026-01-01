# =========================
# IMPORTS
# =========================
from rule_brain.income_tax.slabs import section_44AD
from rule_brain.income_tax.section_44AD_advanced import check_44AD_lock_in
from rule_brain.income_tax.itr_selector import select_itr

from calculation_engine.tax_calculator import (
    calculate_old_regime_tax,
    calculate_new_regime_tax
)

from rule_brain.gst.registration import check_gst_registration
from rule_brain.gst.returns import gst_return_obligation
from calculation_engine.interest_penalty import gst_late_fee, gst_interest
from calculation_engine.gst_calculator import calculate_gst_payable

from experience_brain.combined_advice import generate_combined_advice
from experience_brain.compliance_calendar import generate_compliance_calendar

from rule_brain.company_law.entity_selector import recommend_entity
from rule_brain.company_law.incorporation import incorporation_requirements
from rule_brain.company_law.annual_compliance import annual_compliances as company_annual
from rule_brain.company_law.due_dates import company_due_dates
from rule_brain.company_law.penalties import company_penalties

from rule_brain.compliance_calendar.monthly import monthly_compliances
from rule_brain.compliance_calendar.quarterly import quarterly_compliances
from rule_brain.compliance_calendar.annual import annual_compliances


# =========================
# 🔒 SAFETY NORMALIZER (MAIN FIX)
# =========================
def ensure_dict(data, key="entity", default="Private Limited"):
    """
    - Agar string aaye → dict bana do
    - Agar None aaye → default dict
    - Agar dict aaye → as-is
    """
    if isinstance(data, str):
        return {key: data}
    if data is None:
        return {key: default}
    return data


# =========================
# INCOME TAX
# =========================
def handle_income_tax_case(user_data):
    user_data = ensure_dict(user_data)

    result_44AD = section_44AD(user_data)

    if not result_44AD["eligible"]:
        return {
            "eligible": False,
            "reasons": result_44AD["reasons"]
        }

    lock_in = check_44AD_lock_in(user_data)
    income = result_44AD["presumptive_income"]

    itr_info = select_itr({
        "presumptive": True,
        "audit_required": lock_in["audit_required"],
        "business_income": True,
        "has_salary": user_data.get("has_salary", False)
    })

    return {
        "section_applied": "44AD",
        "presumptive_income": income,
        "old_regime_tax": calculate_old_regime_tax(income),
        "new_regime_tax": calculate_new_regime_tax(income),
        "audit_required": lock_in["audit_required"],
        "audit_reasons": lock_in["reasons"],
        "itr": itr_info["itr"],
        "itr_reasons": itr_info["reasons"]
    }


# =========================
# GST REGISTRATION / RETURNS
# =========================
def handle_gst_case(user_data):
    user_data = ensure_dict(user_data)

    registration = check_gst_registration(user_data)

    if not registration["gst_required"]:
        return {
            "gst_required": False,
            "message": "GST registration not mandatory"
        }

    returns = gst_return_obligation(user_data)

    return {
        "gst_required": True,
        "registration_reasons": registration["reasons"],
        "scheme": returns["scheme"],
        "returns": returns["returns"]
    }


# =========================
# GST LATE FEE / INTEREST
# =========================
def handle_gst_late_case(user_data):
    user_data = ensure_dict(user_data)

    late_fee = gst_late_fee(
        user_data.get("return_type"),
        user_data.get("days_late", 0),
        user_data.get("nil_return", False)
    )

    interest = gst_interest(
        user_data.get("tax_payable", 0),
        user_data.get("days_late", 0)
    )

    return {
        "return_type": user_data.get("return_type"),
        "days_late": user_data.get("days_late", 0),
        "late_fee": late_fee,
        "interest": interest,
        "total_penalty": late_fee + interest
    }


# =========================
# GST CALCULATION
# =========================
def handle_gst_calculation(user_data):
    user_data = ensure_dict(user_data)

    return calculate_gst_payable(
        sales=user_data.get("sales", 0),
        gst_rate=user_data.get("gst_rate", 0),
        input_itc=user_data.get("input_itc", 0),
        interstate=user_data.get("interstate", False)
    )


# =========================
# COMPANY LAW – FORMATION
# =========================
def handle_company_law_case(data):
    data = ensure_dict(data)

    entity_info = recommend_entity(
        turnover=data.get("turnover", 0),
        owners=data.get("owners", 1)
    )

    return {
        "recommended_entity": entity_info["entity"],
        "reasons": entity_info["reasons"],
        "incorporation": incorporation_requirements(entity_info["entity"]),
        "annual_compliances": company_annual(entity_info["entity"])
    }


# =========================
# COMPANY COMPLIANCE – ROC
# =========================
def handle_company_compliance_case(data):
    data = ensure_dict(data)

    entity = data.get("entity", "Private Limited")
    missed_forms = data.get("missed_forms", [])

    return {
        "entity": entity,
        "due_dates": company_due_dates(entity),
        "penalties": company_penalties(entity, missed_forms)
    }


# =========================
# COMPLIANCE CALENDAR (MONTHLY / Q / ANNUAL)
# =========================
def handle_compliance_calendar(data):
    entity = data.get("entity", "Private Limited")

    gst_info = check_gst_registration(data)

    profile = {
        "entity": entity,
        "gst_required": gst_info["gst_required"]
    }

    return {
        "entity": entity,
        "gst_required": profile["gst_required"],
        "monthly": monthly_compliances(profile),
        "quarterly": quarterly_compliances(profile),
        "annual": annual_compliances(entity)  # ✅ STRING EXPECTED
    }



# =========================
# COMBINED ADVICE
# =========================
def handle_combined_advice(income_tax_result, gst_result=None, gst_penalty_result=None):
    return generate_combined_advice(
        income_tax_result,
        gst_result,
        gst_penalty_result
    )
