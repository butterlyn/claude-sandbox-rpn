# API Reference

## solve_rpn

```python
def solve_rpn(
    equation: str,
    context: Context | None = None,
) -> Decimal
```

Solve an arithmetic problem in Reverse Polish Notation.

This function evaluates an expression written in Reverse Polish Notation (RPN), where operators follow their operands. For example, "3 4 +" evaluates to 7.

### Parameters

- **equation** (`str`): The RPN expression to evaluate. Numbers and operators should be separated by whitespace.
- **context** (`decimal.Context | None`, optional): The decimal context to use for calculations. Defaults to `decimal.DefaultContext` if None.

### Returns

- **Decimal**: The result of evaluating the RPN expression.

### Raises

- **RPNError**: If the expression is malformed, contains unknown operators, has too few arguments for an operator, or has leftover operands.

### Examples

```python
from rpn_calc import solve_rpn

# Basic addition
solve_rpn("3 4 +")
# Decimal('7')

# Complex expression
solve_rpn("15 7 1 1 + - / 3 * 2 1 1 + + -")
# Decimal('5')

# Square root
solve_rpn("16 sqrt")
# Decimal('4')

# Custom precision
from decimal import Context
context = Context(prec=2)
solve_rpn("1 3 /", context=context)
# Decimal('0.33')
```

### Supported Operators

**Binary Operators:**
- `+`: Addition
- `-`: Subtraction
- `*`: Multiplication
- `/`: Division
- `%`: Modulo
- `**`: Exponentiation
- `//`: Floor division

**Unary Operators:**
- `abs`: Absolute value
- `sqrt`: Square root
- `ceil`: Ceiling
- `floor`: Floor

### Notes

The function uses Python's Decimal type for arbitrary precision arithmetic. This ensures accurate calculations with floating-point numbers.

## RPNError

```python
class RPNError(Exception)
```

Exception for bad RPN input.

### Parameters

- **message** (`str`): The error message describing what went wrong.

### Attributes

- **message** (`str`): The error message.

### Examples

```python
from rpn_calc import RPNError

try:
    solve_rpn("5 +")
except RPNError as e:
    print(e.message)  # "Too few arguments for operator '+'"
```

### Common Error Messages

- `"Empty expression"`: The input string is empty or contains only whitespace
- `"Too few arguments for operator 'X'"`: Not enough operands on the stack for operator X
- `"Unknown identifier 'X'"`: Token X is not a valid number or operator
- `"No remaining operator(s) for numbers X, Y, ..."`: Extra operands left after evaluation
- `"Division by zero"`: Attempted to divide by zero
- `"Invalid operation: ..."`: An invalid mathematical operation was attempted (e.g., sqrt of negative number)

## Type Aliases and Constants

### BinaryOperator

```python
class BinaryOperator(StrEnum)
```

String enum of binary operators:
- `ADD = "+"`
- `SUBTRACT = "-"`
- `MULTIPLY = "*"`
- `DIVIDE = "/"`
- `MODULO = "%"`
- `POWER = "**"`
- `FLOOR_DIVIDE = "//"`

### UnaryOperator

```python
class UnaryOperator(StrEnum)
```

String enum of unary operators:
- `ABS = "abs"`
- `SQRT = "sqrt"`
- `CEIL = "ceil"`
- `FLOOR = "floor"`
