
from collections.abc import Sequence
from typing import Any


def detect_duplicates(
    records: list[dict[str, Any]],
    subset: Sequence[str] | None = None,
    ignore_missing: bool = False,
) -> list[dict[str, int]]:
    """
    Detect duplicate records in a dataset.

    Args:
        records: Dataset containing dictionaries.
        subset: Optional columns used to identify duplicates.
                If None, all discovered columns are considered.
        ignore_missing: If True, records with missing or None values
                        in selected columns are excluded from comparison.

    Returns:
        A list containing the index of each duplicate
        and the index of its first occurrence.
    """

    if not isinstance(records, list):
        raise TypeError("records must be a list.")

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise TypeError(
                f"Record at index {index} must be a dictionary."
            )

    if not isinstance(ignore_missing, bool):
        raise TypeError("ignore_missing must be a boolean.")

    # Step 1: Determine columns to compare
    if subset is None:
        columns = list(
            dict.fromkeys(
                key
                for record in records
                for key in record
            )
        )
    else:
        if isinstance(subset, (str, bytes)) or not isinstance(
            subset, Sequence
        ):
            raise TypeError("subset must be a sequence of column names.")

        if not subset:
            raise ValueError("subset cannot be empty.")

        if any(
            not isinstance(column, str) or not column.strip()
            for column in subset
        ):
            raise ValueError(
                "Subset column names must be non-empty strings."
            )

        columns = list(subset)

    # Step 2: Track previously encountered records
    seen = {}
    duplicates = []

    # Step 3: Compare records
    for index, record in enumerate(records):

        if ignore_missing and any(
            column not in record or record[column] is None
            for column in columns
        ):
            continue

        signature = tuple(
            (column in record, record.get(column))
            for column in columns
        )

        try:
            hash(signature)
        except TypeError as exc:
            raise TypeError(
                f"Record at index {index} contains "
                "unhashable values in the selected columns."
            ) from exc

        if signature in seen:
            duplicates.append({
                "index": index,
                "duplicate_of": seen[signature],
            })
        else:
            seen[signature] = index

    return duplicates
