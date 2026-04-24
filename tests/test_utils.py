"""Unit tests for utils module."""

import pytest

from myproject.utils import (
    batch_items,
    calculate_average,
    get_timestamp,
    validate_positive_number,
)


class TestUtilities:
    """Test cases for utility functions."""

    def test_get_timestamp(self) -> None:
        """Test timestamp generation."""
        timestamp = get_timestamp()
        assert isinstance(timestamp, str)
        assert "T" in timestamp  # ISO format includes T
        assert len(timestamp) > 10  # Reasonable length

    def test_validate_positive_number_true(self) -> None:
        """Test validation of positive numbers."""
        assert validate_positive_number(1) is True
        assert validate_positive_number(0.001) is True
        assert validate_positive_number(1000) is True

    def test_validate_positive_number_false(self) -> None:
        """Test validation of non-positive numbers."""
        assert validate_positive_number(0) is False
        assert validate_positive_number(-1) is False
        assert validate_positive_number(-0.001) is False

    def test_calculate_average(self) -> None:
        """Test average calculation."""
        assert calculate_average([1, 2, 3, 4, 5]) == 3.0
        assert calculate_average([10]) == 10.0
        assert calculate_average([1.5, 2.5]) == 2.0

    def test_calculate_average_empty_list(self) -> None:
        """Test average calculation with empty list."""
        with pytest.raises(ValueError, match="Cannot calculate average"):
            calculate_average([])

    def test_calculate_average_negative(self) -> None:
        """Test average calculation with negative numbers."""
        result = calculate_average([-5, -3, -1])
        assert result == -3.0

    def test_batch_items(self) -> None:
        """Test batching of items."""
        items = list(range(10))
        result = batch_items(items, 3)
        assert len(result) == 4
        assert result[0] == [0, 1, 2]
        assert result[1] == [3, 4, 5]
        assert result[2] == [6, 7, 8]
        assert result[3] == [9]

    def test_batch_items_exact_division(self) -> None:
        """Test batching when items divide evenly."""
        items = list(range(6))
        result = batch_items(items, 2)
        assert len(result) == 3
        assert result == [[0, 1], [2, 3], [4, 5]]

    def test_batch_items_batch_size_one(self) -> None:
        """Test batching with batch size of 1."""
        items = [1, 2, 3]
        result = batch_items(items, 1)
        assert result == [[1], [2], [3]]

    def test_batch_items_empty_list(self) -> None:
        """Test batching of empty list."""
        result = batch_items([], 5)
        assert result == []

    def test_batch_items_invalid_batch_size(self) -> None:
        """Test batching with invalid batch size."""
        with pytest.raises(ValueError, match="batch_size must be >= 1"):
            batch_items([1, 2, 3], 0)

        with pytest.raises(ValueError, match="batch_size must be >= 1"):
            batch_items([1, 2, 3], -1)
