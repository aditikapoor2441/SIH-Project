import re

def validate_name(name):

    name = name.strip()

    if len(name) < 3:
        return False, "Name must contain at least 3 letters."

    if len(name.split()) < 2:
        return False, "Please enter both first and last name."

    if not re.fullmatch(r"[A-Za-z ]+", name):
        return False, "Name can only contain letters."

    return True, ""


def validate_age(age):

    try:
        age = int(age)
    except:
        return False, "Age must be a number."

    if age <= 0:
        return False, "Age cannot be zero or negative."

    if age > 120:
        return False, "Age is unrealistic."

    return True, ""


def validate_gender(gender):

    gender = gender.lower().strip()

    if gender not in ("male", "female"):
        return False, "Gender must be Male or Female."

    return True, ""


def validate_contact(contact):

    if not contact.isdigit():
        return False, "Phone number must contain only digits."

    if len(contact) != 10:
        return False, "Phone number must contain exactly 10 digits."

    return True, ""


def validate_address(address):

    if len(address.strip()) < 5:
        return False, "Address is too short."

    return True, ""