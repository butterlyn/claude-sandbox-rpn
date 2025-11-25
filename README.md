# modern-rpn

[![CI](https://github.com/nicholasbutterly/modern-rpn/actions/workflows/ci.yml/badge.svg)](https://github.com/nicholasbutterly/modern-rpn/actions/workflows/ci.yml)
[![Docs](https://github.com/nicholasbutterly/modern-rpn/actions/workflows/docs.yml/badge.svg)](https://nicholasbutterly.github.io/modern-rpn/)

Modern, fully typed Reverse Polish Notation utilities that mirror the original
[`python-rpn`](https://github.com/augustawind/python-rpn) API while fixing its
longstanding bugs (notably operand ordering for non-commutative operators) and
adding best-in-class tooling. The library is shipped with comprehensive tests,
strict typing, Ruff’s complete lint rule-set, and documentation powered by
[Zensical](https://zensical.org/).

## Key features

- Drop-in replacements for `solve_rpn` and `RPNError` plus ergonomic enums for
  unary/binary operators
- Decimal-first evaluation with configurable `decimal.Context`
- 100 % pytest coverage, ARRANGE–ACT–ASSERT test layout, and Pyright strict typing
- Tooling via `uv`, `ruff`, `pyright`, and GitHub Actions (quality gates +
  release + Zensical-powered docs publishing)

## Installation

### With uv (recommended)

```bash
uv add modern-rpn
```

### With pip

```bash
pip install modern-rpn
```

## Usage

```python
from decimal import Decimal

from modern_rpn import RPNError, solve_rpn

expression = "3 4 + 2 / 5 **"

try:
    result = solve_rpn(expression)
except RPNError as exc:
    raise SystemExit(f"invalid expression: {exc}") from exc

print(Decimal(result))  # 3125
```

See the [full documentation](https://nicholasbutterly.github.io/modern-rpn/) for
operator references, decimal tuning, and advanced examples.

## Development workflow

All commands run through `uv` so you never have to manage virtual environments
by hand.

```bash
# Install all dependencies (runtime + dev)
uv sync --all-groups

# Format & lint
uv run ruff format .
uv run ruff check .

# Static types
uv run pyright

# Tests + coverage (xml + term)
uv run pytest

# Build docs locally (served at http://127.0.0.1:8000)
uv run --group docs zensical serve -f zensical.toml
```

## Publishing

The repository includes GitHub workflows that:

- run Ruff, Pyright, pytest, and coverage on every push / PR
- publish packages to PyPI via `uv publish` when a GitHub Release is created
- build and publish the Zensical documentation site to GitHub Pages

To release manually:

```bash
uv build
UV_PUBLISH_TOKEN=your-pypi-token uv publish
```

## License

MIT © 2025 Nicholas Butterly