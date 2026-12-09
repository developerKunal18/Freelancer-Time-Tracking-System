from datetime import datetime


def validate_text(value, field_name):
    value = value.strip()

    if not value:
        raise ValueError(f"{field_name} cannot be empty.")

    return value


def validate_positive_number(value, field_name):
    try:
        number = float(value)
    except ValueError:
        raise ValueError(f"{field_name} must be a valid number.")

    if number <= 0:
        raise ValueError(f"{field_name} must be greater than zero.")

    return round(number, 2)


def validate_hours(value):
    hours = validate_positive_number(value, "Hours")

    if hours > 24:
        raise ValueError("Hours cannot be greater than 24.")

    return hours


def validate_date(value):
    try:
        datetime.strptime(value, "%Y-%m-%d")
    except ValueError:
        raise ValueError("Date must be in YYYY-MM-DD format.")

    return value


def validate_status(value):
    allowed = ["Active", "Completed", "On Hold"]
    value = value.strip().title()

    if value not in allowed:
        raise ValueError(
            "Status must be Active, Completed, or On Hold."
        )

    return value
