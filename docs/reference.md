---
icon: lucide/list-tree
---

# API reference

This page documents the public modules, classes, and functions that make up
`modern-rpn`. Everything lives under the `modern_rpn` namespace and is imported
in `modern_rpn.__all__` for convenience.

## `modern_rpn.solve_rpn(expression: str, *, context: decimal.Context | None = None) -> Decimal`

Evaluates a whitespace-delimited Reverse Polish Notation expression.

### Parameters

| Name        | Type              | Description                                                                 |
| ----------- | ----------------- | --------------------------------------------------------------------------- |
| expression  | `str`             | Tokens separated by whitespace. Numbers use the Decimal syntax.            |
| context     | `decimal.Context` | Optional context used for precision/traps. Defaults to a safe global copy. |

### Returns

`decimal.Decimal` – the evaluated result.

### Raises

- `RPNError` – malformed expressions, unknown identifiers, stack under/overflow
- `decimal.ArithmeticError` – division by zero, invalid square roots, overflow, etc.

### Example

```python
from modern_rpn import solve_rpn

result = solve_rpn("3 4 + 2 / 5 **")
```

## `modern_rpn.RPNError(message: str)`

An exception raised for invalid expressions. It inherits from `ValueError` to
remain backward compatible with the legacy package.

```python
from modern_rpn import RPNError, solve_rpn

try:
    solve_rpn("3 +")
except RPNError as exc:
    handle(exc)
```

## Operator enums

### `modern_rpn.BinaryOperator`

| Member             | Token | Description           |
| ------------------ | ----- | --------------------- |
| `ADD`              | `+`   | Addition              |
| `SUBTRACT`         | `-`   | Subtraction           |
| `MULTIPLY`         | `*`   | Multiplication        |
| `TRUE_DIVIDE`      | `/`   | True division         |
| `MODULO`           | `%`   | Modulo                |
| `POWER`            | `**`  | Exponentiation        |
| `FLOOR_DIVIDE`     | `//`  | Floor division        |

```python
from modern_rpn import BinaryOperator

BinaryOperator.ADD.value      # '+'
BinaryOperator.ADD.apply(Decimal("1"), Decimal("2"))  # Decimal('3')
```

### `modern_rpn.UnaryOperator`

| Member        | Token  | Description      |
| ------------- | ------ | ---------------- |
| `ABSOLUTE`    | `abs`  | Absolute value   |
| `SQUARE_ROOT` | `sqrt` | Square root      |
| `CEILING`     | `ceil` | Round up         |
| `FLOOR`       | `floor`| Round down       |

```python
from modern_rpn import UnaryOperator

UnaryOperator.SQUARE_ROOT.apply(Decimal("9"))  # Decimal('3')
```

Both enums subclass `str`, so you can serialize them directly (e.g., JSON) and
use them as dictionary keys without casting.

## Versioning

The package exposes `modern_rpn.__version__`, which mirrors the value declared
in `pyproject.toml`. This is also used in our GitHub Actions release workflow,
ensuring that PyPI artifacts, documentation, and changelog entries stay aligned.
