# RPN Calculator

A modern, type-safe Reverse Polish Notation calculator for Python.

[![CI](https://github.com/yourusername/rpn-calculator/workflows/CI/badge.svg)](https://github.com/yourusername/rpn-calculator/actions)
[![PyPI version](https://badge.fury.io/py/rpn-calculator.svg)](https://badge.fury.io/py/rpn-calculator)
[![Python 3.10+](https://img.shields.io/badge/python-3.10+-blue.svg)](https://www.python.org/downloads/)
[![Code style: ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

## Features

- **Type-safe**: Fully type-hinted with Pyright strict mode
- **Well-tested**: Comprehensive test suite with 100% coverage
- **Modern tooling**: Built with [uv](https://github.com/astral-sh/uv), [ruff](https://github.com/astral-sh/ruff), and [pytest](https://pytest.org/)
- **API compatible**: Mirrors the API of the original [python-rpn](https://github.com/augustawind/python-rpn) library
- **Python 3.10-3.14**: Compatible with Python 3.10 through 3.14

## Installation

```bash
pip install rpn-calculator
```

Or using [uv](https://github.com/astral-sh/uv):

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

## Supported Operators

### Binary Operators

- `+`: addition
- `-`: subtraction
- `*`: multiplication
- `/`: division
- `%`: modulo
- `**`: exponentiation
- `//`: floor division

### Unary Operators

- `abs`: absolute value
- `sqrt`: square root
- `ceil`: ceiling function
- `floor`: floor function

## Examples

```python
from rpn import solve_rpn, RPNError
import decimal

# Basic operations
solve_rpn("3 5 +")      # 8
solve_rpn("10 5 -")     # 5
solve_rpn("4 3 *")      # 12
solve_rpn("10 2 /")     # 5

# Complex expressions
solve_rpn("5 3 + 2 *")  # 16
solve_rpn("3 -4 abs +") # 7

# Error handling
try:
    solve_rpn("3 +")
except RPNError as e:
    print(e)  # "Too few arguments for operator '+'"

try:
    solve_rpn("0 5 /")
except decimal.DivisionByZero:
    print("Cannot divide by zero")
```

## Development

This project uses modern Python tooling:

- **[uv](https://github.com/astral-sh/uv)**: Fast Python package installer and resolver
- **[ruff](https://github.com/astral-sh/ruff)**: Fast Python linter with ALL rules enabled
- **[pyright](https://github.com/microsoft/pyright)**: Type checker in strict mode
- **[pytest](https://pytest.org/)**: Testing framework with fixtures and parameterization
- **[zensical](https://zensical.org/)**: Documentation framework

### Setup

```bash
# Install uv
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install dependencies
uv sync --dev --all-extras

# Run tests
uv run pytest

# Run linting
uv run ruff check src/ tests/
uv run pyright src/

# Build package
uv build
```

## Documentation

Full documentation is available at [https://yourusername.github.io/rpn-calculator/](https://yourusername.github.io/rpn-calculator/).

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please ensure:

1. All tests pass: `uv run pytest`
2. Code passes linting: `uv run ruff check src/ tests/`
3. Type checking passes: `uv run pyright src/`
4. Code coverage remains at 100%

## Acknowledgments

This library is a modernized version of [python-rpn](https://github.com/augustawind/python-rpn) by augustawind, rebuilt with modern Python best practices.
