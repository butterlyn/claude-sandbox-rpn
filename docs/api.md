---
icon: lucide/code
---

# API Reference

## Functions

### solve_rpn

```python
def solve_rpn(
    equation: str,
    context: Context | None = None,
) -> Decimal
```

Solve an arithmetic expression in Reverse Polish Notation.

**Parameters:**

- `equation` (str): The RPN expression to evaluate. Tokens should be separated by whitespace.
- `context` (Context, optional): A `decimal.Context` object to control precision and rounding. If not provided, uses a default context with maximum exponent limits.

**Returns:**

- `Decimal`: The result of evaluating the expression.

**Raises:**

- `RPNError`: If the expression is invalid (unknown identifier, too few arguments, leftover numbers, or empty expression)
- `decimal.DivisionByZero`: If division by zero is attempted
- `decimal.InvalidOperation`: If an invalid mathematical operation is attempted (e.g., sqrt of negative)
- `decimal.Overflow`: If a result exceeds the maximum representable value

**Example:**

```python
from rpn_calc import solve_rpn

result = solve_rpn("3 4 + 2 *")  # (4 + 3) * 2 = 14
print(result)  # Decimal('14')
```

---

### get_all_operators

```python
def get_all_operators() -> frozenset[str]
```

Get all supported operator symbols.

**Returns:**

- `frozenset[str]`: A frozen set of all operator symbols (both binary and unary).

**Example:**

```python
from rpn_calc import get_all_operators

ops = get_all_operators()
print(ops)  # frozenset({'+', '-', '*', '/', '%', '**', '//', 'abs', 'sqrt', 'ceil', 'floor'})
```

---

## Exceptions

### RPNError

```python
class RPNError(Exception):
    message: str
```

Exception raised for invalid RPN input or evaluation errors.

**Attributes:**

- `message` (str): A human-readable description of the error.

**Example:**

```python
from rpn_calc import RPNError

try:
    raise RPNError("Custom error message")
except RPNError as e:
    print(e.message)  # "Custom error message"
    print(str(e))     # "Custom error message"
```

---

## Enums

### BinaryOperator

```python
class BinaryOperator(StrEnum):
    ADD = "+"
    SUB = "-"
    MUL = "*"
    DIV = "/"
    MOD = "%"
    POW = "**"
    FLOORDIV = "//"
```

Binary operators that require two operands.

**Example:**

```python
from rpn_calc import BinaryOperator

# Can be used as strings
print(BinaryOperator.ADD)  # "+"
print(BinaryOperator.ADD == "+")  # True

# Access all values
for op in BinaryOperator:
    print(op)
```

---

### UnaryOperator

```python
class UnaryOperator(StrEnum):
    ABS = "abs"
    SQRT = "sqrt"
    CEIL = "ceil"
    FLOOR = "floor"
```

Unary operators that require one operand.

**Example:**

```python
from rpn_calc import UnaryOperator

# Can be used as strings
print(UnaryOperator.SQRT)  # "sqrt"
print(UnaryOperator.SQRT == "sqrt")  # True

# Access all values
for op in UnaryOperator:
    print(op)
```

---

## Module Attributes

### __version__

```python
__version__: str = "0.1.0"
```

The current version of the library.

```python
from rpn_calc import __version__
print(__version__)  # "0.1.0"
```
