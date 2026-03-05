# Quick-Calc 🧮

A clean, testable command-line calculator built in Python as part of the Advanced Software Engineering course assignment on software testing and version control.

Quick-Calc supports addition, subtraction, multiplication, and division of any two numbers, handles edge cases like division by zero gracefully, and provides a clear/reset function. The focus of the project is not the UI but the quality, structure, and coverage of the underlying code and its test suite.

---

## Features

- Addition, subtraction, multiplication, division
- Division-by-zero error handling (raises a descriptive `ValueError`)
- Clear/reset functionality
- Interactive CLI mode
- Fully tested with 26 unit and integration tests

---

## Setup Instructions

**Requirements:** Python 3.8 or newer. No third-party packages are required to run the application.

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/swe-testing-assignment.git
cd swe-testing-assignment

# 2. (Optional) Create a virtual environment
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Run the application
python3 main.py
```

### CLI Usage

```
Enter expression (e.g. 5 + 3) or command: 10 / 4
Result: 2.5

Enter expression (e.g. 5 + 3) or command: C
Cleared. Result reset to 0.

Enter expression (e.g. 5 + 3) or command: q
Goodbye!
```

---

## How to Run Tests

### Option A — pytest (recommended)

```bash
pip install pytest
pytest tests/ -v
```

### Option B — built-in `unittest` (no install required)

```bash
python3 -m unittest discover -s tests -v
```

Both commands discover and run all 26 tests in `tests/test_calculator.py`.

---

## Testing Framework Research

### Pytest vs Unittest

Python ships with `unittest` in its standard library, while `pytest` is a widely adopted third-party framework. Both can test the same code, but they differ significantly in ergonomics and power.

**unittest** follows the xUnit pattern (inherited from JUnit). Tests must live in classes that subclass `unittest.TestCase`, and assertions use verbose methods like `self.assertEqual`, `self.assertRaises`, and `self.assertAlmostEqual`. The verbosity is predictable and requires no additional installation, making it a safe, dependency-free baseline — especially in locked-down CI environments or course submissions where internet access may be restricted.

**pytest** takes a convention-over-configuration approach. Tests can be plain functions or classes, assertions are written as simple Python `assert` statements, and when a test fails, pytest introspects the expression to print a detailed diff. Additional features like fixtures (`@pytest.fixture`), parametrisation (`@pytest.mark.parametrize`), and a rich plugin ecosystem (coverage, mocking, HTML reports) make pytest the de facto standard in professional Python projects. Its conciseness reduces boilerplate considerably: a three-line pytest test often replaces a seven-line unittest equivalent.

**Choice for this project:** The test file is written to be compatible with both runners. The test classes subclass `unittest.TestCase` so they work with `python -m unittest` out of the box (no install required for the marker), while pytest can still discover and run them because it supports `unittest.TestCase` subclasses natively. In a production codebase I would lean fully into pytest's fixture system and parametrisation, but the dual-compatible approach was chosen here to ensure the submission can always be verified even without internet access.
