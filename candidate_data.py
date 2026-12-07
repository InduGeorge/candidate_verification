import json
from pathlib import Path
from datetime import datetime

# Get the project directory
BASE_DIR = Path(__file__).resolve().parent

# Define the data storage location
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DATA_FILE = DATA_DIR / "candidates.json"
AUDIT_FILE = DATA_DIR / "audit_log.json"


# Load candidate records
def load_candidates():

    if not DATA_FILE.exists():
        return {}

    with open(DATA_FILE, "r") as file:
        return json.load(file)


# Save candidate records
def save_candidates(candidates):

    with open(DATA_FILE, "w") as file:
        json.dump(candidates, file, indent=4)


# Add a new candidate
def add_candidate(name, email, phone, address):

    candidates = load_candidates()

    # Generate a unique candidate ID
    existing_ids = [
        int(cid.replace("CAND", ""))
        for cid in candidates.keys()
    ]

    next_id = max(existing_ids, default=0) + 1

    candidate_id = f"CAND{next_id:03d}"

    candidates[candidate_id] = {
        "name": name,
        "email": email,
        "phone": phone,
        "address": address,
        "status": "Not Started"
    }

    save_candidates(candidates)

    return candidate_id


# Retrieve a specific candidate
def get_candidate(candidate_id):

    candidates = load_candidates()

    return candidates.get(candidate_id)

# Update candidate information
def update_candidate(candidate_id, field, new_value, confirmed=False):

    candidates = load_candidates()

    # Check whether candidate exists
    if candidate_id not in candidates:
        return False

    # Allow only approved fields
    if field not in ["name", "email", "phone", "address"]:
        return False

    # Do not update without confirmation
    if not confirmed:
        return False

    # Retrieve old value
    old_value = candidates[candidate_id][field]

    # Avoid unnecessary changes
    if old_value == new_value:
        return False

    # Update candidate information
    candidates[candidate_id][field] = new_value

    save_candidates(candidates)

    # Record the change
    audit_records = load_audit_log()

    audit_entry = {
        "candidate_id": candidate_id,
        "field": field,
        "old_value": old_value,
        "new_value": new_value,
        "timestamp": datetime.now().isoformat(
            timespec="seconds"
        ),
        "status": "Confirmed"
    }

    audit_records.append(audit_entry)

    save_audit_log(audit_records)

    return True


# Load audit history
def load_audit_log():

    if not AUDIT_FILE.exists():
        return []

    with open(AUDIT_FILE, "r") as file:
        return json.load(file)


# Save audit history
def save_audit_log(audit_records):

    with open(AUDIT_FILE, "w") as file:
        json.dump(audit_records, file, indent=4)


# Display the actual storage location
print("Candidate data location:", DATA_FILE)
