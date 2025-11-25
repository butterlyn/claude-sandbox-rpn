# Bug Analysis: python-rpn (PyPI package: rpn)

## Summary

The `python-rpn` library has a critical bug in how it handles binary operations, specifically affecting the order of operands when popping from the stack. This causes incorrect results for non-commutative operations (subtraction, division, modulo, power, floor division).

## The Bug

**Location:** `rpn/rpn.py`, line 51

**Current (buggy) code:**
```python
num = binary_ops[unit](stack.pop(), stack.pop())
```

**Problem:**
In Reverse Polish Notation (RPN), when you have `5 7 -`, the stack should be:
1. Push 5 → stack: [5]
2. Push 7 → stack: [5, 7]
3. Pop two values for `-` → should compute `5 - 7 = -2`

However, the current implementation does:
- First `stack.pop()` returns `7` (the last item)
- Second `stack.pop()` returns `5` (the first item)
- Then it computes `binary_ops['-'](7, 5)` = `7 - 5 = 2` ❌

This is incorrect! It should compute `5 - 7 = -2`.

## Affected Operations

All non-commutative binary operations are affected:
- **Subtraction (`-`)**: `5 7 -` gives `2` instead of `-2`
- **Division (`/`)**: `10 2 /` gives `0.2` instead of `5`
- **Modulo (`%`)**: `10 3 %` gives `3` instead of `1`
- **Power (`**`)**: `2 3 **` gives `9` instead of `8`
- **Floor Division (`//`)**: `10 3 //` gives `0` instead of `3`

Commutative operations (addition, multiplication) produce correct results despite the bug, but the code is still incorrect.

## The Fix

**Pull Request:** #2 (Open since April 22, 2020)
**Author:** bradleysawler
**Title:** "Assigned variables to swap the stack pops correctly for negative numbers"

**Fixed code:**
```python
num1 = stack.pop()
num2 = stack.pop()
num = binary_ops[unit](num2, num1)
```

This ensures the correct order:
- `num1 = stack.pop()` → gets `7` (last item)
- `num2 = stack.pop()` → gets `5` (first item)
- `binary_ops['-'](num2, num1)` → computes `5 - 7 = -2` ✅

## Verification

Test results showing the bug in action:

```python
from rpn import solve_rpn

# All non-commutative operations are broken:
solve_rpn('5 7 -')    # Returns 2, should be -2 ❌
solve_rpn('10 2 /')   # Returns 0.2, should be 5 ❌
solve_rpn('2 3 **')   # Returns 9, should be 8 ❌
solve_rpn('10 3 %')   # Returns 3, should be 1 ❌
solve_rpn('10 3 //')  # Returns 0, should be 3 ❌

# Commutative operations work (but code is still wrong):
solve_rpn('5 7 +')    # Returns 12 ✅ (correct by accident)
solve_rpn('5 7 *')    # Returns 35 ✅ (correct by accident)
```

**Actual test output:**
```
5 7 - (expected -2): 2
10 2 / (expected 5): 0.2
2 3 ** (expected 8): 9
10 3 % (expected 1): 3
10 3 // (expected 3): 0
```

## Impact

This bug affects all users of the `rpn` package on PyPI. Any calculation involving non-commutative operations will produce incorrect results. The bug has been present since at least 2020 and the fix has been available but not merged for over 4 years.

## Recommendation

The fix in PR #2 should be merged immediately as it corrects a fundamental flaw in the RPN calculator's core logic.
