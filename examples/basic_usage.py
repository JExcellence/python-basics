"""Basic usage example for MyProject.

This example demonstrates simple usage of the core functionality.
Run with: python examples/basic_usage.py
"""

from myproject import Calculator, process_data


def main() -> None:
    """Run basic usage examples."""
    print("=" * 60)
    print("MyProject - Basic Usage Examples")
    print("=" * 60)

    # Example 1: Using the Calculator
    print("\n1. Calculator Example:")
    print("-" * 40)
    calc = Calculator(name="BasicCalc")
    print(f"Created: {calc}")

    result_add = calc.add(10, 5)
    print(f"10 + 5 = {result_add}")

    result_multiply = calc.multiply(4, 3)
    print(f"4 × 3 = {result_multiply}")

    result_divide = calc.divide(20, 4)
    print(f"20 ÷ 4 = {result_divide}")

    # Example 2: Processing data
    print("\n2. Data Processing Example:")
    print("-" * 40)
    numbers = [1, 2, 3, 4, 5]
    print(f"Original data: {numbers}")

    squared = process_data(numbers, operation="square")
    print(f"Squared: {squared}")

    doubled = process_data(numbers, operation="double")
    print(f"Doubled: {doubled}")

    halved = process_data(numbers, operation="half")
    print(f"Halved: {halved}")

    print("\n" + "=" * 60)
    print("Examples completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
