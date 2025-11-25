# Quick Start

This guide will get you started with RPN Experimental in just a few minutes.

## What is RPN?

Reverse Polish Notation (RPN), also known as postfix notation, is a mathematical notation in which operators follow their operands. For example:

| Infix (normal) | RPN         |
|----------------|-------------|
| `3 + 5`        | `3 5 +`     |
| `(3 + 4) * 5`  | `3 4 + 5 *` |
| `10 - 3 - 2`   | `10 3 - 2 -`|

## Basic Usage

### Simple Calculations

```python
from rpn_experimental import solve_rpn

# Addition: 3 + 5 = 8
result = solve_rpn("3 5 +")
print(result)  # Decimal('8')

# Subtraction: 10 - 3 = 7 (note: first operand - second)
result = solve_rpn("3 10 -")
print(result)  # Decimal('7')

# Multiplication: 4 * 5 = 20
result = solve_rpn("4 5 *")
print(result)  # Decimal('20')

# Division: 15 / 3 = 5
result = solve_rpn("3 15 /")
print(result)  # Decimal('5')
```

### Binary Operators

RPN Experimental supports the following binary operators:

| Operator | Description      | Example         | Result |
|----------|------------------|-----------------|--------|
| `+`      | Addition         | `3 5 +`         | 8      |
| `-`      | Subtraction      | `3 5 -`         | 2      |
| `*`      | Multiplication   | `3 5 *`         | 15     |
| `/`      | True division    | `2 5 /`         | 2.5    |
| `%`      | Modulo           | `3 5 %`         | 2      |
| `//`     | Floor division   | `3 5 //`        | 1      |
| `**`     | Exponentiation   | `2 3 **`        | 9      |

### Unary Operators

RPN Experimental also supports unary operators:

| Operator | Description    | Example      | Result |
|----------|----------------|--------------|--------|
| `abs`    | Absolute value | `-5 abs`     | 5      |
| `sqrt`   | Square root    | `9 sqrt`     | 3      |
| `ceil`   | Ceiling        | `3.4 ceil`   | 4      |
| `floor`  | Floor          | `3.4 floor`  | 3      |

### Complex Expressions

You can combine multiple operators for complex calculations:

```python
from rpn_experimental import solve_rpn

# Calculate (3 + 4) * 5 = 35
result = solve_rpn("3 4 + 5 *")
print(result)  # Decimal('35')

# More complex: 3.4 + |-3| - sqrt(100) = 3.6
result = solve_rpn("3.4 -3 abs + 100 sqrt -")
print(result)  # Decimal('3.6')
```

### Decimal Numbers

RPN Experimental uses Python's `Decimal` type for precise calculations:

```python
from rpn_experimental import solve_rpn

# Decimal arithmetic
result = solve_rpn("3.4 2.2 +")
print(result)  # Decimal('5.6')

# Numbers without leading zero
result = solve_rpn(".5 .5 +")
print(result)  # Decimal('1')

# Negative decimals
result = solve_rpn("-0.5 abs")
print(result)  # Decimal('0.5')
```

## Error Handling

RPN Experimental provides detailed error messages for invalid expressions:

```python
from rpn_experimental import solve_rpn, RPNError
import decimal

# Unknown operator
try:
    solve_rpn("3 5 @")
except RPNError as e:
    print(e)  # "Unknown identifier '@'"

# Too few arguments
try:
    solve_rpn("3 +")
except RPNError as e:
    print(e)  # "Too few arguments for operator '+'"

# Too many operands (missing operators)
try:
    solve_rpn("3 5 6")
except RPNError as e:
    print(e)  # "No remaining operator(s) for numbers 3, 5, 6"

# Decimal exceptions are passed through
try:
    solve_rpn("-5 sqrt")
except decimal.InvalidOperation:
    print("Cannot take square root of negative number")
```

## Expression Validation

You can validate expressions without evaluating them:

```python
from rpn_experimental.solver import validate_expression

# Valid expression
is_valid, error = validate_expression("3 5 +")
print(is_valid)  # True
print(error)     # None

# Invalid expression
is_valid, error = validate_expression("3 +")
print(is_valid)  # False
print(error)     # "Too few arguments for operator '+'"
```

## Safe Evaluation

For batch processing, use `solve_rpn_safe` to catch errors as return values:

```python
from rpn_experimental.solver import solve_rpn_safe
from rpn_experimental import RPNError
from decimal import Decimal

# Success case
result = solve_rpn_safe("3 5 +")
if isinstance(result, Decimal):
    print(f"Result: {result}")

# Error case
result = solve_rpn_safe("3 +")
if isinstance(result, RPNError):
    print(f"Error: {result}")
```

## Next Steps

- Learn about the [API Reference](../api/index.md)
- Check out the [Changelog](../changelog.md) for new features
- Read the [Contributor Guide](../contributing/guide.md) to contribute
