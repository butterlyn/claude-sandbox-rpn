# Modern Python RPN

Modern, fully typed Reverse Polish Notation evaluator that mirrors the public API of
[augustawind/python-rpn](https://github.com/augustawind/python-rpn) while fixing long-standing
bugs and adopting current Python packaging practices.

## Why this fork?

- **Drop-in API** – still import `solve_rpn` and `RPNError` from `rpn`.
- **Correct maths** – operand ordering follows true RPN semantics and unary operators now return
  `Decimal` values instead of mixing ints into the stack.
- **Decimal safety** – expressions execute inside an isolated `decimal.Context`, so callers can
  supply their own context without it being mutated.
- **Modern toolchain** – managed with [uv](https://github.com/astral-sh/uv), linted by Ruff, typed
  with Pyright, and tested via pytest + coverage.
- **First-class CLI** – the `rpn` console script now prints results even when they are zero and
  offers an optional `--precision` flag.

## Installation

Use `uv` for best results:

```bash
uv pip install rpn
```

Or, from a clone of this repository:

```bash
uv sync
```

## Library usage

```python
from decimal import Context

from rpn import RPNError, solve_rpn

print(solve_rpn("3 5 +"))               # -> Decimal('8')
print(solve_rpn("3 5 -"))               # -> Decimal('-2')

high_precision = Context(prec=50)
print(solve_rpn("1 3 /", context=high_precision))

try:
    solve_rpn("3 +")
except RPNError as err:
    print(f"Invalid expression: {err}")
```

## CLI usage

```bash
rpn "3 4 5 + *"
# 27

rpn --precision 60 "1 3 /"
```

Notes:

- Quote expressions so the shell preserves whitespace and negative numbers.
- Exit code `0` indicates success, `1` signals an RPN/validation issue, and `2` surfaces Decimal
  runtime errors (overflow, division by zero, etc.).

## Development workflow

```bash
uv sync
uv run ruff check .
uv run pyright
uv run pytest
```

Tests are written in a TDD style with parametrised cases and fixtures to cover the legacy behaviour,
CLI edge cases, and Decimal-context guarantees.

## Differences from the legacy project

- Unary operators now push `Decimal` objects instead of ints, eliminating mixed numeric types.
- Operand ordering for subtraction/division/floor-division/modulo/power adheres to real RPN rules.
- Expressions run inside an isolated `decimal.localcontext`, so providing a custom context will not
  mutate global state.
- The CLI prints zero results, validates the optional precision flag, and reports richer errors.

These changes keep the surface area identical while making the library safe for modern Python
applications.