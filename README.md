# RPN Calculator

[![CI](https://github.com/rpn-calc/rpn-calc/actions/workflows/ci.yml/badge.svg)](https://github.com/rpn-calc/rpn-calc/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/rpn-calc)](https://pypi.org/project/rpn-calc/)
[![Python](https://img.shields.io/pypi/pyversions/rpn-calc)](https://pypi.org/project/rpn-calc/)
[![License](https://img.shields.io/github/license/rpn-calc/rpn-calc)](https://github.com/rpn-calc/rpn-calc/blob/main/LICENSE)

A modern, fully-typed Reverse Polish Notation calculator library for Python.

## Features

- 🚀 **Modern Python** - Full type hints, Python 3.10+ support
- ⚡ **High Precision** - Uses `decimal.Decimal` for arbitrary precision arithmetic  
- 🧪 **Well Tested** - Comprehensive test suite with 95%+ coverage
- 📦 **Zero Dependencies** - Only uses Python standard library
- 📚 **Fully Documented** - NumPy-style docstrings

## Installation

```bash
pip install rpn-calc
```

Or with uv:

```bash
uv add rpn-calc
```

## Quick Start

```python
from rpn_calc import solve_rpn

# Basic arithmetic
result = solve_rpn("3 4 +")  # 7
result = solve_rpn("2 3 4 * +")  # 14 (2 + (3 * 4))

# Unary operators
result = solve_rpn("-5 abs")  # 5
result = solve_rpn("16 sqrt")  # 4
result = solve_rpn("3.7 ceil")  # 4

# Complex expressions
result = solve_rpn("3 -4 abs + 7 * 10 100 sqrt - *")  # 0
```

## Supported Operators

### Binary Operators

| Operator | Description |
|----------|-------------|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | True Division |
| `%` | Modulo |
| `**` | Power |
| `//` | Floor Division |

### Unary Operators

| Operator | Description |
|----------|-------------|
| `abs` | Absolute value |
| `sqrt` | Square root |
| `ceil` | Ceiling |
| `floor` | Floor |

## Error Handling

```python
from rpn_calc import solve_rpn, RPNError

try:
    solve_rpn("3 +")  # Missing operand
except RPNError as e:
    print(e)  # "Too few arguments for operator '+'"
```

## API Reference

### `solve_rpn(equation, context=None)`

Evaluate an RPN expression.

**Parameters:**
- `equation` (str): The RPN expression to evaluate
- `context` (decimal.Context, optional): Custom decimal context

**Returns:**
- `decimal.Decimal`: The result

**Raises:**
- `RPNError`: For invalid expressions
- `decimal.DivisionByZero`: For division by zero
- `decimal.InvalidOperation`: For invalid operations (e.g., sqrt of negative)
- `decimal.Overflow`: For overflow errors

### Enums

```python
from rpn_calc import BinaryOperator, UnaryOperator

print(BinaryOperator.ADD)  # "+"
print(UnaryOperator.SQRT)  # "sqrt"
```

## Development

```bash
# Clone the repository
git clone https://github.com/rpn-calc/rpn-calc.git
cd rpn-calc

# Install dependencies
uv sync

# Run tests
uv run pytest

# Run linters
uv run ruff check .
uv run pyright
```

## Compatibility

This library mirrors the API of [python-rpn](https://github.com/augustawind/python-rpn) but with modern Python best practices:

- Full type hints
- String enums for operators
- Comprehensive test coverage
- Modern tooling (uv, ruff, pyright)

## License

MIT License - see [LICENSE](LICENSE) for details.
