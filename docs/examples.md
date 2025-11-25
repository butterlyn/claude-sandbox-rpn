# Examples

## Basic Arithmetic

```python
from rpn import solve_rpn

# Addition
solve_rpn("3 5 +")  # 8

# Subtraction
solve_rpn("10 5 -")  # 5

# Multiplication
solve_rpn("4 3 *")  # 12

# Division
solve_rpn("10 2 /")  # 5
```

## Complex Expressions

```python
from rpn import solve_rpn

# Multiple operations
solve_rpn("5 3 + 2 *")  # 16

# With unary operators
solve_rpn("3 -4 abs + 7 *")  # 49

# Nested operations
solve_rpn("2 3 + 4 * 5 -")  # 15
```

## Using Custom Decimal Context

```python
from rpn import solve_rpn
import decimal

# Create custom context
context = decimal.Context(prec=5, rounding=decimal.ROUND_HALF_UP)

# Use custom context
result = solve_rpn("3.14159 2.71828 +", context=context)
```

## Error Handling

```python
from rpn import RPNError, solve_rpn
import decimal

# Too few operands
try:
    solve_rpn("3 +")
except RPNError as e:
    print(f"Error: {e}")

# Division by zero
try:
    solve_rpn("0 5 /")
except decimal.DivisionByZero:
    print("Cannot divide by zero")

# Invalid operation
try:
    solve_rpn("-5 sqrt")
except decimal.InvalidOperation:
    print("Cannot take square root of negative number")
```
