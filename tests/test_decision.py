from decision_engine import make_verification_decision

candidate = {
    "name": "Rahul Kumar",
    "email": "rahul",
    "phone": "98765432101",
    "address": "Kochi"
}

result = make_verification_decision(candidate)

print("VERIFICATION DECISION:")
print(result)

print("\nFIELDS REQUIRING VERIFICATION:")

for field, reason in result["issues"].items():
    print(f"{field}: {reason}")
