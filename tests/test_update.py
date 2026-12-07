from candidate_data import get_candidate, update_candidate

# Retrieve candidate before update
print("BEFORE UPDATE:")
print(get_candidate("CAND001"))


# Test 1: Attempt update without confirmation
print("\nTEST 1: UPDATE WITHOUT CONFIRMATION")

result = update_candidate(
    "CAND001",
    "email",
    "rahul@gmail.com"
)

print("Update Successful:", result)
print("Candidate Details:", get_candidate("CAND001"))


# Test 2: Update with confirmation
print("\nTEST 2: UPDATE WITH CONFIRMATION")

result = update_candidate(
    "CAND001",
    "email",
    "rahul@gmail.com",
    confirmed=True
)

print("Update Successful:", result)


# Retrieve candidate after update
print("\nAFTER UPDATE:")
print(get_candidate("CAND001"))
