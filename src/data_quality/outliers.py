
import math
from collections.abc import Sequence
from numbers import Real
from typing import Any


def detect_outliers(
    records: list[dict[str, Any]],
    column: str,
    multiplier: float = 1.5,
) -> list[dict[str, Any]]:
    """
    Detect numerical outliers using the IQR method.

    Args:
        records: Dataset containing dictionaries.
        column: Column to analyze.
        multiplier: IQR multiplier used to calculate boundaries.

    Returns:
        A list containing the index, value, lower bound
        and upper bound of each outlier.

    Raises:
        TypeError: If records or numeric values have invalid types.
        ValueError: If the column or multiplier is invalid.
    """

    if not isinstance(records, list):
        raise TypeError("records must be a list.")

    if not isinstance(column, str) or not column.strip():
        raise ValueError("Column must be a non-empty string.")

    if isinstance(multiplier, bool) or not isinstance(multiplier, Real):
        raise TypeError("Multiplier must be a real number.")

    try:
        multiplier = float(multiplier)
    except OverflowError as exc:
        raise ValueError("Multiplier must be finite.") from exc

    if not math.isfinite(multiplier):
        raise ValueError("Multiplier must be finite.")

    if multiplier <= 0:
        raise ValueError("Multiplier must be greater than zero.")

    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise TypeError(
                f"Record at index {index} must be a dictionary."
            )

    if not records:
        return []

    if not any(column in record for record in records):
        raise ValueError(f"Column '{column}' does not exist.")

    values = []

    for index, record in enumerate(records):
        if column not in record or record[column] is None:
            continue

        value = record[column]

        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(
                f"Non-numeric value found at index {index}."
            )

        try:
            numeric_value = float(value)
        except OverflowError as exc:
            raise ValueError(
                f"Numeric value at index {index} is too large."
            ) from exc

        if not math.isfinite(numeric_value):
            raise ValueError(
                f"Non-finite value found at index {index}."
            )

        values.append((index, numeric_value))

    if len(values) < 4:
        return []

    sorted_values = sorted(value for _, value in values)

    def percentile(data: Sequence[float], percentage: float) -> float:
        position = (len(data) - 1) * percentage
        lower_index = int(position)
        upper_index = lower_index + 1

        if upper_index >= len(data):
            return data[lower_index]

        fraction = position - lower_index

        return (
            data[lower_index]
            + fraction * (data[upper_index] - data[lower_index])
        )

    q1 = percentile(sorted_values, 0.25)
    q3 = percentile(sorted_values, 0.75)

    iqr = q3 - q1

    lower_bound = q1 - multiplier * iqr
    upper_bound = q3 + multiplier * iqr

    outliers = []

    for index, value in values:
        if value < lower_bound or value > upper_bound:
            outliers.append({
                "index": index,
                "value": value,
                "lower_bound": lower_bound,
                "upper_bound": upper_bound,
            })

    return outliers
