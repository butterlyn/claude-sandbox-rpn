# API Reference

RPN Experimental provides a clean, type-safe API for evaluating Reverse Polish Notation expressions.

## Overview

The library exposes the following main components:

### Functions

- [`solve_rpn`](solver.md#solve_rpn) - Main function to evaluate RPN expressions
- [`solve_rpn_safe`](solver.md#solve_rpn_safe) - Safe variant that returns errors instead of raising
- [`validate_expression`](solver.md#validate_expression) - Validate expressions without evaluating

### Classes

- [`RPNError`](exceptions.md#rpnerror) - Exception for RPN input errors
- [`BinaryOperator`](operators.md#binaryoperator) - Enum of binary operators
- [`UnaryOperator`](operators.md#unaryoperator) - Enum of unary operators

## Quick Reference

### Basic Usage

```python
from rpn_experimental import solve_rpn, RPNError

# Evaluate an expression
result = solve_rpn("3 5 +")  # Decimal('8')

# Handle errors
try:
    solve_rpn("invalid expression")
except RPNError as e:
    print(f"Error: {e}")
```

### Using Operators

```python
from rpn_experimental import BinaryOperator, UnaryOperator
from decimal import Decimal

# Binary operators
add = BinaryOperator.ADD
result = add.apply(Decimal("3"), Decimal("5"))  # 8

# Unary operators
abs_op = UnaryOperator.ABS
result = abs_op.apply(Decimal("-5"))  # 5
```

### Available Operators

#### Binary Operators

| Operator | Symbol | Description |
|----------|--------|-------------|
| `ADD`    | `+`    | Addition |
| `SUB`    | `-`    | Subtraction |
| `MUL`    | `*`    | Multiplication |
| `DIV`    | `/`    | True division |
| `MOD`    | `%`    | Modulo |
| `FLOORDIV` | `//` | Floor division |
| `POW`    | `**`   | Exponentiation |

#### Unary Operators

| Operator | Symbol | Description |
|----------|--------|-------------|
| `ABS`    | `abs`  | Absolute value |
| `SQRT`   | `sqrt` | Square root |
| `CEIL`   | `ceil` | Ceiling |
| `FLOOR`  | `floor`| Floor |
