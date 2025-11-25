# Examples

## Basic Arithmetic

### Addition

```python
from rpn_calc import solve_rpn

result = solve_rpn("2 3 +")
print(result)  # Decimal('5')

# Multiple additions
result = solve_rpn("1 2 + 3 + 4 +")
print(result)  # Decimal('10')
```

### Subtraction

```python
result = solve_rpn("10 3 -")
print(result)  # Decimal('7')

result = solve_rpn("5 3 -")
print(result)  # Decimal('2')
```

### Multiplication

```python
result = solve_rpn("4 5 *")
print(result)  # Decimal('20')

result = solve_rpn("2 3 * 4 *")
print(result)  # Decimal('24')
```

### Division

```python
result = solve_rpn("20 4 /")
print(result)  # Decimal('5')

result = solve_rpn("10 2 /")
print(result)  # Decimal('5')
```

## Advanced Operations

### Exponentiation

```python
result = solve_rpn("2 8 **")
print(result)  # Decimal('256')

result = solve_rpn("10 3 **")
print(result)  # Decimal('1000')
```

### Modulo

```python
result = solve_rpn("10 3 %")
print(result)  # Decimal('1')

result = solve_rpn("17 5 %")
print(result)  # Decimal('2')
```

### Floor Division

```python
result = solve_rpn("10 3 //")
print(result)  # Decimal('3')

result = solve_rpn("17 5 //")
print(result)  # Decimal('3')
```

## Unary Operations

### Absolute Value

```python
result = solve_rpn("-5 abs")
print(result)  # Decimal('5')

result = solve_rpn("5 abs")
print(result)  # Decimal('5')
```

### Square Root

```python
result = solve_rpn("16 sqrt")
print(result)  # Decimal('4')

result = solve_rpn("2 sqrt")
print(result)  # Decimal('1.414213562373095048801688724')
```

### Ceiling and Floor

```python
result = solve_rpn("3.2 ceil")
print(result)  # Decimal('4')

result = solve_rpn("3.8 floor")
print(result)  # Decimal('3')
```

## Complex Expressions

### Convert Infix to RPN

Here are some examples of converting standard (infix) notation to RPN:

```python
# Infix: (3 + 4) * 5
# RPN: 3 4 + 5 *
result = solve_rpn("3 4 + 5 *")
print(result)  # Decimal('35')

# Infix: 3 + 4 * 5
# RPN: 3 4 5 * +
result = solve_rpn("3 4 5 * +")
print(result)  # Decimal('23')

# Infix: (3 + 4) * (5 - 2)
# RPN: 3 4 + 5 2 - *
result = solve_rpn("3 4 + 5 2 - *")
print(result)  # Decimal('21')

# Infix: ((15 / (7 - (1 + 1))) * 3) - (2 + (1 + 1))
# RPN: 15 7 1 1 + - / 3 * 2 1 1 + + -
result = solve_rpn("15 7 1 1 + - / 3 * 2 1 1 + + -")
print(result)  # Decimal('5')
```

### Real-World Examples

#### Calculate Compound Interest

```python
from rpn_calc import solve_rpn
from decimal import Decimal

principal = "1000"  # $1000
rate = "0.05"       # 5% annual rate
time = "3"          # 3 years

# Formula: principal * (1 + rate) ** time
# RPN: 1000 1 0.05 + 3 ** *
expression = f"{principal} 1 {rate} + {time} ** *"
result = solve_rpn(expression)
print(f"Final amount: ${result}")  # $1157.625
```

#### Distance Between Two Points

```python
# Distance = sqrt((x2-x1)² + (y2-y1)²)
# Points: (3, 4) and (6, 8)

x1, y1 = "3", "4"
x2, y2 = "6", "8"

# RPN: x2 x1 - 2 ** y2 y1 - 2 ** + sqrt
expression = f"{x2} {x1} - 2 ** {y2} {y1} - 2 ** + sqrt"
result = solve_rpn(expression)
print(f"Distance: {result}")  # Decimal('5')
```

#### Body Mass Index (BMI)

```python
# BMI = weight (kg) / height (m)²

weight = "70"    # 70 kg
height = "1.75"  # 1.75 m

# RPN: 70 1.75 2 ** /
expression = f"{weight} {height} 2 ** /"
result = solve_rpn(expression)
print(f"BMI: {result}")  # Decimal('22.857...')
```

## Working with Precision

### Financial Calculations

```python
from rpn_calc import solve_rpn
from decimal import Context

# Use 2 decimal places for currency
context = Context(prec=2)

# Calculate tax: $19.99 * 1.08
result = solve_rpn("19.99 1.08 *", context=context)
print(f"Total: ${result}")  # Decimal('22')

# More precision for better accuracy
context = Context(prec=4)
result = solve_rpn("19.99 1.08 *", context=context)
print(f"Total: ${result}")  # Decimal('21.59')
```

### Scientific Calculations

```python
from decimal import Context, getcontext

# High precision for scientific work
getcontext().prec = 50

result = solve_rpn("2 sqrt")
print(result)
# Decimal('1.4142135623730950488016887242096980785696718753769')
```

## Error Handling

### Graceful Error Recovery

```python
from rpn_calc import solve_rpn, RPNError

def safe_solve(expression: str) -> str:
    """Safely evaluate an RPN expression."""
    try:
        result = solve_rpn(expression)
        return str(result)
    except RPNError as e:
        return f"Error: {e.message}"

print(safe_solve("3 4 +"))        # "7"
print(safe_solve("5 +"))          # "Error: Too few arguments..."
print(safe_solve("3 4 unknown"))  # "Error: Unknown identifier..."
```

### Validating User Input

```python
from rpn_calc import solve_rpn, RPNError

def validate_and_solve(expression: str) -> tuple[bool, str]:
    """
    Validate and solve an RPN expression.
    
    Returns:
        (success, result_or_error)
    """
    if not expression or expression.isspace():
        return False, "Empty expression provided"
    
    try:
        result = solve_rpn(expression)
        return True, str(result)
    except RPNError as e:
        return False, e.message

# Example usage
expressions = ["3 4 +", "5 +", "", "10 2 /"]
for expr in expressions:
    success, result = validate_and_solve(expr)
    status = "✓" if success else "✗"
    print(f"{status} '{expr}': {result}")
```
