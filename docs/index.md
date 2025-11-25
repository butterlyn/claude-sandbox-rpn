---
icon: lucide/calculator
---

# Modern RPN Overview

Modern RPN is a batteries-included rewrite of the venerable
[`python-rpn`](https://github.com/augustawind/python-rpn) package. The library
concentrates on three pillars:

1. **Correctness** – operand ordering is faithful to canonical Reverse Polish
   Notation, `decimal.Context` handling is explicit, and every parser edge case
   is covered by Arrange–Act–Assert-style tests.
2. **Developer experience** – modern toolchain (`uv`, `ruff`, `pyright`,
   `pytest`, `coverage`) plus PEP 561 typing and numpy-style docstrings.
3. **Documentation** – built with Zensical Docs and published through
   GitHub Pages.

## Why a new library?

The upstream `python-rpn` project is unmaintained and contains behavioural bugs
that leak into any consumers that depend on strict operand ordering. Modern RPN
keeps the original public API (`solve_rpn`, `RPNError`, `binary_ops`, and
`unary_ops`), but layers deterministic parsing, stricter errors, and richer
documentation on top.

## Feature highlights

- Drop-in `rpn` module import path with strict typing
- Binary and unary operator lookup tables exposed via both maps and enums
- Decimal contexts respected via `solve_rpn(..., context=Context(...))`
- Parameterized pytest suite with full coverage and docstrings
- Automated CI for linting, typing, tests, coverage, and publishing
- Zensical documentation site with GitHub Pages deployment workflow

## Quick start

```bash
uv add modern-rpn
python - <<'PY'
from rpn import solve_rpn
print(solve_rpn("3 5 8 * 7 + *"))
PY
```

For development commands, head over to [Usage](usage.md).
