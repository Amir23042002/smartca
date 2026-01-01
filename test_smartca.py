from orchestrator.decision_flow import handle_compliance_calendar

user_profile = {
    "gst_registered": True
}

calendar = handle_compliance_calendar(user_profile)

print("\n=== SMARTCA COMPLIANCE CALENDAR ===\n")

for key, items in calendar.items():
    print(key.upper(), ":")
    for item in items:
        print(" -", item)
