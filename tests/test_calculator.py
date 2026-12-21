"""
Test suite for the Calculator class.
"""

import pytest

from calculator.calculator import Calculator, InvalidInputException


class TestAddition:
    """Tests for the add method."""

    def test_add_positive_numbers(self):
        """Test adding two positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_numbers(self):
        """Test adding two negative numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = -3
        expected = -8

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_and_negative(self):
        """Test adding positive and negative numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = -3
        expected = 2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_negative_and_positive(self):
        """Test adding negative and positive numbers."""
        # Arrange
        calc = Calculator()
        a = -5
        b = 3
        expected = -2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_positive_with_zero(self):
        """Test adding positive number with zero."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 0
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_zero_with_positive(self):
        """Test adding zero with positive number."""
        # Arrange
        calc = Calculator()
        a = 0
        b = 5
        expected = 5

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == expected

    def test_add_floats(self):
        """Test adding floating point numbers."""
        # Arrange
        calc = Calculator()
        a = 2.5
        b = 3.7
        expected = 6.2

        # Act
        result = calc.add(a, b)

        # Assert
        assert result == pytest.approx(expected)


class TestSubtraction:
    """Tests for the subtract method."""

    def test_subtract_positive_numbers(self):
        """Test subtracting positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 2

        # Act
        result = calc.subtract(a, b)

        # Assert
        assert result == expected


class TestMultiplication:
    """Tests for the multiply method."""

    def test_multiply_positive_numbers(self):
        """Test multiplying positive numbers."""
        # Arrange
        calc = Calculator()
        a = 5
        b = 3
        expected = 15

        # Act
        result = calc.multiply(a, b)

        # Assert
        assert result == expected


class TestDivision:
    """Tests for the divide method."""

    def test_divide_positive_numbers(self):
        """Test dividing positive numbers."""
        # Arrange
        calc = Calculator()
        a = 6
        b = 3
        expected = 2

        # Act
        result = calc.divide(a, b)

        # Assert
        assert result == expected


class TestDivisionByZero:
    """Tests for dividing by zero."""

    def test_divide_by_zero_raises_value_error(self):
        """Dividing by zero must raise ValueError."""
        # Arrange
        calc = Calculator()

        # Act & Assert
        with pytest.raises(ValueError, match=r"^Cannot divide by zero$"):
            calc.divide(5, 0)


OPERATIONS = ["add", "subtract", "multiply", "divide"]


class TestInputRange:
    """Inputs outside [-1,000,000, 1,000,000] must raise InvalidInputException."""

    @pytest.mark.parametrize("operation", OPERATIONS)
    def test_first_input_too_large(self, operation):
        """First input 1,000,001 is out of range."""
        calc = Calculator()
        with pytest.raises(InvalidInputException, match=r"^Input out of range$"):
            getattr(calc, operation)(1000001, 1)

    @pytest.mark.parametrize("operation", OPERATIONS)
    def test_first_input_too_small(self, operation):
        """First input -1,000,001 is out of range."""
        calc = Calculator()
        with pytest.raises(InvalidInputException, match=r"^Input out of range$"):
            getattr(calc, operation)(-1000001, 1)

    @pytest.mark.parametrize("operation", OPERATIONS)
    def test_second_input_too_large(self, operation):
        """Second input 1,000,001 is out of range."""
        calc = Calculator()
        with pytest.raises(InvalidInputException, match=r"^Input out of range$"):
            getattr(calc, operation)(1, 1000001)

    @pytest.mark.parametrize("operation", OPERATIONS)
    def test_second_input_too_small(self, operation):
        """Second input -1,000,001 is out of range."""
        calc = Calculator()
        with pytest.raises(InvalidInputException, match=r"^Input out of range$"):
            getattr(calc, operation)(1, -1000001)

    @pytest.mark.parametrize(
        "operation, expected",
        [
            ("add", 2000000),
            ("subtract", 0),
            ("multiply", 1000000000000),
            ("divide", 1),
        ],
    )
    def test_upper_boundary_is_valid(self, operation, expected):
        """1,000,000 is still inside the valid range."""
        calc = Calculator()
        result = getattr(calc, operation)(1000000, 1000000)
        assert result == expected

    @pytest.mark.parametrize(
        "operation, expected",
        [
            ("add", -2000000),
            ("subtract", 0),
            ("multiply", 1000000000000),
            ("divide", 1),
        ],
    )
    def test_lower_boundary_is_valid(self, operation, expected):
        """-1,000,000 is still inside the valid range."""
        calc = Calculator()
        result = getattr(calc, operation)(-1000000, -1000000)
        assert result == expected
