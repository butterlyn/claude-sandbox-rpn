---
icon: lucide/play
---

# Usage

Use Modern RPN the same way you would consume the legacy `rpn` module, with
better ergonomics and type hints.

## Installation

```bash
uv add modern-rpn
# or
pip install modern-rpn
```

The package name is `modern-rpn`, but the import path remains `rpn` for
backwards compatibility.

## Evaluating expressions

```python
from decimal import Decimal
from rpn import solve_rpn

expression = "4 5 + 6 *"
result: Decimal = solve_rpn(expression)
print(result)  # 54
```

Tokens are separated by whitespace. Binary operators consume the previous two
values on the stack while unary operators consume only the top-most value.

## Decimal contexts

You can pass a custom `decimal.Context` whenever you need precise control over
precision, rounding, or traps:

```python
import decimal
from rpn import solve_rpn

ctx = decimal.Context(prec=4, traps=decimal.getcontext().traps.copy())
result = solve_rpn("10 3 /", context=ctx)
print(result)  # Decimal('3.333')
```

If no context is supplied, the currently active global context is used.

## Error handling

```python
from rpn import RPNError, solve_rpn

try:
    solve_rpn("3 +")
except RPNError as exc:
    print(exc)  # Too few arguments for operator '+'
```

`decimal`-level exceptions (`DivisionByZero`, `InvalidOperation`, etc.) are not
wrapped so that callers can make precise decisions about numeric handling.

## Operator metadata

The module exposes `binary_ops` and `unary_ops` dictionaries along with
string-based enums:

```python
from rpn import BinaryOperatorSymbol, binary_ops

for symbol in BinaryOperatorSymbol:
    print(symbol.value, "=>", binary_ops[symbol.value])
```

These exports make it trivial to discover the supported operator set or to
extend the evaluator with custom logic in downstream projects.
