from validation import (
    validate_name,
    validate_email,
    validate_phone,
    validate_address
)


# Check all candidate details
def check_candidate_details(candidate):

    validation_functions = {
        "name": validate_name,
        "email": validate_email,
        "phone": validate_phone,
        "address": validate_address
    }

    issues = {}

    # Validate each candidate field
    for field, validator in validation_functions.items():

        value = candidate.get(field, "")

        is_valid, message = validator(value)

        if not is_valid:
            issues[field] = message

    return issues


# Decide whether candidate verification is required
def make_verification_decision(candidate):

    issues = check_candidate_details(candidate)

    if issues:
        return {
            "status": "Verification Required",
            "issues": issues
        }

    return {
        "status": "All Details Valid",
        "issues": {}
    }
