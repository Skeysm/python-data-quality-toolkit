import pytest

from data_quality.outliers import detect_outliers


def test_detect_outlier():
    records = [
        {"age": 20},
        {"age": 21},
        {"age": 22},
        {"age": 23},
        {"age": 24},
        {"age": 25},
        {"age": 26},
        {"age": 100},
    ]

    result = detect_outliers(records, "age")

    assert len(result) == 1
    assert result[0]["index"] == 7
    assert result[0]["value"] == 100.0


def test_no_outliers():
    records = [{"age": value} for value in range(20, 28)]

    assert detect_outliers(records, "age") == []


def test_missing_values_are_ignored():
    records = [
        {"age": 20},
        {"age": 21},
        {"age": 22},
        {"age": None},
        {"age": 23},
        {"age": 24},
        {"age": 25},
        {"age": 26},
        {"age": 100},
    ]

    result = detect_outliers(records, "age")

    assert result[0]["value"] == 100.0


def test_missing_column_returns_empty_list():
    assert detect_outliers([], "age") == []


def test_non_numeric_value_raises_error():
    records = [{"age": 20}, {"age": "unknown"}]

    with pytest.raises(TypeError, match="Non-numeric"):
        detect_outliers(records, "age")


def test_boolean_is_rejected():
    records = [{"age": True}]

    with pytest.raises(TypeError):
        detect_outliers(records, "age")


def test_invalid_multiplier():
    records = [{"age": 20}]

    with pytest.raises(ValueError):
        detect_outliers(records, "age", multiplier=0)


def test_too_few_values():
    records = [{"age": 20}, {"age": 100}, {"age": 30}]

    assert detect_outliers(records, "age") == []


def test_rejects_invalid_records():
    with pytest.raises(TypeError, match="records must be a list"):
        detect_outliers("invalid", "age")


def test_rejects_invalid_record():
    with pytest.raises(TypeError, match="index 1"):
        detect_outliers(
            [{"age": 20}, "invalid"],
            "age",
        )


def test_rejects_missing_column():
    with pytest.raises(ValueError, match="does not exist"):
        detect_outliers(
            [{"name": "Alice"}, {"name": "Bob"}],
            "age",
        )


def test_rejects_nan_values():
    with pytest.raises(ValueError, match="Non-finite"):
        detect_outliers(
            [{"age": 20}, {"age": float("nan")}],
            "age",
        )


def test_rejects_infinite_values():
    with pytest.raises(ValueError, match="Non-finite"):
        detect_outliers(
            [{"age": 20}, {"age": float("inf")}],
            "age",
        )


def test_rejects_non_finite_multiplier():
    with pytest.raises(ValueError, match="finite"):
        detect_outliers(
            [{"age": 20}],
            "age",
            multiplier=float("nan"),
        )
