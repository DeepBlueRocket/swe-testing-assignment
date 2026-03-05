"""
Test suite for Quick-Calc.

Run with pytest (recommended):
    pytest tests/ -v

Or with the built-in runner (no install needed):
    python -m unittest discover -s tests -v
"""

import sys
import os
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from calculator import Calculator


# ---------------------------------------------------------------------------
# Unit Tests — Addition
# ---------------------------------------------------------------------------

class TestAddition(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add_two_positive_integers(self):
        """Basic addition: 5 + 3 = 8"""
        self.assertEqual(self.calc.add(5, 3), 8)

    def test_add_positive_and_negative(self):
        """Adding a negative number: 10 + (-4) = 6"""
        self.assertEqual(self.calc.add(10, -4), 6)

    def test_add_two_floats(self):
        """Decimal addition: 1.5 + 2.5 = 4.0"""
        self.assertAlmostEqual(self.calc.add(1.5, 2.5), 4.0)

    def test_add_zero(self):
        """Adding zero returns the same number."""
        self.assertEqual(self.calc.add(7, 0), 7)


# ---------------------------------------------------------------------------
# Unit Tests — Subtraction
# ---------------------------------------------------------------------------

class TestSubtraction(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_subtract_basic(self):
        """Basic subtraction: 10 - 4 = 6"""
        self.assertEqual(self.calc.subtract(10, 4), 6)

    def test_subtract_resulting_in_negative(self):
        """Subtraction resulting in a negative: 3 - 10 = -7"""
        self.assertEqual(self.calc.subtract(3, 10), -7)

    def test_subtract_same_numbers(self):
        """Subtracting equal numbers yields zero."""
        self.assertEqual(self.calc.subtract(5, 5), 0)


# ---------------------------------------------------------------------------
# Unit Tests — Multiplication
# ---------------------------------------------------------------------------

class TestMultiplication(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_multiply_basic(self):
        """Basic multiplication: 6 × 7 = 42"""
        self.assertEqual(self.calc.multiply(6, 7), 42)

    def test_multiply_by_zero(self):
        """Multiplying by zero yields zero."""
        self.assertEqual(self.calc.multiply(99, 0), 0)

    def test_multiply_negative_numbers(self):
        """Product of two negatives is positive: (-3) × (-4) = 12"""
        self.assertEqual(self.calc.multiply(-3, -4), 12)

    def test_multiply_large_numbers(self):
        """Large number multiplication: 1_000_000 × 1_000_000 = 1e12"""
        self.assertEqual(self.calc.multiply(1_000_000, 1_000_000), 1_000_000_000_000)


# ---------------------------------------------------------------------------
# Unit Tests — Division
# ---------------------------------------------------------------------------

class TestDivision(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_divide_basic(self):
        """Basic division: 10 / 2 = 5"""
        self.assertEqual(self.calc.divide(10, 2), 5.0)

    def test_divide_resulting_in_float(self):
        """Division producing a decimal: 7 / 2 = 3.5"""
        self.assertAlmostEqual(self.calc.divide(7, 2), 3.5)

    def test_divide_by_zero_raises(self):
        """Dividing by zero must raise a ValueError."""
        with self.assertRaises(ValueError) as ctx:
            self.calc.divide(5, 0)
        self.assertIn("Division by zero", str(ctx.exception))

    def test_divide_negative_dividend(self):
        """Negative dividend: -9 / 3 = -3"""
        self.assertAlmostEqual(self.calc.divide(-9, 3), -3.0)


# ---------------------------------------------------------------------------
# Unit Tests — Clear
# ---------------------------------------------------------------------------

class TestClear(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_clear_resets_result(self):
        """After a calculation, clear() resets result to 0."""
        self.calc.calculate(5, "+", 3)
        self.calc.clear()
        self.assertEqual(self.calc.result, 0)

    def test_clear_resets_current_input(self):
        """clear() resets current_input to 0."""
        self.calc.current_input = 42
        self.calc.clear()
        self.assertEqual(self.calc.current_input, 0)


# ---------------------------------------------------------------------------
# Unit Tests — Edge Cases
# ---------------------------------------------------------------------------

class TestEdgeCases(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_add_very_large_numbers(self):
        """Addition of very large numbers."""
        self.assertEqual(self.calc.add(10**15, 10**15), 2 * 10**15)

    def test_divide_decimal_result_precision(self):
        """Floating-point result stays within acceptable tolerance."""
        self.assertAlmostEqual(self.calc.divide(1, 3), 0.3333333, places=5)

    def test_multiply_float_by_float(self):
        """Float × float: 0.1 × 0.2 ≈ 0.02"""
        self.assertAlmostEqual(self.calc.multiply(0.1, 0.2), 0.02, places=10)

    def test_unsupported_operator_raises(self):
        """calculate() raises ValueError for unknown operators."""
        with self.assertRaises(ValueError) as ctx:
            self.calc.calculate(5, "%", 2)
        self.assertIn("Unsupported operator", str(ctx.exception))


# ---------------------------------------------------------------------------
# Integration Tests
# ---------------------------------------------------------------------------

class TestIntegration(unittest.TestCase):
    def setUp(self):
        self.calc = Calculator()

    def test_full_addition_sequence(self):
        """
        Simulate a full user interaction via calculate():
        Enter 5, press '+', enter 3, press '=' → result should be 8.
        """
        result = self.calc.calculate(5, "+", 3)
        self.assertEqual(result, 8)
        self.assertEqual(self.calc.result, 8)

    def test_full_division_sequence(self):
        """
        Simulate dividing 20 by 4 using calculate():
        Result should be 5.0 and stored on the instance.
        """
        result = self.calc.calculate(20, "/", 4)
        self.assertEqual(result, 5.0)
        self.assertEqual(self.calc.result, 5.0)

    def test_clear_after_calculation_resets_display(self):
        """
        After a calculation, pressing Clear resets the display to 0.
        Simulates: calculate → clear → verify zero state.
        """
        self.calc.calculate(9, "*", 9)
        self.assertEqual(self.calc.result, 81)
        self.calc.clear()
        self.assertEqual(self.calc.result, 0)
        self.assertEqual(self.calc.current_input, 0)

    def test_chained_operations_via_calculate(self):
        """
        Chain two operations: (3 + 7) then (* 2).
        Each call to calculate() updates the stored result.
        """
        first = self.calc.calculate(3, "+", 7)
        self.assertEqual(first, 10)
        second = self.calc.calculate(first, "*", 2)
        self.assertEqual(second, 20)
        self.assertEqual(self.calc.result, 20)

    def test_division_by_zero_in_full_flow(self):
        """
        Full flow: perform valid calculation, then attempt divide-by-zero.
        The error must be raised and the previous result must remain unchanged.
        """
        self.calc.calculate(8, "-", 3)
        self.assertEqual(self.calc.result, 5)
        with self.assertRaises(ValueError):
            self.calc.calculate(5, "/", 0)
        self.assertEqual(self.calc.result, 5)


if __name__ == "__main__":
    unittest.main()
