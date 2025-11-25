# RPN Calc

A modern Python library for solving Reverse Polish Notation (RPN) expressions.

## Features

- **Type-Safe**: Fully type-hinted with strict pyright validation
- **Precise**: Uses Python's `Decimal` type for accurate arithmetic
- **Extensible**: Clean API with operator enums for easy extension
- **Compatible**: Supports Python 3.10 through 3.14
- **Well-Tested**: Comprehensive test suite with 90%+ coverage

## Quick Start

### Installation

Install using pip:

```bash
pip install rpn-calc
```

Or using uv:

```bash
uv add rpn-calc
```

### Basic Usage

```python
from rpn_calc import solve_rpn

# Simple addition
result = solve_rpn("3 4 +")
print(result)  # Decimal('7')

# Complex expression: 3.4 + abs(-3) - sqrt(100) = 6.4 - 10 = -3.6
result = solve_rpn("3.4 -3 abs + 100 sqrt -")
print(result)  # Decimal('-3.6')
```

## Supported Operators

### Binary Operators

| Operator | Description       | Example          |
|----------|-------------------|------------------|
| `+`      | Addition          | `3 4 +` → `7`    |
| `-`      | Subtraction       | `10 3 -` → `7`   |
| `*`      | Multiplication    | `6 7 *` → `42`   |
| `/`      | True Division     | `15 3 /` → `5`   |
| `%`      | Modulo            | `10 3 %` → `1`   |
| `//`     | Floor Division    | `10 3 //` → `3`  |
| `**`     | Exponentiation    | `2 3 **` → `8`   |

### Unary Operators

| Operator | Description       | Example            |
|----------|-------------------|--------------------|
| `abs`    | Absolute Value    | `-5 abs` → `5`     |
| `sqrt`   | Square Root       | `16 sqrt` → `4`    |
| `ceil`   | Ceiling           | `3.2 ceil` → `4`   |
| `floor`  | Floor             | `3.8 floor` → `3`  |

## Error Handling

The library provides specific exception types for different error conditions:

```python
from rpn_calc import solve_rpn, RPNError, InsufficientOperandsError

try:
    solve_rpn("3 +")  # Missing operand
except InsufficientOperandsError as e:
    print(f"Error: {e}")
    # Error: Too few arguments for operator '+': requires 2, but only 1 available
except RPNError as e:
    print(f"RPN Error: {e}")
```

## License

This project is licensed under the MIT License.
