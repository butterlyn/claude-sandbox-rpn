---
icon: lucide/book-open
---

# Usage Guide

## Basic Usage

The main function is `solve_rpn`, which evaluates a Reverse Polish Notation expression:

```python
from rpn_calc import solve_rpn
from decimal import Decimal

# Simple addition
result = solve_rpn("3 5 +")
print(result)  # Decimal('8')
```

## Understanding RPN

In Reverse Polish Notation (also called postfix notation), operators come after their operands:

| Infix (Standard) | RPN |
|------------------|-----|
| 3 + 5 | 3 5 + |
| (3 + 4) × 2 | 3 4 + 2 * |
| 5 + ((1 + 2) × 4) − 3 | 5 1 2 + 4 * + 3 - |

## Operator Precedence

In this library, following the original python-rpn semantics, for an expression `a b op`:

- The operation is performed as `b op a`
- For example: `3 5 -` computes `5 - 3 = 2`

```python
# "a b -" computes b - a
result = solve_rpn("3 10 -")  # 10 - 3 = 7
print(result)  # Decimal('7')

# "a b /" computes b / a
result = solve_rpn("2 10 /")  # 10 / 2 = 5
print(result)  # Decimal('5')
```

## Working with Decimals

The library uses Python's `decimal.Decimal` for high-precision arithmetic:

```python
from decimal import Decimal

result = solve_rpn("3.14159 2 *")
print(result)  # Decimal('6.28318')

# Results are Decimal objects
assert isinstance(result, Decimal)
```

## Custom Decimal Context

You can provide a custom decimal context for precision control:

```python
from decimal import Context
import decimal

# Create a low-precision context
ctx = Context(prec=5)

result = solve_rpn("1 3 /", context=ctx)
print(result)  # Rounded to 5 digits
```

## Error Handling

The library raises `RPNError` for invalid expressions:

```python
from rpn_calc import solve_rpn, RPNError

try:
    solve_rpn("3 +")  # Missing operand
except RPNError as e:
    print(f"Error: {e}")  # "Too few arguments for operator '+'"

try:
    solve_rpn("3 3 3 +")  # Too many operands
except RPNError as e:
    print(f"Error: {e}")  # "No remaining operator(s) for numbers 3, 6"

try:
    solve_rpn("3 x +")  # Unknown identifier
except RPNError as e:
    print(f"Error: {e}")  # "Unknown identifier 'x'"
```

For mathematical errors, standard decimal exceptions are raised:

```python
import decimal

try:
    solve_rpn("0 5 /")  # Division by zero
except decimal.DivisionByZero:
    print("Cannot divide by zero!")

try:
    solve_rpn("-5 sqrt")  # Square root of negative
except decimal.InvalidOperation:
    print("Cannot take square root of negative number!")
```

## Operator Enums

The library provides string enums for operators:

```python
from rpn_calc import BinaryOperator, UnaryOperator

# Binary operators
print(BinaryOperator.ADD)   # "+"
print(BinaryOperator.SUB)   # "-"
print(BinaryOperator.MUL)   # "*"
print(BinaryOperator.DIV)   # "/"
print(BinaryOperator.MOD)   # "%"
print(BinaryOperator.POW)   # "**"
print(BinaryOperator.FLOORDIV)  # "//"

# Unary operators
print(UnaryOperator.ABS)    # "abs"
print(UnaryOperator.SQRT)   # "sqrt"
print(UnaryOperator.CEIL)   # "ceil"
print(UnaryOperator.FLOOR)  # "floor"
```

## Getting All Operators

```python
from rpn_calc import get_all_operators

operators = get_all_operators()
print(operators)  # frozenset({'+', '-', '*', '/', '%', '**', '//', 'abs', 'sqrt', 'ceil', 'floor'})
```
