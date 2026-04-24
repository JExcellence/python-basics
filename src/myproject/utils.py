"""Utility functions for MyProject."""

from datetime import datetime


def get_timestamp() -> str:
    """Get current timestamp in ISO format.

    Returns:
        Current timestamp as ISO 8601 string.
    """
    return datetime.now().isoformat()


def validate_positive_number(value: float) -> bool:
    """Check if a number is positive.

    Args:
        value: Number to validate.

    Returns:
        True if value > 0, False otherwise.
    """
    return value > 0


def calculate_average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers.

    Args:
        numbers: List of numbers.

    Returns:
        Average value.

    Raises:
        ValueError: If the list is empty.
    """
    if not numbers:
        raise ValueError("Cannot calculate average of empty list")
    return sum(numbers) / len(numbers)


def batch_items(items: list, batch_size: int) -> list[list]:
    """Split a list into batches of specified size.

    Args:
        items: Items to batch.
        batch_size: Size of each batch.

    Returns:
        List of batches.

    Raises:
        ValueError: If batch_size is less than 1.
    """
    if batch_size < 1:
        raise ValueError("batch_size must be >= 1")

    return [items[i : i + batch_size] for i in range(0, len(items), batch_size)]
