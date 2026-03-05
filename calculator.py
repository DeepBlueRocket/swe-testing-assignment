"""
Quick-Calc: A simple calculator application.
Supports addition, subtraction, multiplication, division, and clear.
"""


class Calculator:
    """Core calculator logic for Quick-Calc."""

    def __init__(self):
        self.result = 0
        self.current_input = 0

    def add(self, a: float, b: float) -> float:
        """Add two numbers and return the result."""
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers and return the result."""
        return a * b

    def divide(self, a: float, b: float) -> float:
        """
        Divide a by b and return the result.
        Raises ValueError if b is zero.
        """
        if b == 0:
            raise ValueError("Division by zero is not allowed.")
        return a / b

    def clear(self) -> None:
        """Reset current input and result to zero."""
        self.result = 0
        self.current_input = 0

    def calculate(self, a: float, operator: str, b: float) -> float:
        """
        Perform a calculation given two operands and an operator string.
        Supported operators: '+', '-', '*', '/'
        """
        operations = {
            "+": self.add,
            "-": self.subtract,
            "*": self.multiply,
            "/": self.divide,
        }
        if operator not in operations:
            raise ValueError(f"Unsupported operator: '{operator}'")
        self.result = operations[operator](a, b)
        return self.result
