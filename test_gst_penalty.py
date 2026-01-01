from orchestrator.decision_flow import handle_gst_late_case

user_input = {
    "return_type": "GSTR-3B",
    "days_late": 45,
    "tax_payable": 120000,
    "nil_return": False
}

result = handle_gst_late_case(user_input)

print("\n--- GST PENALTY RESULT ---\n")
for k, v in result.items():
    print(f"{k}: {v}")

