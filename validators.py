import re

def validate_name(name):
    return name.strip() != ""


def validate_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None


def validate_age(age):
    return isinstance(age, int) and 0 < age <= 100