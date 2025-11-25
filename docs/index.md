# RPN Calc

A modern, well-tested Reverse Polish Notation (RPN) calculator library for Python.

## Features

- ✅ **Fully Typed**: Complete type hints for all APIs
- ✅ **Well Tested**: Comprehensive test suite with 95%+ coverage
- ✅ **Modern**: Built with the latest Python best practices (uv, ruff, pyright)
- ✅ **Accurate**: Uses Python's Decimal for arbitrary precision
- ✅ **Simple API**: Easy to use with a clean, intuitive interface

## Quick Start

Install the library:

```bash
pip install rpn-calc
```

Use it in your code:

```python
from rpn_calc import solve_rpn

# Basic arithmetic
result = solve_rpn("3 4 +")
print(result)  # 7

# Complex expressions
result = solve_rpn("15 7 1 1 + - / 3 * 2 1 1 + + -")
print(result)  # 5

# Unary operators
result = solve_rpn("16 sqrt")
print(result)  # 4
```

## Supported Operations

### Binary Operators
- `+`: Addition
- `-`: Subtraction
- `*`: Multiplication
- `/`: Division
- `%`: Modulo
- `**`: Exponentiation
- `//`: Floor division

### Unary Operators
- `abs`: Absolute value
- `sqrt`: Square root
- `ceil`: Ceiling
- `floor`: Floor

## Why RPN?

Reverse Polish Notation (RPN) is a mathematical notation where operators follow their operands. This eliminates the need for parentheses and follows a natural evaluation order using a stack.

For example:
- Infix: `(3 + 4) * 5`
- RPN: `3 4 + 5 *`

## Python Version Support

RPN Calc supports Python 3.10 through 3.14.

## License

RPN Calc is released under the MIT License.
