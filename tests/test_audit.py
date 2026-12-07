
from candidate_data import (
    get_candidate,
    update_candidate,
    load_audit_log
)

# Check candidate details before updating
print("BEFORE UPDATE:")
print(get_candidate("CAND001"))

# Simulate candidate confirmation
result = update_candidate(
    "CAND001",
    "email",
    "audit_test@gmail.com",
    confirmed=True
)

print("\nUPDATE RESULT:")
print(result)

# Check candidate details after updating
print("\nAFTER UPDATE:")
print(get_candidate("CAND001"))

# Display audit history
print("\nAUDIT HISTORY:")
for record in load_audit_log():
    print(record)
