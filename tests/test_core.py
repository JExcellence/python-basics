"""Unit tests for core module."""

import pytest

from myproject.core import Calculator, process_data


class TestCalculator:
    """Test cases for Calculator class."""

    def test_calculator_initialization(self) -> None:
        """Test Calculator can be initialized."""
        calc = Calculator(name="TestCalc")
        assert calc.name == "TestCalc"

    def test_add(self) -> None:
        """Test addition operation."""
        calc = Calculator(name="TestCalc")
        assert calc.add(5, 3) == 8
        assert calc.add(-5, 3) == -2
        assert calc.add(0, 0) == 0

    def test_subtract(self) -> None:
        """Test subtraction operation."""
        calc = Calculator(name="TestCalc")
        assert calc.subtract(10, 3) == 7
        assert calc.subtract(3, 10) == -7
        assert calc.subtract(5, 5) == 0

    def test_multiply(self) -> None:
        """Test multiplication operation."""
        calc = Calculator(name="TestCalc")
        assert calc.multiply(4, 3) == 12
        assert calc.multiply(0, 5) == 0
        assert calc.multiply(-2, 3) == -6

    def test_divide(self) -> None:
        """Test division operation."""
        calc = Calculator(name="TestCalc")
        assert calc.divide(10, 2) == 5.0
        assert calc.divide(5, 2) == 2.5
        assert calc.divide(-10, 2) == -5.0

    def test_divide_by_zero(self) -> None:
        """Test division by zero raises ValueError."""
        calc = Calculator(name="TestCalc")
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            calc.divide(10, 0)

    def test_calculator_repr(self) -> None:
        """Test string representation."""
        calc = Calculator(name="TestCalc")
        assert repr(calc) == "Calculator(name='TestCalc')"


class TestProcessData:
    """Test cases for process_data function."""

    def test_square_operation(self) -> None:
        """Test square operation."""
        result = process_data([1, 2, 3, 4], operation="square")
        assert result == [1, 4, 9, 16]

    def test_double_operation(self) -> None:
        """Test double operation."""
        result = process_data([1, 2, 3, 4], operation="double")
        assert result == [2, 4, 6, 8]

    def test_half_operation(self) -> None:
        """Test half operation."""
        result = process_data([2, 4, 6, 8], operation="half")
        assert result == [1.0, 2.0, 3.0, 4.0]

    def test_process_empty_list(self) -> None:
        """Test processing empty list."""
        result = process_data([], operation="square")
        assert result == []

    def test_invalid_operation(self) -> None:
        """Test invalid operation raises ValueError."""
        with pytest.raises(ValueError, match="Unknown operation"):
            process_data([1, 2, 3], operation="invalid")  # type: ignore

    def test_process_with_floats(self) -> None:
        """Test processing with float values."""
        result = process_data([1.5, 2.5, 3.5], operation="square")
        assert result == [2.25, 6.25, 12.25]
