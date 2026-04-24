# MyProject

A modern Python project template demonstrating best practices for 2026.

## Features

- ✅ Type hints throughout the codebase
- ✅ Comprehensive documentation
- ✅ Unit tests with pytest
- ✅ Modern `pyproject.toml` packaging (PEP 621)
- ✅ Example scripts for common use cases
- ✅ Proper error handling and validation with Pydantic
- ✅ Development guide included

## Requirements

- Python 3.12+

## Installation

### From source (development mode)

```bash
# Clone the repository
git clone https://github.com/yourusername/myproject.git
cd myproject

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode with dev dependencies
pip install -e ".[dev]"
```

### Regular installation

```bash
pip install myproject
```

## Quick Start

### Basic Usage

```python
from myproject import Calculator, process_data

# Simple calculation
calc = Calculator(name="My Calculator")
result = calc.add(5, 3)
print(f"5 + 3 = {result}")  # Output: 5 + 3 = 8

# Process data
data = [1, 2, 3, 4, 5]
squared = process_data(data, operation="square")
print(f"Squared: {squared}")  # Output: Squared: [1, 4, 9, 16, 25]
```

### Run Examples

```bash
# Basic example
python examples/basic_usage.py

# Advanced example with error handling
python examples/advanced_usage.py

# Data pipeline example
python examples/data_pipeline.py
```

## Development

### Running Tests

```bash
pytest
pytest --cov=src  # With coverage
```

### Code Linting and Formatting

```bash
# Format code
black src tests

# Lint with ruff
ruff check src tests

# Type checking
mypy src
```

### Project Structure

```
.
├── src/myproject/          # Main package source code
│   ├── core.py             # Core functionality
│   ├── utils.py            # Utility functions
│   ├── config.py           # Configuration management
│   └── __init__.py         # Package initialization
├── examples/               # Example scripts
│   ├── basic_usage.py
│   ├── advanced_usage.py
│   └── data_pipeline.py
├── tests/                  # Unit tests
│   ├── test_core.py
│   └── test_utils.py
├── docs/                   # Documentation
│   └── DEVELOPMENT.md
├── pyproject.toml          # Project metadata and dependencies
└── README.md               # This file
```

## API Overview

### Calculator

Simple calculator class for basic operations:

```python
from myproject import Calculator

calc = Calculator(name="My Calc")
calc.add(10, 5)        # Returns 15
calc.subtract(10, 5)   # Returns 5
calc.multiply(4, 3)    # Returns 12
calc.divide(10, 2)     # Returns 5.0
```

### process_data

Process lists with different operations:

```python
from myproject import process_data

data = [1, 2, 3, 4, 5]
process_data(data, operation="square")  # [1, 4, 9, 16, 25]
process_data(data, operation="double")  # [2, 4, 6, 8, 10]
process_data(data, operation="half")    # [0.5, 1.0, 1.5, 2.0, 2.5]
```

## Contributing

See [DEVELOPMENT.md](docs/DEVELOPMENT.md) for guidelines.

## License

MIT License - see LICENSE file for details
