"""
A simple calculator module with basic arithmetic operations.
"""


class InvalidInputException(Exception):
    """Exception raised when input values are outside the valid range."""
    pass


class Calculator:
    """Calculator class providing basic arithmetic operations."""

    MIN_VALUE = -1000000
    MAX_VALUE = 1000000

    def _validate(self, *values):
        """Raise InvalidInputException if any value is outside the valid range."""
        for value in values:
            if value < self.MIN_VALUE or value > self.MAX_VALUE:
                raise InvalidInputException("Input out of range")

    def add(self, a, b):
        """Add two numbers.

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self._validate(a, b)
        return a + b

    def subtract(self, a, b):
        """Subtract b from a.

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self._validate(a, b)
        return a - b

    def multiply(self, a, b):
        """Multiply two numbers.

        Raises:
            InvalidInputException: If any input is outside valid range
        """
        self._validate(a, b)
        return a * b

    def divide(self, a, b):
        """Divide a by b.

        Raises:
            InvalidInputException: If any input is outside valid range
            ValueError: If b is zero
        """
        self._validate(a, b)
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b