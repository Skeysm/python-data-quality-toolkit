from collections.abc import Sequence
from typing import Any


def detect_duplicates(
    records: list[dict[str, Any]],
    subset: Sequence[str] | None = None,
) -> list[dict[str, int]]:
    """
    Detect duplicate records in a dataset.

    Args:
        records: Dataset containing dictionaries.
        subset: Optional columns used to identify duplicates.
                If None, all discovered columns are considered.

    Returns:
        A list containing the index of each duplicate
        and the index of its first occurrence.
    """

    if not records:
        return []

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
        columns = list(subset)

    # Step 2: Track previously encountered records
    seen = {}

    duplicates = []

    # Step 3: Compare records
    for index, record in enumerate(records):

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