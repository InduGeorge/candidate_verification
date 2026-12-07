
from decision_engine import make_verification_decision
from candidate_data import get_candidate, update_candidate
from validation import (
    validate_name,
    validate_email,
    validate_phone,
    validate_address
)


# Map fields to their validation functions
VALIDATORS = {
    "name": validate_name,
    "email": validate_email,
    "phone": validate_phone,
    "address": validate_address
}


# Generate a question for the candidate
def generate_question(field, reason):

    questions = {
        "name": "Could you please confirm your full name?",
        "email": "Your email address appears to be incorrect or incomplete. Could you provide the correct email address?",
        "phone": "Your phone number appears to be invalid. Could you provide your correct 10-digit mobile number?",
        "address": "Your address appears to be incomplete or invalid. Could you confirm your full address, including the PIN code?"
    }

    return questions.get(field, reason)


# Start candidate verification
def start_verification(candidate_id):

    candidate = get_candidate(candidate_id)

    if not candidate:
        return {
            "status": "Error",
            "message": "Candidate not found."
        }

    decision = make_verification_decision(candidate)

    if decision["status"] == "All Details Valid":
        return {
            "status": "Completed",
            "message": "All candidate details are valid.",
            "issues": {}
        }

    return {
        "status": "In Progress",
        "candidate": candidate,
        "issues": decision["issues"],
        "current_field": list(decision["issues"].keys())[0]
    }


# Process candidate response
def process_response(candidate_id, field, new_value):

    validator = VALIDATORS.get(field)

    if not validator:
        return {
            "status": "Error",
            "message": "Invalid field."
        }

    is_valid, message = validator(new_value)

    if not is_valid:
        return {
            "status": "Invalid",
            "message": message
        }

    return {
        "status": "Awaiting Confirmation",
        "message": "This information appears valid. Do you confirm this correction?",
        "field": field,
        "new_value": new_value
    }


# Save correction after candidate confirmation
def confirm_correction(candidate_id, field, new_value, confirmed):

    if not confirmed:
        return {
            "status": "Not Updated",
            "message": "The correction was not confirmed. Existing information remains unchanged."
        }

    success = update_candidate(
        candidate_id,
        field,
        new_value,
        confirmed=True
    )

    if success:
        return {
            "status": "Updated",
            "message": "Your information has been updated successfully."
        }

    return {
        "status": "Not Updated",
        "message": "No changes were made."
    }
