
from collections.abc import Callable
from typing import Any

Validator = Callable[[Any], str | None]


def _validate_rules(rules: dict[str, list[Validator]]) -> None:
    """Check that validation rules are correctly configured."""

    if not isinstance(rules, dict):
        raise TypeError("rules must be a dictionary.")

    for field, validators in rules.items():
        if not isinstance(field, str) or not field.strip():
            raise ValueError("Rule field names must be non-empty strings.")

        if not isinstance(validators, list):
            raise TypeError(
                f"Validators for '{field}' must be a list."
            )

        for validator in validators:
            if not callable(validator):
                raise TypeError(
                    f"Validator for '{field}' must be callable."
                )


def validate_record(
    record: dict[str, Any],
    rules: dict[str, list[Validator]],
) -> list[dict[str, str]]:
    """Validate a record against multiple field-level rules."""

    if not isinstance(record, dict):
        raise TypeError("record must be a dictionary.")

    _validate_rules(rules)

    issues = []

    for field, validators in rules.items():
        value = record.get(field)

        for validator in validators:
            try:
                error = validator(value)

            except (ValueError, TypeError, ArithmeticError, KeyError, AttributeError) as exc:
                issues.append({
                    "field": field,
                    "message": (
                        f"Validator failed: {type(exc).__name__}: {exc}"
                    ),
                })
                continue

            if error is not None:
                if not isinstance(error, str):
                    issues.append({
                        "field": field,
                        "message": "Validator must return a string or None.",
                    })
                else:
                    issues.append({
                        "field": field,
                        "message": error,
                    })

    return issues


def validate_records(
    records: list[dict[str, Any]],
    rules: dict[str, list[Validator]],
) -> list[dict[str, Any]]:
    """Validate multiple records and collect their validation issues."""

    if not isinstance(records, list):
        raise TypeError("records must be a list.")

    _validate_rules(rules)

    results = []

    for index, record in enumerate(records):
        issues = validate_record(record, rules)

        if issues:
            results.append({
                "record_index": index,
                "issues": issues,
            })

    return results
