# RPN Experimental

[![CI](https://github.com/butterlyn/claude-sandbox-rpn/actions/workflows/ci.yml/badge.svg)](https://github.com/butterlyn/claude-sandbox-rpn/actions/workflows/ci.yml)
[![PyPI version](https://img.shields.io/pypi/v/rpn-experimental.svg)](https://pypi.org/project/rpn-experimental/)
[![Python versions](https://img.shields.io/pypi/pyversions/rpn-experimental.svg)](https://pypi.org/project/rpn-experimental/)
[![License](https://img.shields.io/github/license/butterlyn/claude-sandbox-rpn)](https://github.com/butterlyn/claude-sandbox-rpn/blob/main/LICENSE)
[![Coverage](https://img.shields.io/badge/coverage-99%25-brightgreen.svg)](https://github.com/butterlyn/claude-sandbox-rpn)

A modern, type-safe Reverse Polish Notation (RPN) calculator library for Python.

## Features

- 🔢 **Full operator support**: Addition, subtraction, multiplication, division, modulo, floor division, exponentiation
- 🧮 **Unary operators**: Absolute value, square root, ceiling, floor
- 📏 **Arbitrary precision**: Uses Python's `Decimal` type for precise calculations
- 🔒 **Type-safe**: Full type hints and strict type checking with Pyright
- 🧪 **Well-tested**: Comprehensive test suite with 99%+ coverage
- 📖 **Well-documented**: NumPy-style docstrings and full API documentation

## Installation

```bash
pip install rpn-experimental
```

Or with uv:

```bash
uv add rpn-experimental
```

## Quick Start

```python
from rpn_experimental import solve_rpn

# Basic arithmetic
result = solve_rpn("3 5 +")  # Decimal('8')
result = solve_rpn("10 3 -")  # Decimal('7')
result = solve_rpn("4 5 *")  # Decimal('20')
result = solve_rpn("15 3 /")  # Decimal('5')

# Complex expressions
result = solve_rpn("3.4 -3 abs + 100 sqrt -")  # Decimal('3.6')

# Using unary operators
result = solve_rpn("-5 abs")  # Decimal('5')
result = solve_rpn("9 sqrt")  # Decimal('3')
result = solve_rpn("3.7 ceil")  # Decimal('4')
result = solve_rpn("3.7 floor")  # Decimal('3')
```

## Supported Operators

### Binary Operators

| Operator | Description      | Example   | Result |
|----------|------------------|-----------|--------|
| `+`      | Addition         | `3 5 +`   | 8      |
| `-`      | Subtraction      | `3 5 -`   | 2      |
| `*`      | Multiplication   | `3 5 *`   | 15     |
| `/`      | True division    | `2 5 /`   | 2.5    |
| `%`      | Modulo           | `3 5 %`   | 2      |
| `//`     | Floor division   | `3 5 //`  | 1      |
| `**`     | Exponentiation   | `2 3 **`  | 9      |

### Unary Operators

| Operator | Description    | Example    | Result |
|----------|----------------|------------|--------|
| `abs`    | Absolute value | `-5 abs`   | 5      |
| `sqrt`   | Square root    | `9 sqrt`   | 3      |
| `ceil`   | Ceiling        | `3.4 ceil` | 4      |
| `floor`  | Floor          | `3.4 floor`| 3      |

## Error Handling

```python
from rpn_experimental import solve_rpn, RPNError
import decimal

try:
    solve_rpn("3 +")  # Too few arguments
except RPNError as e:
    print(e)  # "Too few arguments for operator '+'"

try:
    solve_rpn("-5 sqrt")  # Invalid operation
except decimal.InvalidOperation:
    print("Cannot take square root of negative number")
```

## Documentation

Full documentation is available at [https://butterlyn.github.io/claude-sandbox-rpn](https://butterlyn.github.io/claude-sandbox-rpn).

## Development

```bash
# Clone the repository
git clone https://github.com/butterlyn/claude-sandbox-rpn.git
cd claude-sandbox-rpn

# Install dependencies
uv sync --all-groups

# Run tests
uv run pytest

# Run linting
uv run ruff check src tests

# Run type checking
uv run pyright src tests

# Build documentation
uv run mkdocs serve
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.