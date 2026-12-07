from candidate_data import add_candidate, load_candidates, DATA_FILE

# Add a sample candidate
candidate_id = add_candidate(
    "Rahul Kumar",
    "hiii",
    "98765432101",
    "Kochi"
)

print("\nCandidate added:", candidate_id)

# Retrieve all candidates
candidates = load_candidates()

print("\nCandidate Records:")
print(candidates)

print("\nSaved file location:")
print(DATA_FILE)
