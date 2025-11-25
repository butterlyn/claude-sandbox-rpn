# Getting Started

## Installation

Install RPN Calc using pip:

```bash
pip install rpn-calc
```

Or using uv:

```bash
uv add rpn-calc
```

## Basic Usage

The main function you'll use is `solve_rpn()`:

```python
from rpn_calc import solve_rpn
from decimal import Decimal

result = solve_rpn("2 3 +")
print(result)  # Decimal('5')
```

## Understanding RPN

In RPN, you write the operands first, then the operator:

| Infix Notation | RPN Notation | Result |
|----------------|--------------|--------|
| `2 + 3`        | `2 3 +`      | 5      |
| `5 - 3`        | `5 3 -`      | 2      |
| `4 * 5`        | `4 5 *`      | 20     |
| `10 / 2`       | `10 2 /`     | 5      |

For more complex expressions, RPN uses a stack:

| Infix Notation | RPN Notation | Explanation |
|----------------|--------------|-------------|
| `(2 + 3) * 4`  | `2 3 + 4 *`  | Add 2 and 3 first, then multiply by 4 |
| `2 + 3 * 4`    | `2 3 4 * +`  | Multiply 3 and 4 first, then add 2 |

## Working with Decimals

RPN Calc uses Python's `Decimal` type for accurate arithmetic:

```python
from rpn_calc import solve_rpn

result = solve_rpn("1.5 2.5 +")
print(result)  # Decimal('4.0')

# Works with leading decimal points
result = solve_rpn(".5 .5 +")
print(result)  # Decimal('1.0')
```

## Custom Precision

You can control precision using a custom decimal context:

```python
from rpn_calc import solve_rpn
from decimal import Context

# Use 2 decimal places
context = Context(prec=2)
result = solve_rpn("1 3 /", context=context)
print(result)  # Decimal('0.33')
```

## Error Handling

RPN Calc raises `RPNError` for invalid expressions:

```python
from rpn_calc import solve_rpn, RPNError

try:
    # Too few arguments for operator
    solve_rpn("5 +")
except RPNError as e:
    print(e.message)  # "Too few arguments for operator '+'"

try:
    # Unknown operator
    solve_rpn("5 3 unknown")
except RPNError as e:
    print(e.message)  # "Unknown identifier 'unknown'"

try:
    # Too many operands
    solve_rpn("5 3 2 +")
except RPNError as e:
    print(e.message)  # "No remaining operator(s) for numbers 5, 3"
```

## Next Steps

- Check out the [API Reference](api.md) for detailed documentation
- See [Examples](examples.md) for more usage examples
