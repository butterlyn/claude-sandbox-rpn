# RPN Experimental

A modern, type-safe Reverse Polish Notation (RPN) calculator library for Python.

[![PyPI version](https://img.shields.io/pypi/v/rpn-experimental.svg)](https://pypi.org/project/rpn-experimental/)
[![Python versions](https://img.shields.io/pypi/pyversions/rpn-experimental.svg)](https://pypi.org/project/rpn-experimental/)
[![License](https://img.shields.io/github/license/butterlyn/claude-sandbox-rpn)](https://github.com/butterlyn/claude-sandbox-rpn/blob/main/LICENSE)

## Features

- 🔢 **Full operator support**: Addition, subtraction, multiplication, division, modulo, floor division, exponentiation
- 🧮 **Unary operators**: Absolute value, square root, ceiling, floor
- 📏 **Arbitrary precision**: Uses Python's `Decimal` type for precise calculations
- 🔒 **Type-safe**: Full type hints and strict type checking with Pyright
- 🧪 **Well-tested**: Comprehensive test suite with 99%+ coverage
- 📖 **Well-documented**: NumPy-style docstrings and full API documentation

## Quick Start

```python
from rpn_experimental import solve_rpn

# Basic arithmetic
result = solve_rpn("3 5 +")  # 8
result = solve_rpn("10 3 -")  # 7
result = solve_rpn("4 5 *")  # 20

# Complex expressions
result = solve_rpn("3.4 -3 abs + 100 sqrt -")  # 3.6

# Using unary operators
result = solve_rpn("-5 abs")  # 5
result = solve_rpn("9 sqrt")  # 3
```

## Installation

```bash
pip install rpn-experimental
```

Or with uv:

```bash
uv add rpn-experimental
```

## Documentation

- [Getting Started](getting-started/installation.md)
- [API Reference](api/index.md)
- [Changelog](changelog.md)

## License

This project is licensed under the MIT License - see the [LICENSE](https://github.com/butterlyn/claude-sandbox-rpn/blob/main/LICENSE) file for details.
