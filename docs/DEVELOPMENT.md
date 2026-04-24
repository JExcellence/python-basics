# Development Guide

Guidelines for developing MyProject locally.

## Setup

### Prerequisites

- Python 3.12+
- Git

### Initial Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/myproject.git
cd myproject

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install in development mode with all dependencies
pip install -e ".[dev]"
```

## Development Workflow

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_core.py

# Run with coverage report
pytest --cov=src --cov-report=html
```

### Code Quality

```bash
# Format code with Black
black src tests examples

# Lint with Ruff
ruff check src tests examples --fix

# Type checking with mypy
mypy src
```

### Before Committing

Run this script to verify everything:

```bash
# Format code
black src tests examples

# Lint and fix
ruff check src tests examples --fix

# Run type checker
mypy src

# Run tests
pytest
```

Or just run all checks in one go:

```bash
black src tests examples && ruff check src tests examples --fix && mypy src && pytest
```

## Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/) format:

```
type(scope): subject line

Longer description explaining the change, why it's needed, and any
side effects or breaking changes.

Closes #123
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `test`: Test additions or changes
- `refactor`: Code refactoring without changing functionality
- `perf`: Performance improvements
- `chore`: Build, CI, dependency updates

**Examples:**

```
feat(core): add divide method to Calculator

- Implements division operation with zero check
- Raises ValueError if divisor is zero
- Returns float result

Closes #42
```

```
fix(utils): handle empty list in calculate_average

- Previously raised IndexError
- Now raises ValueError with clear message
- Added test cases for edge case
```

## Project Structure

```
src/myproject/          # Main package
├── __init__.py         # Package metadata and exports
├── core.py             # Core functionality
├── utils.py            # Utility functions
└── config.py           # Configuration and settings

tests/                  # Test suite
├── test_core.py        # Tests for core module
└── test_utils.py       # Tests for utilities

examples/               # Usage examples
├── basic_usage.py
├── advanced_usage.py
└── data_pipeline.py

docs/                   # Documentation
└── DEVELOPMENT.md      # This file
```

## Key Design Principles

1. **Type Hints**: All public functions must have type hints
2. **Docstrings**: All public functions and classes must have docstrings
3. **Error Handling**: Validate inputs at system boundaries
4. **Testing**: Aim for high test coverage, especially for public APIs
5. **Simplicity**: Prefer simple, explicit code over clever abstractions

## Adding a New Module

1. Create `src/myproject/my_module.py`
2. Add type hints and docstrings to all functions
3. Add unit tests in `tests/test_my_module.py`
4. Update `src/myproject/__init__.py` to export public APIs
5. Update README.md if adding public functionality
6. Commit with `feat(my_module): Brief description`

## Dependency Management

Dependencies are listed in `pyproject.toml`:

```toml
dependencies = [
    "pydantic>=2.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.4",
    # ... other dev dependencies
]
```

To add a new dependency:

1. Add to appropriate section in `pyproject.toml`
2. Run `pip install -e ".[dev]"`
3. Update requirements if external documentation needed
4. Commit with `chore: add dependency-name`

## Python Version

This project targets Python 3.12+ to use:
- Type union syntax: `list[int]` instead of `List[int]`
- Per-function overloads with `@overload`
- Modern f-strings with full expression support

## Common Tasks

### Run an example

```bash
python examples/basic_usage.py
python examples/advanced_usage.py
python examples/data_pipeline.py
```

### Check test coverage

```bash
pytest --cov=src --cov-report=html
open htmlcov/index.html  # macOS
start htmlcov/index.html # Windows
```

### Add type checking to IDE

For VS Code, install Pylance extension and add to settings.json:

```json
"python.linting.mypyEnabled": true,
"python.linting.mypyArgs": ["--strict"]
```

## Troubleshooting

**Import errors after installation:**
```bash
pip install -e ".[dev]"
```

**Tests fail to find modules:**
Ensure `src/myproject/__init__.py` exists and venv is activated.

**Type checking fails:**
Run `mypy src` to see specific errors.

## References

- [Python Type Hints](https://docs.python.org/3/library/typing.html)
- [Google Docstring Style](https://google.github.io/styleguide/pyguide.html#38-comments-and-docstrings)
- [Pytest Documentation](https://docs.pytest.org/)
- [Conventional Commits](https://www.conventionalcommits.org/)
