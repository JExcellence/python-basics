"""Core functionality for MyProject."""

from typing import Literal


class Calculator:
    """A simple calculator for basic arithmetic operations.

    Attributes:
        name: Name identifier for this calculator instance.
    """

    def __init__(self, name: str) -> None:
        """Initialize the Calculator.

        Args:
            name: Human-readable name for this calculator.
        """
        self.name = name

    def add(self, a: float, b: float) -> float:
        """Add two numbers.

        Args:
            a: First number.
            b: Second number.

        Returns:
            Sum of a and b.
        """
        return a + b

    def subtract(self, a: float, b: float) -> float:
        """Subtract b from a.

        Args:
            a: First number.
            b: Second number.

        Returns:
            Difference of a and b.
        """
        return a - b

    def multiply(self, a: float, b: float) -> float:
        """Multiply two numbers.

        Args:
            a: First number.
            b: Second number.

        Returns:
            Product of a and b.
        """
        return a * b

    def divide(self, a: float, b: float) -> float:
        """Divide a by b.

        Args:
            a: Dividend.
            b: Divisor (must not be zero).

        Returns:
            Quotient of a divided by b.

        Raises:
            ValueError: If b is zero.
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b

    def __repr__(self) -> str:
        """Return string representation."""
        return f"Calculator(name='{self.name}')"


def process_data(
    data: list[int | float],
    operation: Literal["square", "double", "half"] = "square",
) -> list[int | float]:
    """Process a list of numbers with a specified operation.

    Args:
        data: List of numbers to process.
        operation: Operation to apply. One of: "square", "double", "half".

    Returns:
        List of processed numbers.

    Raises:
        ValueError: If operation is not one of the supported operations.
    """
    if operation == "square":
        return [x**2 for x in data]
    elif operation == "double":
        return [x * 2 for x in data]
    elif operation == "half":
        return [x / 2 for x in data]
    else:
        msg = f"Unknown operation: {operation}"
        raise ValueError(msg)
