import pytest

from data_quality.duplicates import detect_duplicates


def test_detect_identical_records():
    records = [
        {"name": "Alice", "age": 28},
        {"name": "Bob", "age": 32},
        {"name": "Alice", "age": 28},
    ]

    assert detect_duplicates(records) == [
        {"index": 2, "duplicate_of": 0}
    ]


def test_no_duplicates():
    records = [
        {"name": "Alice"},
        {"name": "Bob"},
    ]

    assert detect_duplicates(records) == []


def test_empty_dataset():
    assert detect_duplicates([]) == []


def test_duplicates_using_subset():
    records = [
        {"name": "Alice", "email": "alice@example.com"},
        {"name": "Alice Smith", "email": "alice@example.com"},
    ]

    assert detect_duplicates(records, subset=["email"]) == [
        {"index": 1, "duplicate_of": 0}
    ]


def test_multiple_duplicates():
    records = [
        {"id": 1},
        {"id": 2},
        {"id": 1},
        {"id": 1},
    ]

    assert detect_duplicates(records) == [
        {"index": 2, "duplicate_of": 0},
        {"index": 3, "duplicate_of": 0},
    ]


def test_missing_keys_are_handled():
    records = [
        {"name": "Alice"},
        {"name": "Bob"},
        {"name": "Alice"},
        {"age": 30},
    ]

    assert detect_duplicates(records, subset=["name"]) == [
        {"index": 2, "duplicate_of": 0}
    ]


def test_unhashable_values_raise_clear_error():
    records = [
        {"name": "Alice", "tags": ["python"]},
    ]

    with pytest.raises(TypeError, match="unhashable values"):
        detect_duplicates(records)


def test_rejects_invalid_records():
    with pytest.raises(TypeError, match="index 1"):
        detect_duplicates([
            {"name": "Alice"},
            "invalid",
        ])


def test_rejects_invalid_subset():
    with pytest.raises(ValueError, match="non-empty strings"):
        detect_duplicates(
            [{"name": "Alice"}],
            subset=[""],
        )


def test_rejects_empty_subset():
    with pytest.raises(ValueError, match="cannot be empty"):
        detect_duplicates(
            [{"name": "Alice"}],
            subset=[],
        )


def test_ignore_missing_values():
    records = [
        {"email": None},
        {"email": None},
        {"email": "alice@example.com"},
        {"email": "alice@example.com"},
    ]

    result = detect_duplicates(
        records,
        subset=["email"],
        ignore_missing=True,
    )

    assert result == [
        {"index": 3, "duplicate_of": 2}
    ]
