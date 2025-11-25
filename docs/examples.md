# Examples

Practical examples demonstrating various uses of RPN Calc.

## Basic Arithmetic

### Simple Operations

```python
from rpn_calc import solve_rpn

# Addition
print(solve_rpn("5 3 +"))    # Decimal('8')

# Subtraction
print(solve_rpn("10 4 -"))   # Decimal('6')

# Multiplication
print(solve_rpn("6 7 *"))    # Decimal('42')

# Division
print(solve_rpn("20 4 /"))   # Decimal('5')
```

### Chained Operations

```python
from rpn_calc import solve_rpn

# (3 + 4) * 2 = 14
print(solve_rpn("3 4 + 2 *"))  # Decimal('14')

# 3 + (4 * 2) = 11
print(solve_rpn("3 4 2 * +"))  # Decimal('11')

# ((10 - 2) / 4) + 1 = 3
print(solve_rpn("10 2 - 4 / 1 +"))  # Decimal('3')
```

## Working with Negative Numbers

```python
from rpn_calc import solve_rpn

# Negative operands
print(solve_rpn("-5 3 +"))     # Decimal('-2')
print(solve_rpn("-5 -3 +"))    # Decimal('-8')
print(solve_rpn("-5 -3 *"))    # Decimal('15')
```

## Decimal Precision

```python
from rpn_calc import solve_rpn

# Precise decimal arithmetic (no floating-point errors)
print(solve_rpn("0.1 0.2 +"))  # Decimal('0.3')
print(solve_rpn("1 3 /"))      # Full precision division

# Decimal numbers in expressions
print(solve_rpn("3.14159 2 *"))  # Decimal('6.28318')
```

## Unary Operators

### Absolute Value

```python
from rpn_calc import solve_rpn

print(solve_rpn("-5 abs"))     # Decimal('5')
print(solve_rpn("5 abs"))      # Decimal('5')
print(solve_rpn("-3.14 abs"))  # Decimal('3.14')
```

### Square Root

```python
from rpn_calc import solve_rpn

print(solve_rpn("16 sqrt"))    # Decimal('4')
print(solve_rpn("2 sqrt"))     # Decimal('1.414...')
print(solve_rpn("100 sqrt"))   # Decimal('10')
```

### Ceiling and Floor

```python
from rpn_calc import solve_rpn

# Ceiling - round up
print(solve_rpn("3.2 ceil"))   # Decimal('4')
print(solve_rpn("-3.2 ceil"))  # Decimal('-3')

# Floor - round down
print(solve_rpn("3.8 floor"))  # Decimal('3')
print(solve_rpn("-3.8 floor")) # Decimal('-4')
```

## Complex Expressions

### Combined Operations

```python
from rpn_calc import solve_rpn

# Example expression (note: original python-rpn README had typo showing 3.6)
# Correct calculation: 3.4 + abs(-3) - sqrt(100) = 3.4 + 3 - 10 = -3.6
result = solve_rpn("3.4 -3 abs + 100 sqrt -")
print(result)  # Decimal('-3.6')
```

### Exponentiation

```python
from rpn_calc import solve_rpn

# Powers
print(solve_rpn("2 10 **"))    # Decimal('1024')
print(solve_rpn("10 0 **"))    # Decimal('1')
print(solve_rpn("4 0.5 **"))   # Decimal('2') - square root via power
```

## Error Handling

### Catching Specific Errors

```python
from rpn_calc import (
    solve_rpn,
    RPNError,
    EmptyExpressionError,
    UnknownOperatorError,
    InsufficientOperandsError,
    ExcessOperandsError,
)
import decimal

def safe_evaluate(expression: str) -> str:
    """Safely evaluate an RPN expression with detailed error handling."""
    try:
        result = solve_rpn(expression)
        return f"Result: {result}"
    except EmptyExpressionError:
        return "Error: Expression cannot be empty"
    except UnknownOperatorError as e:
        return f"Error: Unknown operator '{e.identifier}'"
    except InsufficientOperandsError as e:
        return f"Error: Operator '{e.operator}' needs {e.required} operands, but only {e.available} available"
    except ExcessOperandsError as e:
        return f"Error: Extra numbers left over: {', '.join(e.remaining)}"
    except decimal.DivisionByZero:
        return "Error: Division by zero"
    except decimal.InvalidOperation:
        return "Error: Invalid mathematical operation"
    except decimal.Overflow:
        return "Error: Result too large"

# Usage examples
print(safe_evaluate("3 4 +"))      # Result: 7
print(safe_evaluate(""))           # Error: Expression cannot be empty
print(safe_evaluate("3 foo +"))    # Error: Unknown operator 'foo'
print(safe_evaluate("3 +"))        # Error: Operator '+' needs 2 operands...
print(safe_evaluate("1 2 3 +"))    # Error: Extra numbers left over: 1, 5
print(safe_evaluate("5 0 /"))      # Error: Division by zero
print(safe_evaluate("-5 sqrt"))    # Error: Invalid mathematical operation
```

## Expression Validation

```python
from rpn_calc import validate_expression, solve_rpn

def evaluate_if_valid(expression: str) -> str:
    """Validate and evaluate an expression."""
    is_valid, error = validate_expression(expression)
    
    if not is_valid:
        return f"Invalid expression: {error}"
    
    try:
        result = solve_rpn(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Evaluation error: {e}"

# Examples
print(evaluate_if_valid("3 4 +"))      # Result: 7
print(evaluate_if_valid("3 foo +"))    # Invalid expression: Unknown identifier 'foo'
```

## Listing Supported Operators

```python
from rpn_calc import get_supported_operators

binary_ops, unary_ops = get_supported_operators()

print("Binary operators:")
for op in binary_ops:
    print(f"  {op}")

print("\nUnary operators:")
for op in unary_ops:
    print(f"  {op}")
```

## Using Operator Enums

```python
from rpn_calc import BinaryOperator, UnaryOperator

# Build expressions programmatically
def build_expression(a: str, b: str, op: BinaryOperator) -> str:
    return f"{a} {b} {op}"

expr = build_expression("10", "5", BinaryOperator.DIVIDE)
print(f"Expression: {expr}")  # "10 5 /"

# Check if a string is a valid operator
def is_binary(s: str) -> bool:
    return s in [op.value for op in BinaryOperator]

print(is_binary("+"))      # True
print(is_binary("sqrt"))   # False
```

## Custom Decimal Context

```python
import decimal
from rpn_calc import solve_rpn

# High precision context
high_prec = decimal.Context(prec=50)
result = solve_rpn("1 7 /", context=high_prec)
print(result)  # Many decimal places

# Limited precision context
low_prec = decimal.Context(prec=5)
result = solve_rpn("1 3 /", context=low_prec)
print(result)  # Fewer decimal places
```

## Building a Simple Calculator

```python
from rpn_calc import solve_rpn, RPNError

def calculator():
    """Simple interactive RPN calculator."""
    print("RPN Calculator")
    print("Enter expressions in Reverse Polish Notation")
    print("Type 'quit' to exit\n")
    
    while True:
        try:
            expression = input("rpn> ")
            if expression.lower() == 'quit':
                break
            
            result = solve_rpn(expression)
            print(f"= {result}\n")
            
        except RPNError as e:
            print(f"Error: {e}\n")
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break

# Uncomment to run:
# calculator()
```
