import re


# Validate candidate name
def validate_name(name):

    name = name.strip()

    if not name:
        return False, "Name is missing."

    if len(name) < 2:
        return False, "Name is too short."

    if not re.fullmatch(r"[A-Za-z][A-Za-z .'-]*", name):
        return False, "Name contains invalid characters."

    return True, "Name is valid."


# Validate email address
def validate_email(email):

    email = email.strip()

    if not email:
        return False, "Email address is missing."

    email_pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if not re.fullmatch(email_pattern, email):
        return False, "Email format is invalid."

    return True, "Email is valid."


# Validate Indian mobile number
def validate_phone(phone):

    phone = phone.strip()

    if not phone:
        return False, "Phone number is missing."

    # Remove spaces and hyphens
    phone = re.sub(r"[\s-]", "", phone)

    # Remove Indian country code if present
    if phone.startswith("+91"):
        phone = phone[3:]
    elif phone.startswith("91") and len(phone) == 12:
        phone = phone[2:]

    if not re.fullmatch(r"[6-9]\d{9}", phone):
        return False, "Phone number must be a valid 10-digit Indian mobile number."

    return True, "Phone number is valid."


# Validate address

def validate_address(address):

    address = address.strip()

    if not address:
        return False, "Address is missing."

    # Check for a six-digit Indian PIN code
    pincode_pattern = r"\b[1-9][0-9]{5}\b"

    if not re.search(pincode_pattern, address):
        return False, "Please provide a valid 6-digit Indian PIN code."

    # Check basic address completeness
    if len(address) < 15:
        return False, "Address appears incomplete."

    return True, "Address format is valid."

