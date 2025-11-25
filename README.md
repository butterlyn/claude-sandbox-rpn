# RPN Calc

[![CI](https://github.com/yourusername/rpn-calc/workflows/CI/badge.svg)](https://github.com/yourusername/rpn-calc/actions)
[![codecov](https://codecov.io/gh/yourusername/rpn-calc/branch/main/graph/badge.svg)](https://codecov.io/gh/yourusername/rpn-calc)
[![PyPI](https://img.shields.io/pypi/v/rpn-calc.svg)](https://pypi.org/project/rpn-calc/)
[![Python Versions](https://img.shields.io/pypi/pyversions/rpn-calc.svg)](https://pypi.org/project/rpn-calc/)
[![License](https://img.shields.io/github/license/yourusername/rpn-calc.svg)](https://github.com/yourusername/rpn-calc/blob/main/LICENSE)

A modern, well-tested Reverse Polish Notation (RPN) calculator library for Python.

## Features

- ✅ **Fully Typed**: Complete type hints for all APIs with strict type checking
- ✅ **Well Tested**: Comprehensive test suite with 95%+ coverage
- ✅ **Modern Tooling**: Built with uv, ruff, and pyright
- ✅ **Accurate**: Uses Python's Decimal for arbitrary precision arithmetic
- ✅ **Simple API**: Clean, intuitive interface with excellent error messages
- ✅ **Well Documented**: Comprehensive documentation with examples

## Installation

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

# Basic arithmetic
result = solve_rpn("3 4 +")
print(result)  # Decimal('7')

# Complex expressions
result = solve_rpn("15 7 1 1 + - / 3 * 2 1 1 + + -")
print(result)  # Decimal('5')

# Unary operators
result = solve_rpn("16 sqrt")
print(result)  # Decimal('4')

# Custom precision
from decimal import Context
context = Context(prec=2)
result = solve_rpn("1 3 /", context=context)
print(result)  # Decimal('0.33')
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

## Documentation

Full documentation is available at [https://yourusername.github.io/rpn-calc](https://yourusername.github.io/rpn-calc)

## Why RPN?

Reverse Polish Notation (RPN) is a mathematical notation where operators follow their operands. This eliminates the need for parentheses and follows a natural evaluation order using a stack.

**Example:**
- Infix: `(3 + 4) * 5`
- RPN: `3 4 + 5 *`

## Development

### Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/rpn-calc.git
cd rpn-calc

# Install dependencies
uv sync
```

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=rpn_calc --cov-report=html

# Run specific test
uv run pytest tests/test_rpn.py::TestSolveRpn::test_simple_addition
```

### Code Quality

```bash
# Run ruff linter
uv run ruff check src/ tests/

# Auto-fix issues
uv run ruff check --fix src/ tests/

# Format code
uv run ruff format src/ tests/

# Type checking
uv run pyright src/ tests/

# Run all checks
uv run pytest && uv run ruff check src/ tests/ && uv run pyright src/ tests/
```

### Building Documentation

```bash
cd docs
uv run zensical build
```

## Python Version Support

RPN Calc supports Python 3.10 through 3.14.

## Comparison with Other Libraries

This library is inspired by [python-rpn](https://github.com/augustawind/python-rpn) but built with modern Python best practices:

| Feature | rpn-calc | python-rpn |
|---------|----------|------------|
| Type Hints | ✅ Full | ❌ None |
| Test Coverage | ✅ 95%+ | ⚠️ Limited |
| Modern Tooling | ✅ uv, ruff, pyright | ❌ setuptools, no linting |
| Python 3.10-3.14 | ✅ Yes | ⚠️ 3.5-3.9 |
| Active Maintenance | ✅ Yes | ❌ No |
| Documentation | ✅ Comprehensive | ⚠️ Basic |
| CI/CD | ✅ GitHub Actions | ❌ None |
| Bug Fixes | ✅ Fixed operator order | ⚠️ Known issues |

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](docs/contributing.md) for guidelines.

### Development Workflow

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and quality checks
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Inspired by [python-rpn](https://github.com/augustawind/python-rpn)
- Built with [uv](https://github.com/astral-sh/uv)
- Linted with [ruff](https://github.com/astral-sh/ruff)
- Type-checked with [pyright](https://github.com/microsoft/pyright)
- Documented with [zensical](https://zensical.org/)

## Support

- 📖 [Documentation](https://yourusername.github.io/rpn-calc)
- 🐛 [Issue Tracker](https://github.com/yourusername/rpn-calc/issues)
- 💬 [Discussions](https://github.com/yourusername/rpn-calc/discussions)

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for a list of changes in each release.
