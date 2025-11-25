---
icon: lucide/code
---

# API Reference

This page documents the public objects exposed by the `rpn` package.

## `solve_rpn`

```python
from decimal import Context, Decimal
from rpn import solve_rpn

result: Decimal = solve_rpn("3 5 +")
```

- Parameters:
  - `equation (str)`: whitespace-delimited Reverse Polish Notation expression.
  - `context (decimal.Context | None)`: optional context controlling precision,
    rounding, and traps. Defaults to the current global context.
- Returns: `Decimal` – the final value from the evaluation stack.
- Raises:
  - `RPNError` for invalid tokens or incorrect arity.
  - `decimal` exceptions (e.g., `DivisionByZero`, `InvalidOperation`) for
    numeric faults.

## `RPNError`

Custom exception signalling invalid expressions. The message is preserved and
shown when the exception is stringified:

```python
from rpn import RPNError

raise RPNError("Too few arguments for operator '+'")
```

## Operator dictionaries

Two dictionaries expose callable operator implementations keyed by the symbol
string:

```python
from rpn import binary_ops, unary_ops

binary_ops["+"]  # -> <method 'Decimal.__add__'...>
unary_ops["sqrt"]  # -> <built-in method sqrt of Decimal>
```

These mappings remain identical to the legacy `python-rpn` API, making it easy
to extend the operator set downstream or to introspect the supported symbols.

## Operator enums

String enums enumerate the supported operator symbols in a type-safe manner:

```python
from rpn import BinaryOperatorSymbol, UnaryOperatorSymbol

assert BinaryOperatorSymbol.ADD.value == "+"
assert UnaryOperatorSymbol.ABSOLUTE.value == "abs"
```

The enums are convenient for autocomplete and for guarding switch statements
without hard-coded string literals.
