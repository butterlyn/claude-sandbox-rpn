# Modern RPN

Modern RPN is a fully typed, thoroughly tested implementation of the
[`python-rpn`](https://github.com/augustawind/python-rpn) API. It is designed as
a drop-in library that keeps the familiar `solve_rpn`, `RPNError`,
`binary_ops`, and `unary_ops` interfaces while fixing long-standing bugs (like
operand ordering), enforcing precise decimal contexts, and embracing today’s
Python tooling: `uv`, `ruff`, `pyright`, `pytest`, and Zensical Docs.

## Installation

```bash
uv add modern-rpn
# or, using pip
pip install modern-rpn
```

The published package installs the importable `rpn` module for backwards
compatibility. Python 3.10 through 3.14 is supported.

## Usage

```python
from decimal import Decimal
from rpn import solve_rpn, RPNError

try:
    result: Decimal = solve_rpn("3 5 8 * 7 + *")
    print(result)  # 141
except RPNError as exc:
    print(f"Could not evaluate expression: {exc}")
```

### Decimal contexts

Every evaluation honors the supplied `decimal.Context`, enabling precise control
over rounding and traps:

```python
import decimal
from rpn import solve_rpn

ctx = decimal.Context(prec=2)
solve_rpn("10 3 /", context=ctx)  # Decimal('3.3')
```

## Development

This repository is managed with [`uv`](https://docs.astral.sh/uv/). After
cloning, install dependencies and run the full quality gate:

```bash
uv sync --all-extras --dev
uv run ruff check
uv run pyright
uv run pytest --cov
```

### Documentation

Documentation is authored with [Zensical](https://zensical.org) and deployed to
GitHub Pages. To preview locally:

```bash
uv run zensical serve
```

To build the static site (output in `site/`):

```bash
uv run zensical build --clean
```

### Tests

Every production module has a matching `tests/` module. Tests follow the
Arrange–Act–Assert pattern, are fully typed, and use pytest fixtures plus
parameterization to cover the supported operator set, whitespace handling,
decimal-context propagation, and error cases.

## CI/CD

GitHub Actions run the same `ruff`, `pyright`, `pytest`, and coverage jobs used
locally. Successful runs gate both publishing (via `uv publish`) and GitHub
Pages deployments for the docs site.