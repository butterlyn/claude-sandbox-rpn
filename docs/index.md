---
icon: lucide/calculator
---

# RPN Calculator

A modern, fully-typed Reverse Polish Notation calculator library for Python.

## Features

- :sparkles: **Modern Python** - Full type hints, Python 3.10+ support
- :zap: **High Precision** - Uses `decimal.Decimal` for arbitrary precision arithmetic
- :test_tube: **Well Tested** - Comprehensive test suite with 95%+ coverage
- :package: **Zero Dependencies** - Only uses Python standard library
- :books: **Fully Documented** - NumPy-style docstrings

## Quick Start

```python
from rpn_calc import solve_rpn

# Basic arithmetic
result = solve_rpn("3 4 +")  # 7
result = solve_rpn("10 3 -")  # -7 (3 - 10)
result = solve_rpn("2 3 4 * +")  # 14 (2 + (3 * 4))

# Unary operators
result = solve_rpn("-5 abs")  # 5
result = solve_rpn("16 sqrt")  # 4
result = solve_rpn("3.7 ceil")  # 4
result = solve_rpn("3.7 floor")  # 3

# Complex expressions
result = solve_rpn("3 -4 abs + 7 * 10 100 sqrt - *")  # 0
```

## Supported Operators

### Binary Operators

| Operator | Description | Example |
|----------|-------------|---------|
| `+` | Addition | `3 5 +` → 8 |
| `-` | Subtraction | `3 5 -` → 2 (5-3) |
| `*` | Multiplication | `3 5 *` → 15 |
| `/` | True Division | `3 6 /` → 2 |
| `%` | Modulo | `5 17 %` → 2 |
| `**` | Power | `3 2 **` → 8 |
| `//` | Floor Division | `5 17 //` → 3 |

### Unary Operators

| Operator | Description | Example |
|----------|-------------|---------|
| `abs` | Absolute value | `-5 abs` → 5 |
| `sqrt` | Square root | `16 sqrt` → 4 |
| `ceil` | Ceiling | `3.2 ceil` → 4 |
| `floor` | Floor | `3.8 floor` → 3 |

## Installation

```bash
pip install rpn-calc
```

Or with uv:

```bash
uv add rpn-calc
```

## License

MIT License - see [LICENSE](https://github.com/rpn-calc/rpn-calc/blob/main/LICENSE) for details.
