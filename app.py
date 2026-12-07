import streamlit as st

from candidate_data import (
    load_candidates,
    get_candidate,
    load_audit_log
)

from ai_agent import (
    start_verification,
    generate_question,
    process_response,
    confirm_correction
)


# --------------------------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Candidate Verification System",
    page_icon="👤",
    layout="centered"
)


# --------------------------------------------------
# 2. INITIALISE SESSION STATE
# --------------------------------------------------

session_defaults = {
    "verification_active": False,
    "verification_fields": [],
    "verification_issues": {},
    "verification_index": 0,
    "active_candidate_id": None,
    "pending_correction": None,
    "feedback": "",
    "verification_complete": False,
    "manual_update_pending": None,
    "manual_update_feedback": ""
}

for key, default_value in session_defaults.items():
    if key not in st.session_state:
        st.session_state[key] = default_value


# --------------------------------------------------
# 3. PAGE TITLE
# --------------------------------------------------

st.title("Candidate Detail Verification")

st.write(
    "An automated system to review candidate information, "
    "identify issues and verify corrections."
)

st.markdown("---")


# --------------------------------------------------
# 4. LOAD CANDIDATE DATA
# --------------------------------------------------

candidates = load_candidates()

if not candidates:
    st.warning("No candidate records are available.")
    st.stop()


# --------------------------------------------------
# 5. SELECT CANDIDATE
# --------------------------------------------------

st.subheader("Select Candidate")

candidate_ids = list(candidates.keys())

selected_candidate_id = st.selectbox(
    "Candidate ID",
    candidate_ids,
    disabled=st.session_state.verification_active
)

candidate = get_candidate(selected_candidate_id)

if not candidate:
    st.error("Candidate record could not be retrieved.")
    st.stop()


# Clear a pending manual update if the candidate changes
pending_manual = st.session_state.manual_update_pending

if (
    pending_manual
    and pending_manual["candidate_id"] != selected_candidate_id
):
    st.session_state.manual_update_pending = None
    st.session_state.manual_update_feedback = ""


# --------------------------------------------------
# 6. DISPLAY EXISTING CANDIDATE DETAILS
# --------------------------------------------------

st.subheader("Existing Candidate Details")

st.write("**Candidate ID:**", selected_candidate_id)
st.write("**Name:**", candidate.get("name", ""))
st.write("**Email:**", candidate.get("email", ""))
st.write("**Phone:**", candidate.get("phone", ""))
st.write("**Address:**", candidate.get("address", ""))


# --------------------------------------------------
# 7. START VERIFICATION
# --------------------------------------------------

if st.button(
    "Start Verification",
    type="primary",
    disabled=st.session_state.verification_active
):

    result = start_verification(selected_candidate_id)

    # Reset previous verification session data
    st.session_state.active_candidate_id = selected_candidate_id
    st.session_state.pending_correction = None
    st.session_state.feedback = ""
    st.session_state.verification_index = 0
    st.session_state.verification_complete = False

    if result["status"] == "In Progress":

        st.session_state.verification_fields = list(
            result["issues"].keys()
        )

        st.session_state.verification_issues = result["issues"]

        st.session_state.verification_active = True

    elif result["status"] == "Completed":

        st.session_state.verification_active = False
        st.session_state.verification_complete = True
        st.session_state.verification_fields = []

    else:

        st.error(result.get("message", "Unable to start verification."))

    st.experimental_rerun()


# --------------------------------------------------
# 8. CANDIDATE VERIFICATION WORKFLOW
# --------------------------------------------------

if st.session_state.verification_active:

    st.markdown("---")
    st.subheader("Candidate Verification")

    fields = st.session_state.verification_fields
    index = st.session_state.verification_index

    if index < len(fields):

        field = fields[index]

        question = generate_question(
            field,
            st.session_state.verification_issues[field]
        )

        st.info(question)

        # Display feedback if any
        if st.session_state.feedback:
            st.warning(st.session_state.feedback)

        pending = st.session_state.pending_correction

        # ------------------------------------------
        # 8A. WAITING FOR CANDIDATE CONFIRMATION
        # ------------------------------------------

        if pending:

            st.write("**Proposed correction:**")
            st.write(pending["new_value"])

            col1, col2 = st.columns(2)

            with col1:

                if st.button(
                    "Confirm Correction",
                    type="primary"
                ):

                    result = confirm_correction(
                        st.session_state.active_candidate_id,
                        pending["field"],
                        pending["new_value"],
                        confirmed=True
                    )

                    st.session_state.feedback = result["message"]
                    st.session_state.pending_correction = None
                    st.session_state.verification_index += 1

                    st.experimental_rerun()

            with col2:

                if st.button("Keep Existing Information"):

                    st.session_state.pending_correction = None

                    st.session_state.verification_index += 1

                    st.session_state.feedback = (
                        "Existing information was retained."
                    )

                    st.experimental_rerun()

        # ------------------------------------------
        # 8B. COLLECT CANDIDATE RESPONSE
        # ------------------------------------------

        else:

            answer = st.text_input(
                "Enter the corrected information",
                key=(
                    f"answer_{st.session_state.active_candidate_id}_"
                    f"{field}_{index}"
                )
            )

            if st.button("Submit Response"):

                if not answer.strip():

                    st.session_state.feedback = (
                        "Please enter your response."
                    )

                else:

                    result = process_response(
                        st.session_state.active_candidate_id,
                        field,
                        answer
                    )

                    if result["status"] == "Awaiting Confirmation":

                        st.session_state.pending_correction = result
                        st.session_state.feedback = ""

                    else:

                        st.session_state.feedback = result["message"]

                st.experimental_rerun()

    # ----------------------------------------------
    # 8C. ALL IDENTIFIED FIELDS HAVE BEEN REVIEWED
    # ----------------------------------------------

    else:

        st.session_state.verification_active = False
        st.session_state.verification_complete = True

        st.experimental_rerun()


# --------------------------------------------------
# 9. VERIFICATION COMPLETION MESSAGE
# --------------------------------------------------

if st.session_state.verification_complete:

    st.success("Verification session completed.")

    st.write(
        "All identified fields have been reviewed. "
        "Only confirmed corrections were saved."
    )


# --------------------------------------------------
# 10. UPDATE CANDIDATE DETAILS
# --------------------------------------------------

st.markdown("---")
st.subheader("Update Candidate Details")

if st.session_state.verification_active:

    st.info(
        "Please complete the current verification session "
        "before starting an independent update."
    )

else:

    with st.expander("Update Previously Verified Information"):

        st.write(
            "Select any candidate field and submit a new value. "
            "The system will validate the information before "
            "asking for confirmation."
        )

        field_labels = {
            "name": "Name",
            "email": "Email",
            "phone": "Phone Number",
            "address": "Address"
        }

        selected_field = st.selectbox(
            "Select the field to update",
            options=list(field_labels.keys()),
            format_func=lambda field: field_labels[field],
            key="manual_update_field"
        )

        # Retrieve the latest saved candidate information
        current_candidate = get_candidate(selected_candidate_id)

        st.write(
            "**Current value:**",
            current_candidate.get(selected_field, "")
        )

        new_value = st.text_input(
            "Enter the new information",
            key="manual_update_value"
        )

        if st.button("Submit Update"):

            if not new_value.strip():

                st.session_state.manual_update_feedback = (
                    "Please enter the new information."
                )

            elif (
                new_value.strip()
                == str(current_candidate.get(selected_field, "")).strip()
            ):

                st.session_state.manual_update_feedback = (
                    "The new value is the same as the existing value."
                )

            else:

                result = process_response(
                    selected_candidate_id,
                    selected_field,
                    new_value
                )

                if result["status"] == "Awaiting Confirmation":

                    st.session_state.manual_update_pending = {
                        "candidate_id": selected_candidate_id,
                        "field": result["field"],
                        "new_value": result["new_value"]
                    }

                    st.session_state.manual_update_feedback = ""

                else:

                    st.session_state.manual_update_feedback = (
                        result["message"]
                    )

            st.experimental_rerun()

        # Display update feedback
        if st.session_state.manual_update_feedback:

            st.warning(
                st.session_state.manual_update_feedback
            )

        # ------------------------------------------
        # WAITING FOR MANUAL UPDATE CONFIRMATION
        # ------------------------------------------

        pending_update = st.session_state.manual_update_pending

        if (
            pending_update
            and pending_update["candidate_id"] == selected_candidate_id
        ):

            st.markdown("---")

            st.write("**Proposed update:**")

            st.write(
                field_labels[pending_update["field"]],
                ":",
                pending_update["new_value"]
            )

            col1, col2 = st.columns(2)

            with col1:

                if st.button(
                    "Confirm Update",
                    type="primary"
                ):

                    result = confirm_correction(
                        selected_candidate_id,
                        pending_update["field"],
                        pending_update["new_value"],
                        confirmed=True
                    )

                    st.session_state.manual_update_feedback = (
                        result["message"]
                    )

                    st.session_state.manual_update_pending = None

                    st.experimental_rerun()

            with col2:

                if st.button("Cancel Update"):

                    st.session_state.manual_update_pending = None

                    st.session_state.manual_update_feedback = (
                        "Update cancelled. Existing information remains unchanged."
                    )

                    st.experimental_rerun()


# --------------------------------------------------
# 11. AUDIT HISTORY
# --------------------------------------------------

st.markdown("---")
st.subheader("Audit History")

audit_records = load_audit_log()

candidate_audit_records = [
    record
    for record in audit_records
    if record.get("candidate_id") == selected_candidate_id
]

if candidate_audit_records:

    for record in reversed(candidate_audit_records):

        with st.expander(
            f"{record['field'].title()} - {record['timestamp']}"
        ):

            st.write("**Old value:**", record["old_value"])
            st.write("**New value:**", record["new_value"])
            st.write("**Status:**", record["status"])

else:

    st.info(
        "No audit records available for this candidate."
    )
