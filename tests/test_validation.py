
from validation import (
    validate_name,
    validate_email,
    validate_phone,
    validate_address
)

print("NAME VALIDATION:")
print(validate_name("Rahul Kumar"))
print(validate_name("Rahul123"))

print("\nEMAIL VALIDATION:")
print(validate_email("rahul@gmail.com"))
print(validate_email("rahul"))

print("\nPHONE VALIDATION:")
print(validate_phone("9876543210"))
print(validate_phone("98765432101"))

print("\nADDRESS VALIDATION:")
print(validate_address(""))
print(validate_address("Kochi"))
print(validate_address("MG Road, Kochi, Kerala"))
print(validate_address("MG Road, Kochi, Kerala, 682016"))
