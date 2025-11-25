# Getting Started

This guide will help you get started with RPN Calc.

## Installation

### Using pip

```bash
pip install rpn-calc
```

### Using uv

```bash
uv add rpn-calc
```

### From Source

```bash
git clone https://github.com/example/rpn-calc.git
cd rpn-calc
uv sync --all-extras
```

## Requirements

- Python 3.10 or higher (up to 3.14)
- No external dependencies for the core library

## Your First Calculation

### Basic Expression

```python
from rpn_calc import solve_rpn

# Evaluate a simple RPN expression
result = solve_rpn("3 4 +")
print(result)  # Decimal('7')
```

### Understanding RPN

Reverse Polish Notation (RPN), also known as postfix notation, places operators
after their operands. For example:

| Infix (Standard) | RPN (Postfix)    | Result |
|------------------|------------------|--------|
| `3 + 4`          | `3 4 +`          | `7`    |
| `(3 + 4) * 2`    | `3 4 + 2 *`      | `14`   |
| `3 + 4 * 2`      | `3 4 2 * +`      | `11`   |

### Working with Decimals

The library uses Python's `Decimal` type for precise arithmetic:

```python
from rpn_calc import solve_rpn

# Precise decimal arithmetic
result = solve_rpn("0.1 0.2 +")
print(result)  # Decimal('0.3') - exact, unlike float arithmetic
```

### Error Handling

Always handle potential errors when evaluating expressions:

```python
from rpn_calc import solve_rpn, RPNError

try:
    result = solve_rpn("3 4 +")
    print(f"Result: {result}")
except RPNError as e:
    print(f"Error: {e}")
```

## Validating Expressions

Before evaluation, you can validate expressions:

```python
from rpn_calc import validate_expression

# Check if an expression is valid
is_valid, error = validate_expression("3 4 +")
if is_valid:
    print("Expression is valid!")
else:
    print(f"Invalid: {error}")
```

## Using Operator Enums

The library provides enums for type-safe operator references:

```python
from rpn_calc import BinaryOperator, UnaryOperator

# Reference operators by enum
print(BinaryOperator.ADD)      # "+"
print(UnaryOperator.SQRT)      # "sqrt"
```

## Custom Decimal Context

For specific precision requirements, provide a custom decimal context:

```python
import decimal
from rpn_calc import solve_rpn

# Create a custom context with specific precision
ctx = decimal.Context(prec=10)

result = solve_rpn("1 3 /", context=ctx)
print(result)  # Limited precision result
```

## Next Steps

- Check out the [API Reference](api-reference.md) for detailed documentation
- See [Examples](examples.md) for more usage patterns
- Review the [Changelog](changelog.md) for version history
