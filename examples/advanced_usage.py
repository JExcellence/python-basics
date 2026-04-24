"""Advanced usage example with error handling and configuration.

Run with: python examples/advanced_usage.py
"""

from myproject import Calculator, Settings, process_data
from myproject.utils import calculate_average, validate_positive_number


def main() -> None:
    """Run advanced usage examples."""
    print("=" * 60)
    print("MyProject - Advanced Usage with Error Handling")
    print("=" * 60)

    # Example 1: Using Settings with Pydantic validation
    print("\n1. Configuration Management:")
    print("-" * 40)
    settings = Settings(app_name="AdvancedApp", debug=True, batch_size=50)
    print(f"Settings: {settings.get_summary()}")
    print(f"Full config: {settings}")

    # Example 2: Error handling with calculator
    print("\n2. Error Handling - Division by Zero:")
    print("-" * 40)
    calc = Calculator(name="SafeCalc")

    try:
        result = calc.divide(10, 0)
    except ValueError as e:
        print(f"✓ Caught error: {e}")

    # Example 3: Data validation
    print("\n3. Data Validation:")
    print("-" * 40)
    test_values = [5, -3, 10, 0, 2.5]
    for val in test_values:
        is_positive = validate_positive_number(val)
        status = "✓ positive" if is_positive else "✗ not positive"
        print(f"{val:6.1f} → {status}")

    # Example 4: Statistical operations
    print("\n4. Statistical Operations:")
    print("-" * 40)
    data = [10, 20, 30, 40, 50]
    avg = calculate_average(data)
    print(f"Data: {data}")
    print(f"Average: {avg}")

    # Calculate average of squared values
    squared_data = process_data(data, operation="square")
    squared_avg = calculate_average(squared_data)
    print(f"Squared data: {squared_data}")
    print(f"Average of squared: {squared_avg}")

    # Example 5: Error handling in utilities
    print("\n5. Error Handling - Empty List:")
    print("-" * 40)
    try:
        avg_empty = calculate_average([])
    except ValueError as e:
        print(f"✓ Caught error: {e}")

    # Example 6: Data processing with validation
    print("\n6. Data Processing Pipeline:")
    print("-" * 40)
    raw_data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"Raw data: {raw_data}")

    # Process each number
    results = []
    for num in raw_data:
        if validate_positive_number(num):
            squared = process_data([num], operation="square")[0]
            results.append(squared)

    print(f"Squared positive numbers: {results}")
    pipeline_avg = calculate_average(results)
    print(f"Average of results: {pipeline_avg}")

    print("\n" + "=" * 60)
    print("Advanced examples completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
