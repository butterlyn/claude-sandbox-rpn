# API Reference

## Functions

### `solve_rpn`

```python
def solve_rpn(
    equation: str,
    context: Context | None = None,
) -> Decimal
```

Solve an arithmetic problem in Reverse Polish Notation.

**Parameters:**

- `equation` (str): Space-separated RPN expression containing numbers and operators
- `context` (Context | None): Optional decimal context. Defaults to `decimal.DefaultContext`

**Returns:**

- `Decimal`: The result of evaluating the RPN expression

**Raises:**

- `RPNError`: If the expression is invalid
- `decimal.DivisionByZero`: If division by zero occurs
- `decimal.InvalidOperation`: If an invalid operation is attempted
- `decimal.Overflow`: If the result exceeds the maximum representable value

**Example:**

```python
from rpn import solve_rpn
from decimal import Decimal

result = solve_rpn("3 5 +")
assert result == Decimal("8")
```

## Classes

### `RPNError`

Exception raised for bad RPN input.

**Attributes:**

- `message` (str): Error message describing what went wrong

**Example:**

```python
from rpn import RPNError, solve_rpn

try:
    solve_rpn("3 +")
except RPNError as e:
    print(e.message)  # "Too few arguments for operator '+'"
```

## Enums

### `BinaryOperator`

Binary operators supported by the RPN calculator.

- `ADD = "+"`
- `SUBTRACT = "-"`
- `MULTIPLY = "*"`
- `DIVIDE = "/"`
- `MODULO = "%"`
- `POWER = "**"`
- `FLOOR_DIVIDE = "//"`

### `UnaryOperator`

Unary operators supported by the RPN calculator.

- `ABS = "abs"`
- `SQRT = "sqrt"`
- `CEIL = "ceil"`
- `FLOOR = "floor"`
