---
icon: lucide/book-open
---

# Usage guide

This page expands on real-world scenarios you are likely to encounter when
working with RPN expressions.

## Evaluate expressions

```python
from modern_rpn import solve_rpn

solve_rpn("3 4 +")        # Decimal('7')
solve_rpn("3 4 + 2 *")    # Decimal('14')
solve_rpn("3 4 2 * +")    # Decimal('11')
solve_rpn("3 4 2 * + 1 -")  # Decimal('10')
```

Tokens are separated by whitespace, so both tabs and new lines work. Any token
that cannot be parsed as a number or operator raises `RPNError`.

## Unary operators

All unary operators use descriptive names to keep expressions legible:

```python
solve_rpn("9 sqrt 2 /")   # Decimal('1.5')
solve_rpn("-3 abs 2 +")   # Decimal('5')
solve_rpn("3.2 ceil")     # Decimal('4')
solve_rpn("3.8 floor")    # Decimal('3')
```

## Decimal contexts

You can pass a `decimal.Context` to control precision, rounding, or traps:

```python
from decimal import Context
from modern_rpn import solve_rpn

context = Context(prec=50)
result = solve_rpn("1 3 /", context=context)
print(result)  # Decimal('0.33333333333333333333333333333333333333333333333333')
```

Contexts are copied before evaluation, so your original context remains
untouched even when traps/flags are triggered during calculation.

## Error handling

```python
from modern_rpn import RPNError, solve_rpn

try:
    solve_rpn("3 +")
except RPNError as exc:
    print(f"Bad expression: {exc}")
```

`modern-rpn` deliberately **does not swallow** `decimal` exceptions. You will see
`decimal.DivisionByZero`, `decimal.InvalidOperation`, etc. when the underlying
math is illegal.

## Migration checklist

If you are upgrading from the legacy `python-rpn` package:

1. Replace `import rpn` with `import modern_rpn as rpn` (optional aliasing keeps
   downstream code unchanged).
2. Remove any global calls to `decimal.setcontext`—they are now unnecessary.
3. Re-run your subtraction/division tests; you should see the correct left/right
   operand ordering automatically.
4. Adopt the enums for branch-free routing instead of string comparisons when
   you need to introspect supported operators.

## Testing strategy

The repository ships with pytest suites that follow the ARRANGE–ACT–ASSERT
pattern and are safe to run under coverage + Pyright in strict mode.

```bash
uv run pytest
```

If you add new operators, create a matching test class and add fixtures to keep
coverage at 100 %.
