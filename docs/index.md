---
icon: lucide/rocket
---

# modern-rpn

`modern-rpn` is a batteries-included implementation of the classic
[`python-rpn`](https://github.com/augustawind/python-rpn) calculator. It keeps
the familiar `solve_rpn`/`RPNError` API while:

- fixing operand-order bugs for subtraction, division, modulo, and exponentiation
- providing typed string enums for both unary and binary operators
- exposing a deterministic `decimal.Context` story that you can override per call
- shipping with full test coverage, Pyright strict typing, and Ruff’s complete lint rule-set

## TL;DR

```python
from modern_rpn import solve_rpn

solve_rpn("3 4 + 2 *")   # Decimal('14')
solve_rpn("5 -3 abs +")  # Decimal('8')
```

!!! note "Why Decimal everywhere?"
    The original project leaned on `decimal.Decimal` to guarantee lossless
    calculations. The new implementation keeps that behavior so you can use it
    directly in financial tooling without silent binary floating-point drift.

## Design goals

1. **Compatibility** – remain drop-in for legacy codebases.
2. **Type safety** – every public surface is fully type hinted and checked with
   Pyright in strict mode.
3. **Determinism** – contexts are copied per evaluation to prevent global state
   leaks between threads/tests.
4. **Observability** – descriptive `RPNError` messages and raised decimal
   exceptions make debugging easy.

## Project structure

```
src/modern_rpn/
├── __init__.py   # Stable, documented public API
└── rpn.py        # Parsing, operator enums, evaluation logic
tests/
├── test___init__.py
└── test_rpn.py
docs/
├── index.md      # You are here
├── usage.md
└── reference.md
```

Explore the [usage guide](usage.md) to see more elaborate walkthroughs, then
jump into the [API reference](reference.md) for detailed signatures.
