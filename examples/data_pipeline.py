"""Real-world data pipeline example using MyProject components.

This example shows how to build a complete ETL-like pipeline
for processing data in batches.

Run with: python examples/data_pipeline.py
"""

from myproject import process_data
from myproject.utils import batch_items, calculate_average, get_timestamp


class DataPipeline:
    """Simple ETL pipeline for processing data."""

    def __init__(self, batch_size: int = 5) -> None:
        """Initialize the pipeline.

        Args:
            batch_size: Size of batches for processing.
        """
        self.batch_size = batch_size
        self.processed_batches = 0
        self.total_records = 0

    def extract(self, data: list[int | float]) -> list[list]:
        """Extract and batch data.

        Args:
            data: Raw data to batch.

        Returns:
            List of batches.
        """
        self.total_records = len(data)
        return batch_items(data, self.batch_size)

    def transform(self, batch: list[int | float]) -> list[int | float]:
        """Transform a batch of data.

        Args:
            batch: Batch to process.

        Returns:
            Processed batch.
        """
        return process_data(batch, operation="square")

    def load(self, processed_batches: list[list]) -> dict:
        """Load and aggregate results.

        Args:
            processed_batches: Batches of processed data.

        Returns:
            Summary statistics.
        """
        # Flatten all batches
        flattened = [item for batch in processed_batches for item in batch]

        # Calculate statistics
        return {
            "total_records": self.total_records,
            "total_batches": len(processed_batches),
            "processed_records": len(flattened),
            "average": calculate_average(flattened),
            "min": min(flattened),
            "max": max(flattened),
        }

    def run(self, data: list[int | float]) -> dict:
        """Run the complete ETL pipeline.

        Args:
            data: Data to process.

        Returns:
            Processing results.
        """
        print(f"\n[{get_timestamp()}] Starting pipeline...")

        # Extract: batch the data
        batches = self.extract(data)
        print(f"[{get_timestamp()}] Extracted {len(batches)} batches")

        # Transform: process each batch
        processed = []
        for i, batch in enumerate(batches, 1):
            result = self.transform(batch)
            processed.append(result)
            print(f"[{get_timestamp()}] Processed batch {i}/{len(batches)}")

        # Load: aggregate results
        summary = self.load(processed)
        print(f"[{get_timestamp()}] Pipeline complete")

        return summary


def main() -> None:
    """Run the data pipeline example."""
    print("=" * 70)
    print("MyProject - Data Pipeline Example (ETL-like Processing)")
    print("=" * 70)

    # Generate sample data: temperatures for 30 days
    print("\nGenerating sample data: Daily temperatures")
    temperatures = [
        22.5, 23.1, 21.8, 24.2, 22.9, 23.5, 21.2,
        23.8, 24.1, 22.3, 21.9, 23.6, 24.5, 22.1,
        23.2, 21.5, 24.3, 23.9, 22.7, 23.4, 21.1,
        24.0, 23.3, 22.8, 21.7, 24.4, 23.7, 22.4,
        23.0, 21.4,
    ]
    print(f"Total records: {len(temperatures)}")
    print(f"Temperature range: {min(temperatures):.1f}°C - {max(temperatures):.1f}°C")
    print(f"Sample: {temperatures[:5]}...")

    # Create and run pipeline
    print("\n" + "-" * 70)
    print("Running Pipeline (batch size: 5)")
    print("-" * 70)

    pipeline = DataPipeline(batch_size=5)
    results = pipeline.run(temperatures)

    # Display results
    print("\n" + "-" * 70)
    print("Pipeline Results:")
    print("-" * 70)
    for key, value in results.items():
        if isinstance(value, float):
            print(f"{key:.<30} {value:.2f}")
        else:
            print(f"{key:.<30} {value}")

    print("\n" + "=" * 70)
    print("Pipeline example completed successfully!")
    print("=" * 70)


if __name__ == "__main__":
    main()
