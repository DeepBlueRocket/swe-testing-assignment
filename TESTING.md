# Testing Strategy — Quick-Calc

This document describes the testing approach used for the Quick-Calc project and explicitly connects the decisions made to the concepts covered in Lecture 3 of the Advanced Software Engineering course.

---

## 1. Testing Strategy Overview

### What Was Tested

The test suite targets the `Calculator` class in `calculator.py` — the single module that contains all business logic. Specifically, tests cover:

- All four arithmetic operations (`add`, `subtract`, `multiply`, `divide`) via direct method calls and via the unified `calculate()` dispatcher.
- The `clear()` method, verifying it resets both `result` and `current_input` to zero.
- Edge cases: division by zero, negative operands, floating-point operands, very large integers, and unsupported operator strings.
- End-to-end interaction flows: chained operations, clear-after-calculation, and error recovery without corrupting state.

### What Was Not Tested (and Why)

- **The CLI (`main.py`):** The command-line interface reads from `stdin` and prints to `stdout`. Testing it properly requires mocking `input()` or using subprocess-level testing. Since the CLI is a thin wrapper over `Calculator`, and `Calculator` itself is fully tested, the risk of a bug in the CLI going undetected is low. Adding subprocess tests would increase complexity without proportionate value for this project's scope.
- **Performance / load testing:** Quick-Calc performs synchronous, in-memory arithmetic. There are no I/O calls, database queries, or network requests — performance testing is not meaningful here.
- **UI / accessibility:** There is no graphical interface, so no UI-level testing was performed.

---

## 2. Lecture Concepts Applied

### 2.1 The Testing Pyramid

The testing pyramid recommends many fast, isolated unit tests at the base, fewer integration tests in the middle, and even fewer end-to-end tests at the top. This suite reflects that shape:

| Layer | Count | Notes |
|---|---|---|
| Unit tests | 21 | Tests individual methods in isolation |
| Integration tests | 5 | Tests `calculate()` + `clear()` working together |
| End-to-end tests | 0 | CLI not tested (see rationale above) |

The ratio is intentional. Unit tests are cheap to write, run in milliseconds, and give precise failure messages. Integration tests exist to verify that the `calculate()` dispatcher correctly delegates to the right method and that state is managed properly across a sequence of calls. The pyramid's advice to keep the E2E layer thin is respected by keeping the CLI scope minimal.

### 2.2 Black-Box vs White-Box Testing

**Unit tests** in this suite are primarily **white-box**: the test author knows the internal structure of the `Calculator` class — for example, that `calculate()` uses a dictionary dispatch and raises `ValueError` for unsupported operators. Tests like `test_unsupported_operator_raises` and `test_divide_by_zero_raises` were designed specifically because the implementation's internal branches were visible.

**Integration tests** are primarily **black-box**: they interact with the calculator through its public interface (`calculate()` and `clear()`) and assert on observable outputs and state, without caring how the result is computed internally. `test_chained_operations_via_calculate` and `test_clear_after_calculation_resets_display` treat the object as a black box — they send inputs and check outputs.

This mirrors the real-world pattern described in Lecture 3: unit tests benefit from white-box knowledge to ensure branch coverage, while integration tests simulate how a real caller would use the component.

### 2.3 Functional vs Non-Functional Testing

All tests in this suite are **functional** — they verify that the calculator computes correct results and handles invalid inputs according to its specification (e.g., "division by zero raises a `ValueError`").

**Non-functional** qualities — such as performance, memory usage, reliability under concurrent load, or usability — were intentionally not tested. For a simple in-process calculator, these concerns are negligible and testing them would add noise without adding safety. The decision to exclude them is a deliberate scoping choice, not an oversight.

### 2.4 Regression Testing

The test suite doubles as a **regression safety net**. If a future developer modifies the `divide()` method and accidentally removes the zero-check, `test_divide_by_zero_raises` and `test_division_by_zero_in_full_flow` will immediately catch the regression. Similarly, any refactoring of `calculate()`'s dispatch logic is guarded by the full integration test class.

To formalise regression testing as the codebase grows, the recommended practice would be to run `pytest tests/ -v` (or the `unittest` equivalent) as a mandatory step in a CI/CD pipeline (e.g., GitHub Actions) on every push and pull request. This ensures that no merge can break existing behaviour silently.

---

## 3. Test Results Summary

All 26 tests pass. Results were produced by running:

```
python3 -m unittest discover -s tests -v
```

| Test Name | Class | Type | Status |
|---|---|---|---|
| test_add_two_positive_integers | TestAddition | Unit | ✅ PASS |
| test_add_positive_and_negative | TestAddition | Unit | ✅ PASS |
| test_add_two_floats | TestAddition | Unit | ✅ PASS |
| test_add_zero | TestAddition | Unit | ✅ PASS |
| test_subtract_basic | TestSubtraction | Unit | ✅ PASS |
| test_subtract_resulting_in_negative | TestSubtraction | Unit | ✅ PASS |
| test_subtract_same_numbers | TestSubtraction | Unit | ✅ PASS |
| test_multiply_basic | TestMultiplication | Unit | ✅ PASS |
| test_multiply_by_zero | TestMultiplication | Unit | ✅ PASS |
| test_multiply_negative_numbers | TestMultiplication | Unit | ✅ PASS |
| test_multiply_large_numbers | TestMultiplication | Unit | ✅ PASS |
| test_divide_basic | TestDivision | Unit | ✅ PASS |
| test_divide_resulting_in_float | TestDivision | Unit | ✅ PASS |
| test_divide_by_zero_raises | TestDivision | Unit | ✅ PASS |
| test_divide_negative_dividend | TestDivision | Unit | ✅ PASS |
| test_clear_resets_result | TestClear | Unit | ✅ PASS |
| test_clear_resets_current_input | TestClear | Unit | ✅ PASS |
| test_add_very_large_numbers | TestEdgeCases | Unit | ✅ PASS |
| test_divide_decimal_result_precision | TestEdgeCases | Unit | ✅ PASS |
| test_multiply_float_by_float | TestEdgeCases | Unit | ✅ PASS |
| test_unsupported_operator_raises | TestEdgeCases | Unit | ✅ PASS |
| test_full_addition_sequence | TestIntegration | Integration | ✅ PASS |
| test_full_division_sequence | TestIntegration | Integration | ✅ PASS |
| test_clear_after_calculation_resets_display | TestIntegration | Integration | ✅ PASS |
| test_chained_operations_via_calculate | TestIntegration | Integration | ✅ PASS |
| test_division_by_zero_in_full_flow | TestIntegration | Integration | ✅ PASS |

**Total: 26 tests — 26 passed, 0 failed, 0 errors.**
