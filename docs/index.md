# RPN Calculator

A modern, type-safe Reverse Polish Notation calculator for Python.

## Features

- **Type-safe**: Fully type-hinted with Pyright strict mode
- **Well-tested**: Comprehensive test suite with 100% coverage
- **Modern tooling**: Built with uv, ruff, and pytest
- **API compatible**: Mirrors the API of the original python-rpn library

## Installation

```bash
pip install rpn-calculator
```

Or using uv:

```bash
uv add rpn-calculator
```

## Quick Start

```python
from rpn import solve_rpn

# Basic arithmetic
result = solve_rpn("3 5 +")
print(result)  # 8

# Complex expressions
result = solve_rpn("3.4 -3 abs + 100 sqrt -")
print(result)  # 3.6
```

## Binary Operators

- `+`: addition
- `-`: subtraction
- `*`: multiplication
- `/`: division
- `%`: modulo
- `**`: exponentiation
- `//`: floor division

## Unary Operators

- `abs`: absolute value
- `sqrt`: square root
- `ceil`: ceiling function
- `floor`: floor function

## Error Handling

```python
from rpn import RPNError, solve_rpn
import decimal

try:
    solve_rpn("3 +")  # Too few operands
except RPNError as e:
    print(e)

try:
    solve_rpn("0 5 /")  # Division by zero
except decimal.DivisionByZero:
    print("Cannot divide by zero")
```

## Documentation

See the [API Reference](api.md) for detailed documentation.
