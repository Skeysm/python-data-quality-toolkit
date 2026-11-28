# Python Data Quality Toolkit

A modular Python toolkit for analyzing, validating, and reporting the quality of structured datasets.

## Overview

Python Data Quality Toolkit is an open-source Python project designed to help identify data quality issues in structured datasets.

It provides tools to analyze missing values, validate records, detect duplicates, identify numerical outliers, and generate data quality reports.

The toolkit is designed with modularity, input validation, clear error handling, and automated testing in mind.

## Features

### Data Analysis
- Missing value detection
- Column-level statistics
- Present and missing value counts
- Missing value rate calculation
- Unique value counting
- Support for heterogeneous dictionaries

### Data Validation
- Required field validation
- Email format validation
- Numeric range validation
- Configurable validation rules
- Record-level and dataset-level validation
- Validation error reporting

### Data Quality Detection
- Duplicate record detection
- Duplicate detection based on selected columns
- Option to ignore records with missing values
- Numerical outlier detection using the Interquartile Range (IQR) method

### Data Import
- CSV file loading
- UTF-8 and UTF-8 BOM support
- Header validation
- Duplicate and empty column name detection
- Inconsistent row length detection
- Malformed CSV detection

### Reporting
- Total, valid, and invalid record counts
- Total validation issue count
- Validity rate calculation
- Errors grouped by field
- Detailed validation results

## Technologies

- Python 3.10+
- pytest
- pytest-cov
- Ruff
- setuptools
- Git and GitHub

## Project Structure

```text
python-data-quality-toolkit/
├── src/
│   └── data_quality/
│       ├── __init__.py
│       ├── analyzer.py
│       ├── data_io.py
│       ├── duplicates.py
│       ├── engine.py
│       ├── outliers.py
│       ├── report.py
│       └── validation.py
├── tests/
│   ├── test_analyzer.py
│   ├── test_data_io.py
│   ├── test_duplicates.py
│   ├── test_engine.py
│   ├── test_outliers.py
│   ├── test_report.py
│   └── test_validation.py
├── examples/
│   └── sample_customers.csv
├── pyproject.toml
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Skeysm/python-data-quality-toolkit.git
cd python-data-quality-toolkit
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the package and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

## Usage

### 1. Analyze a dataset

```python
from data_quality import analyze_columns

records = [
    {"name": "Alice", "age": 28},
    {"name": "Bob", "age": None},
    {"name": "Charlie"},
]

results = analyze_columns(records)

print(results)
```

The analyzer provides column-level statistics, including the number of present and missing values, missing value rates, and unique values.

### 2. Load a CSV file

```python
from data_quality import load_csv

records = load_csv("examples/sample_customers.csv")

print(records)
```

The CSV loader returns a list of dictionaries and checks the file structure before loading its contents.

### 3. Detect duplicate records

```python
from data_quality import detect_duplicates

records = [
    {"name": "Alice", "email": "alice@example.com"},
    {"name": "Bob", "email": "bob@example.com"},
    {"name": "Alice", "email": "alice@example.com"},
]

duplicates = detect_duplicates(records)

print(duplicates)
```

Duplicate detection can also be restricted to selected columns.

### 4. Detect numerical outliers

```python
from data_quality import detect_outliers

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

outliers = detect_outliers(records, "age")

print(outliers)
```

Outliers are identified using the Interquartile Range (IQR) method.

## Testing

The project includes an automated test suite covering the main modules and their edge cases.

Run the tests:

```bash
python -m pytest
```

Run the tests with coverage:

```bash
python -m pytest --cov=data_quality --cov-report=term-missing
```

Run code quality checks:

```bash
ruff check .
```

**Current test status: 94 tests passing.**

## Design Principles

The project follows several development principles:

- Modular architecture
- Explicit input validation
- Consistent error handling
- Clear separation of responsibilities
- Reusable functions
- Automated testing
- Compatibility with Python 3.10+

## Project Status

The core toolkit is implemented and tested.

Future improvements may include:

- JSON report export
- Additional validation rules
- Performance benchmarking
- Support for additional data formats

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.