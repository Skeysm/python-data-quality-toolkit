
import math
import re
from typing import Any


def _validate_records(records: list[dict[str, Any]]) -> None:
    """Check that records is a list of dictionaries."""

    if not isinstance(records, list):
        raise TypeError("records must be a list.")

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise TypeError(
                f"Record at index {index} must be a dictionary."
            )


def _validate_field_names(fields: list[str], parameter: str) -> None:
    """Check that field names are provided as non-empty strings."""

    if not isinstance(fields, list):
        raise TypeError(f"{parameter} must be a list.")

    for field in fields:
        if not isinstance(field, str) or not field.strip():
            raise ValueError(
                f"Each field in {parameter} must be a non-empty string."
            )


def validate_required_fields(
    records: list[dict[str, Any]],
    required_fields: list[str],
) -> list[dict[str, Any]]:
    """Check that all required fields are present and non-empty."""

    _validate_records(records)
    _validate_field_names(required_fields, "required_fields")

    issues = []

    for row_number, record in enumerate(records, start=1):
        for field in required_fields:
            value = record.get(field)

            if (
                field not in record
                or value is None
                or (isinstance(value, str) and not value.strip())
            ):
                issues.append({
                    "row": row_number,
                    "field": field,
                    "error": "missing_required_field",
                    "message": f"Required field '{field}' is missing or empty.",
                })

    return issues


EMAIL_PATTERN = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def validate_email_format(
    records: list[dict[str, Any]],
    email_fields: list[str],
) -> list[dict[str, Any]]:
    """Validate the format of email addresses."""

    _validate_records(records)
    _validate_field_names(email_fields, "email_fields")

    issues = []

    for row_number, record in enumerate(records, start=1):
        for field in email_fields:
            value = record.get(field)

            # Missing values are handled by required-field validation.
            if value is None or (
                isinstance(value, str) and not value.strip()
            ):
                continue

            if not isinstance(value, str) or not EMAIL_PATTERN.fullmatch(value):
                issues.append({
                    "row": row_number,
                    "field": field,
                    "error": "invalid_email",
                    "message": f"Field '{field}' contains an invalid email address.",
                })

    return issues


def validate_numeric_range(
    value: float,
    field: str,
    min_value: float | None = None,
    max_value: float | None = None,
    line: int | None = None,
) -> str | None:
    """Validate that a numeric value is within the allowed range."""

    if not isinstance(field, str) or not field.strip():
        raise ValueError("field must be a non-empty string.")

    if line is not None and (
        isinstance(line, bool)
        or not isinstance(line, int)
        or line < 1
    ):
        raise ValueError("line must be a positive integer.")

    for name, bound in (
        ("min_value", min_value),
        ("max_value", max_value),
    ):
        if bound is not None:
            if isinstance(bound, bool) or not isinstance(bound, (int, float)):
                raise TypeError(f"{name} must be numeric.")

            if not math.isfinite(bound):
                raise ValueError(f"{name} must be finite.")

    if (
        min_value is not None
        and max_value is not None
        and min_value > max_value
    ):
        raise ValueError("min_value cannot exceed max_value.")

    location = f"Line {line}, field '{field}'" if line else f"Field '{field}'"

    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return f"{location}: value '{value}' is not numeric."

    if not math.isfinite(value):
        return f"{location}: value '{value}' is not finite."

    if min_value is not None and value < min_value:
        return (
            f"{location}: value '{value}' is below "
            f"the minimum allowed value ({min_value})."
        )

    if max_value is not None and value > max_value:
        return (
            f"{location}: value '{value}' exceeds "
            f"the maximum allowed value ({max_value})."
        )

    return None