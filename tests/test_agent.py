
from ai_agent import (
    start_verification,
    generate_question,
    process_response,
    confirm_correction
)

candidate_id = "CAND004"

# Start verification
result = start_verification(candidate_id)

print("VERIFICATION STARTED:")
print(result)

if result["status"] == "In Progress":

    field = result["current_field"]

    print("\nQUESTION:")
    print(generate_question(
        field,
        result["issues"][field]
    ))

    # Simulate candidate response
    candidate_answer = {
    "name": "Rahul Kumar",
    "email": "rahul.new@gmail.com",
    "phone": "9876543210",
    "address": "MG Road, Kochi, Kerala, 682016"}[field]
    print("\nCANDIDATE RESPONSE:")
    print(candidate_answer)

    # Validate response
    response = process_response(
        candidate_id,
        field,
        candidate_answer
    )

    print("\nVALIDATION RESULT:")
    print(response)

    # Simulate candidate confirmation
    if response["status"] == "Awaiting Confirmation":

        confirmation = confirm_correction(
            candidate_id,
            field,
            response["new_value"],
            confirmed=True
        )

        print("\nUPDATE RESULT:")
        print(confirmation)
