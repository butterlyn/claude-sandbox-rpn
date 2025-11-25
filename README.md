# RPN - Reverse Polish Notation Calculator

A modern Python library for solving Reverse Polish Notation (RPN) expressions, featuring full type hints, comprehensive test coverage, and modern Python tooling.

## Features

- **Full Type Hints**: Complete type annotations for better IDE support and type safety
- **Modern Tooling**: Uses `uv` for package management, `ruff` for linting, and `pyright` for type checking
- **Comprehensive Tests**: 100% test coverage with pytest, including fixtures and parameterization
- **Decimal Precision**: Uses Python's `Decimal` type for precise arithmetic operations
- **API Compatible**: Mirrors the API and functionality of the original [python-rpn](https://github.com/augustawind/python-rpn) library

## Installation

```bash
# Using uv (recommended)
uv add rpn

# Or using pip
pip install rpn
```

## Usage

```python
from rpn import solve_rpn, RPNError
from decimal import Decimal

# Basic arithmetic
result = solve_rpn("3 5 +")  # Decimal('8')
result = solve_rpn("10 2 /")  # Decimal('0.2')

# Complex expressions
result = solve_rpn("3 4 + 5 2 - *")  # Decimal('-21')

# Unary operations
result = solve_rpn("9 sqrt")  # Decimal('3')
result = solve_rpn("-5 abs")  # Decimal('5')
result = solve_rpn("3.4 ceil")  # Decimal('4')

# Error handling
try:
    result = solve_rpn("3 +")
except RPNError as e:
    print(f"Error: {e}")
```

## Supported Operations

### Binary Operations
- `+` - Addition
- `-` - Subtraction
- `*` - Multiplication
- `/` - Division
- `%` - Modulo
- `**` - Power
- `//` - Floor division

### Unary Operations
- `abs` - Absolute value
- `sqrt` - Square root
- `ceil` - Ceiling function
- `floor` - Floor function

## Development

### Setup

```bash
# Clone the repository
git clone <repository-url>
cd rpn

# Install dependencies
uv sync --extra dev
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=rpn --cov-report=html

# Run specific test file
uv run pytest tests/test_rpn.py
```

### Linting and Type Checking

```bash
# Run ruff linter
uv run ruff check src/ tests/

# Run pyright type checker
uv run pyright src/ tests/

# Format code
uv run ruff format src/ tests/
```

## API Reference

### `solve_rpn(equation: str, context: Context | None = None) -> Decimal`

Solves an arithmetic problem in Reverse Polish Notation.

**Parameters:**
- `equation`: A string containing an RPN expression with space-separated tokens
- `context`: Optional Decimal context to use (defaults to `decimal.DefaultContext`)

**Returns:**
- `Decimal`: The result of evaluating the RPN expression

**Raises:**
- `RPNError`: If the expression is invalid (unknown operators, insufficient operands, etc.)
- `decimal.Overflow`: If the result exceeds the maximum representable value
- `decimal.InvalidOperation`: If an invalid operation is attempted (e.g., sqrt of negative)
- `decimal.DivisionByZero`: If division by zero is attempted

### `RPNError`

Exception raised for bad RPN input.

## Testing

The library includes comprehensive tests using pytest with:
- **Parameterization**: Tests multiple inputs efficiently
- **Fixtures**: Reusable test components (e.g., custom Decimal contexts)
- **100% Coverage**: All code paths are tested

## License

MIT License

## Acknowledgments

This library is a modernized version of [python-rpn](https://github.com/augustawind/python-rpn), maintaining API compatibility while adding modern Python best practices.
