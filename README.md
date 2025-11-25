# RPN Calc

[![CI](https://github.com/example/rpn-calc/actions/workflows/ci.yml/badge.svg)](https://github.com/example/rpn-calc/actions/workflows/ci.yml)
[![PyPI version](https://img.shields.io/pypi/v/rpn-calc.svg)](https://pypi.org/project/rpn-calc/)
[![Python versions](https://img.shields.io/pypi/pyversions/rpn-calc.svg)](https://pypi.org/project/rpn-calc/)
[![License](https://img.shields.io/pypi/l/rpn-calc.svg)](https://github.com/example/rpn-calc/blob/main/LICENSE)

A modern Python library for solving Reverse Polish Notation (RPN) expressions.

## Features

- 🔢 **Precise Arithmetic**: Uses Python's `Decimal` type for accurate calculations
- 🏷️ **Type-Safe**: Fully type-hinted with strict pyright validation
- 🧪 **Well-Tested**: Comprehensive test suite with 90%+ coverage
- 📚 **Documented**: Complete API documentation with examples
- 🐍 **Modern Python**: Supports Python 3.10 through 3.14

## Installation

Install using pip:

```bash
pip install rpn-calc
```

Or using uv:

```bash
uv add rpn-calc
```

## Quick Start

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

## Expression Validation

```python
from rpn_calc import validate_expression

is_valid, error = validate_expression("3 4 +")
print(is_valid)  # True

is_valid, error = validate_expression("3 foo +")
print(is_valid)  # False
print(error)     # "Unknown identifier 'foo'"
```

## Development

### Setup

```bash
# Clone the repository
git clone https://github.com/example/rpn-calc.git
cd rpn-calc

# Install dependencies with uv
uv sync --all-extras
```

### Running Tests

```bash
uv run pytest
```

### Running Linters

```bash
# Run ruff linter
uv run ruff check src/ tests/

# Run ruff formatter
uv run ruff format src/ tests/

# Run pyright type checker
uv run pyright
```

### Building Documentation

```bash
uv run zensical build
```

## Migration from python-rpn

This library is a modern replacement for the unmaintained `python-rpn` library.
The API is largely compatible:

```python
# Old (python-rpn)
from rpn import solve_rpn, RPNError

# New (rpn-calc)
from rpn_calc import solve_rpn, RPNError
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request
