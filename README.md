# Candidate Verification System

A rule-based conversational application built using Python and Streamlit to validate and verify candidate information for HR interview processes.

The system checks existing candidate details, identifies missing or invalid information, asks candidates to provide corrections, and updates records only after confirmation. It also maintains an audit trail of confirmed changes.

## Project Overview

During the recruitment process, candidate information such as names, email addresses, phone numbers, and residential addresses needs to be accurate and complete.

This project provides a simple automated approach to candidate detail verification. Instead of asking candidates to verify every field, the system identifies only the fields that require attention and guides them through the correction process.

The application uses predefined validation rules and conditional logic to simulate a conversational verification agent. It does not depend on an external AI API or large language model.

## Key Features

- **Candidate Data Retrieval:** Retrieves existing candidate information from JSON files.
- **Field-Level Validation:** Validates names, email addresses, Indian mobile numbers, and residential addresses.
- **Intelligent Field Identification:** Identifies only the fields that fail validation.
- **Dynamic Question Generation:** Generates relevant questions based on the field requiring correction.
- **Response Validation:** Validates candidate-provided information before accepting corrections.
- **Candidate Confirmation:** Requires explicit confirmation before updating existing information.
- **Audit Trail:** Records confirmed changes, including previous values, updated values, timestamps, and candidate IDs.
- **Streamlit Interface:** Provides an interactive interface for candidate verification and information updates.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application logic and backend processing |
| Streamlit | Interactive web application |
| JSON | Candidate data and audit log storage |
| Regular Expressions (`re`) | Field validation |
| `datetime` | Audit timestamps |
| `pathlib` | File and directory management |

## Project Structure

```text
candidate-verification-system/
│
├── app.py
├── candidate_data.py
├── validation.py
├── decision_engine.py
├── ai_agent.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   ├── candidates.json
│   └── audit_log.json
│
└── tests/
    ├── __init__.py
    ├── test_data.py
    ├── test_update.py
    ├── test_audit.py
    ├── test_validation.py
    ├── test_decision.py
    └── test_agent.py
```

The `data` directory stores candidate records and audit history. These JSON files are maintained locally and excluded from the public Git repository.

## Application Architecture

The application is organised into separate modules, with each module responsible for a specific part of the verification process.

### 1. `app.py` – User Interface

- Provides the Streamlit interface.
- Allows candidate selection.
- Displays existing candidate information.
- Presents verification questions.
- Collects candidate responses and confirmations.
- Displays audit history.

### 2. `candidate_data.py` – Data Management

- Loads and saves candidate records.
- Generates unique candidate IDs.
- Retrieves individual candidate records.
- Updates candidate information after confirmation.
- Maintains the audit log.

### 3. `validation.py` – Field Validation

Contains individual validation functions for:

- Name
- Email address
- Indian mobile number
- Residential address

### 4. `decision_engine.py` – Verification Decisions

- Executes the validation functions against candidate information.
- Identifies invalid or incomplete fields.
- Returns the verification status and reasons for validation failures.

### 5. `ai_agent.py` – Conversational Verification Logic

- Initiates candidate verification.
- Generates questions based on identified issues.
- Processes and validates candidate responses.
- Requests confirmation before updating information.

The conversational agent is rule-based and uses predefined logic rather than an external LLM.

## Verification Workflow

1. Retrieve the candidate's existing information.
2. Validate all four candidate fields.
3. Identify fields that require verification.
4. Generate a relevant question for the first field requiring correction.
5. Collect the candidate's response.
6. Validate the newly provided information.
7. Request candidate confirmation.
8. Update the candidate record only after confirmation.
9. Record the confirmed change in the audit log.
10. Continue with the remaining fields until verification is complete.

## Validation Rules

| Field | Validation criteria |
|---|---|
| Name | Must not be empty, must contain at least two characters, and must follow the permitted character format. |
| Email | Must follow a basic valid email address format. |
| Phone | Must be a valid 10-digit Indian mobile number, with optional Indian country code handling. |
| Address | Must not be empty, must contain a six-digit Indian PIN code, and must meet the minimum length requirement. |

**Note:** These are format-based validation rules. The application does not verify the actual existence of email addresses, mobile numbers, or postal addresses.

## Installation and Setup

### Prerequisites

- Python 3.11 or a compatible Python version.
- Git.
- Visual Studio Code (recommended).

### 1. Clone the repository

```bash
git clone https://github.com/InduGeorge/candidate_verification.git
```


### 2. Navigate to the project directory

```bash
cd candidate-verification-system
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## Testing

The project includes individual test scripts for its main modules.

Run the tests from the project root directory using:

```bash
python -m tests.test_validation
python -m tests.test_data
python -m tests.test_update
python -m tests.test_audit
python -m tests.test_decision
python -m tests.test_agent
```

These scripts test:

- Field validation.
- Candidate creation and retrieval.
- Confirmation-based updates.
- Audit log recording.
- Verification decision-making.
- Conversational verification workflow.

**Note:** These are manual test scripts that display results in the terminal. Some tests modify the candidate JSON file and audit history. Use test data when executing them.

## Data Storage

Candidate records and audit history are stored in JSON files:

- `data/candidates.json` – Stores candidate information.
- `data/audit_log.json` – Stores the history of confirmed corrections.

The application uses local file-based storage. The JSON files are excluded from version control to avoid publishing candidate information.

For deployment or production use, persistent database storage should be considered instead of relying on local JSON files.

## Limitations

- Validation is based on predefined rules and regular expressions.
- Email addresses and phone numbers are not verified through external services.
- Address validation checks format and PIN code presence, not actual postal validity.
- The conversational agent follows predefined logic and is not powered by an LLM.
- JSON-based storage is suitable for this prototype but is not designed for concurrent users or production-scale data management.


## Project Purpose

This project was developed as a technical assignment to demonstrate Python programming, modular application design, data validation, rule-based conversational logic, data persistence, audit logging, and Streamlit application development.
