# Modern RPN

A modern, type-safe, and fully tested Python library for solving Reverse Polish Notation (RPN) expressions.

This library is designed to mirror the functionality of `python-rpn` but built with modern Python tooling and best practices.

## Features

- **Full RPN Support**: Supports standard arithmetic operations (`+`, `-`, `*`, `/`, `^`, `%`, `//`).
- **Modern Tooling**: Built with `uv`, `ruff`, `pyright`.
- **Type Safe**: 100% type hinted and strict mode checked.
- **Tested**: Comprehensive test suite with `pytest`.
- **Documented**: Clear documentation using MkDocs Material.

## Installation

```bash
pip install modern-rpn
```

## Usage

```python
from modern_rpn import solve

# Simple arithmetic
print(solve("3 4 +"))  # 7.0

# Complex expressions
# (3 + 4) * 2
print(solve("3 4 + 2 *"))  # 14.0

# Division
print(solve("10 2 /"))  # 5.0
```

## Development

Prerequisites: `uv`

```bash
# Install dependencies
uv sync

# Run tests
uv run pytest

# Run linting
uv run ruff check .

# Run type checking
uv run pyright

# Serve docs
uv run mkdocs serve
```

## License

MIT
