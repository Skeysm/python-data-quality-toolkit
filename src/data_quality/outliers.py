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
        A list of dictionaries containing the index,
        value, lower bound and upper bound of each outlier.

    Raises:
        ValueError: If the column is invalid or multiplier is invalid.
        TypeError: If a non-numeric value is encountered.
    """

    if not isinstance(column, str) or not column:
        raise ValueError("Column must be a non-empty string.")

    if (
        isinstance(multiplier, bool)
        or not isinstance(multiplier, Real)
    ):
        raise TypeError("Multiplier must be a real number.")

    if multiplier <= 0:
        raise ValueError("Multiplier must be greater than zero.")

    values = []

    for index, record in enumerate(records):
        if column not in record or record[column] is None:
            continue

        value = record[column]

        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(
                f"Non-numeric value found at index {index}."
            )

        values.append((index, float(value)))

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