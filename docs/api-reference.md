# API Reference

Complete API documentation for RPN Calc.

## Functions

### solve_rpn

```python
def solve_rpn(
    expression: str,
    context: decimal.Context | None = None,
) -> Decimal
```

Solve an arithmetic expression in Reverse Polish Notation.

**Parameters:**

- `expression` (str): The RPN expression to evaluate. Numbers and operators should be separated by whitespace.
- `context` (decimal.Context | None): The decimal context to use for arithmetic operations. If None, uses a context with maximum precision limits.

**Returns:**

- `Decimal`: The result of evaluating the expression.

**Raises:**

- `EmptyExpressionError`: If the expression is empty or contains only whitespace.
- `UnknownOperatorError`: If an unknown operator or identifier is encountered.
- `InsufficientOperandsError`: If an operator does not have enough operands.
- `ExcessOperandsError`: If there are unused operands after evaluation.
- `decimal.DivisionByZero`: If division by zero is attempted.
- `decimal.InvalidOperation`: If an invalid operation is attempted (e.g., sqrt of negative).
- `decimal.Overflow`: If a result exceeds the maximum representable value.

**Example:**

```python
from rpn_calc import solve_rpn

result = solve_rpn("3 4 + 2 *")
print(result)  # Decimal('14')
```

---

### validate_expression

```python
def validate_expression(expression: str) -> tuple[bool, str | None]
```

Validate an RPN expression without evaluating it.

**Parameters:**

- `expression` (str): The RPN expression to validate.

**Returns:**

- `tuple[bool, str | None]`: A tuple of (is_valid, error_message). If valid, error_message is None.

**Example:**

```python
from rpn_calc import validate_expression

is_valid, error = validate_expression("3 4 +")
print(is_valid)  # True
print(error)     # None

is_valid, error = validate_expression("3 foo +")
print(is_valid)  # False
print(error)     # "Unknown identifier 'foo'"
```

---

### get_supported_operators

```python
def get_supported_operators() -> tuple[Sequence[str], Sequence[str]]
```

Get lists of all supported operators.

**Returns:**

- `tuple[Sequence[str], Sequence[str]]`: A tuple of (binary_operators, unary_operators).

**Example:**

```python
from rpn_calc import get_supported_operators

binary, unary = get_supported_operators()
print(binary)  # ('+', '-', '*', '/', '%', '//', '**')
print(unary)   # ('abs', 'sqrt', 'ceil', 'floor')
```

---

## Exceptions

### RPNError

```python
class RPNError(Exception)
```

Base exception for all RPN-related errors.

**Attributes:**

- `message` (str): The error message.

**Example:**

```python
from rpn_calc import solve_rpn, RPNError

try:
    solve_rpn("invalid expression")
except RPNError as e:
    print(e.message)
```

---

### EmptyExpressionError

```python
class EmptyExpressionError(RPNError)
```

Raised when an empty expression is provided.

---

### UnknownOperatorError

```python
class UnknownOperatorError(RPNError)
```

Raised when an unknown operator or identifier is encountered.

**Attributes:**

- `identifier` (str): The unknown identifier.

---

### InsufficientOperandsError

```python
class InsufficientOperandsError(RPNError)
```

Raised when an operator has insufficient operands.

**Attributes:**

- `operator` (str): The operator that required more operands.
- `required` (int): The number of operands required.
- `available` (int): The number of operands available.

---

### ExcessOperandsError

```python
class ExcessOperandsError(RPNError)
```

Raised when there are excess operands after evaluation.

**Attributes:**

- `remaining` (list[str]): The remaining operands as strings.

---

## Enums

### BinaryOperator

```python
class BinaryOperator(StrEnum)
```

Enumeration of supported binary operators.

**Members:**

| Member         | Value  | Description        |
|----------------|--------|--------------------|
| `ADD`          | `"+"`  | Addition           |
| `SUBTRACT`     | `"-"`  | Subtraction        |
| `MULTIPLY`     | `"*"`  | Multiplication     |
| `DIVIDE`       | `"/"`  | True Division      |
| `MODULO`       | `"%"`  | Modulo             |
| `FLOOR_DIVIDE` | `"//"` | Floor Division     |
| `POWER`        | `"**"` | Exponentiation     |

**Example:**

```python
from rpn_calc import BinaryOperator

print(BinaryOperator.ADD)  # "+"
print(BinaryOperator.ADD.value)  # "+"
```

---

### UnaryOperator

```python
class UnaryOperator(StrEnum)
```

Enumeration of supported unary operators.

**Members:**

| Member  | Value     | Description     |
|---------|-----------|-----------------|
| `ABS`   | `"abs"`   | Absolute Value  |
| `SQRT`  | `"sqrt"`  | Square Root     |
| `CEIL`  | `"ceil"`  | Ceiling         |
| `FLOOR` | `"floor"` | Floor           |

**Example:**

```python
from rpn_calc import UnaryOperator

print(UnaryOperator.SQRT)  # "sqrt"
```

---

## Module Constants

### __version__

```python
__version__: str
```

The current version of the library.

**Example:**

```python
import rpn_calc

print(rpn_calc.__version__)  # "1.0.0"
```
