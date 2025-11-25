"""Core RPN calculator functionality.

This module provides the main `solve_rpn` function for evaluating
Reverse Polish Notation expressions.
"""

from __future__ import annotations

import decimal
import re
from decimal import Decimal
from typing import TYPE_CHECKING

from rpn_calc.exceptions import RPNError
from rpn_calc.operators import BINARY_OPS, UNARY_OPS

if TYPE_CHECKING:
    from decimal import Context

# Configure decimal context for maximum precision
decimal.DefaultContext.Emax = decimal.MAX_EMAX
decimal.DefaultContext.Emin = decimal.MIN_EMIN

# Regular expression for matching numbers (integers and decimals, with optional sign)
NUMBER_PATTERN: re.Pattern[str] = re.compile(
    r"""
    ^                   # Start of string
    -?                  # Optional minus sign
    (?:
        \d+\.?\d*       # Integer or decimal starting with digit(s)
        |               # OR
        \.\d+           # Decimal starting with decimal point
    )
    $                   # End of string
    """,
    re.VERBOSE,
)

# Pattern to split on whitespace
WHITESPACE_PATTERN: re.Pattern[str] = re.compile(r"\s+")


def _is_number(token: str) -> bool:
    """Check if a token represents a valid number.

    Parameters
    ----------
    token : str
        The token to check.

    Returns
    -------
    bool
        True if the token is a valid number, False otherwise.
    """
    return NUMBER_PATTERN.match(token) is not None


def solve_rpn(
    equation: str,
    context: Context | None = None,
) -> Decimal:
    """Solve an arithmetic expression in Reverse Polish Notation.

    This function evaluates an RPN expression and returns the result as a
    Decimal. RPN (also known as postfix notation) places operators after
    their operands.

    Parameters
    ----------
    equation : str
        The RPN expression to evaluate. Tokens should be separated by
        whitespace. Supports numbers (integers and decimals) and the
        following operators:
        - Binary: +, -, *, /, %, **, //
        - Unary: abs, sqrt, ceil, floor
    context : Context, optional
        A decimal.Context object to control precision and rounding.
        If not provided, uses decimal.DefaultContext with maximum
        exponent limits.

    Returns
    -------
    Decimal
        The result of evaluating the expression.

    Raises
    ------
    RPNError
        If the expression is invalid:
        - Unknown identifier (not a number or valid operator)
        - Too few arguments for an operator
        - Leftover numbers on stack (missing operators)
        - Empty expression
    decimal.DivisionByZero
        If division by zero is attempted.
    decimal.InvalidOperation
        If an invalid mathematical operation is attempted
        (e.g., sqrt of negative number).
    decimal.Overflow
        If a result exceeds the maximum representable value.

    Examples
    --------
    Basic arithmetic:

    >>> from rpn_calc import solve_rpn
    >>> solve_rpn("3 5 +")
    Decimal('8')
    >>> solve_rpn("10 3 -")
    Decimal('7')
    >>> solve_rpn("4 5 *")
    Decimal('20')

    More complex expressions:

    >>> solve_rpn("3 4 + 2 *")  # (3 + 4) * 2
    Decimal('14')
    >>> solve_rpn("5 1 2 + 4 * + 3 -")  # 5 + ((1 + 2) * 4) - 3
    Decimal('14')

    Using unary operators:

    >>> solve_rpn("-5 abs")
    Decimal('5')
    >>> solve_rpn("16 sqrt")
    Decimal('4')
    >>> solve_rpn("3.7 ceil")
    Decimal('4')
    >>> solve_rpn("3.7 floor")
    Decimal('3')

    Notes
    -----
    The function uses Python's decimal.Decimal for arbitrary precision
    arithmetic. The order of operands for binary operators follows RPN
    convention: in "a b op", b is the first operand popped and a is the
    second, so "5 3 -" computes 5 - 3 = 2 (not 3 - 5).

    Actually, looking at the original implementation, it does:
    ``binary_ops[unit](stack.pop(), stack.pop())``
    which means for "5 3 -", it pops 3 first (as 'self'), then 5 (as 'other'),
    and does 3.__sub__(5) = 3 - 5 = -2.

    Wait, that's the behavior we need to match. Let me verify...
    For "3 5 -", the original returns 5 - 3 = 2.
    With stack = [3, 5], pop() gives 5 first, then 3.
    5.__sub__(3) = 5 - 3 = 2. Yes!

    So we call: op(b, a) where b is popped first (top of stack) and a second.
    """
    # Set the decimal context
    if context is not None:
        decimal.setcontext(context)
    else:
        # Use default context with extended exponent limits
        ctx = decimal.Context(Emax=decimal.MAX_EMAX, Emin=decimal.MIN_EMIN)
        decimal.setcontext(ctx)

    # Tokenize the expression
    equation_stripped = equation.strip()
    if not equation_stripped:
        msg = "Empty expression"
        raise RPNError(msg)

    tokens = WHITESPACE_PATTERN.split(equation_stripped)

    # Stack for operands
    stack: list[Decimal] = []

    for token in tokens:
        if _is_number(token):
            # Push number onto stack
            stack.append(Decimal(token))
        elif token in BINARY_OPS:
            # Binary operator needs two operands
            if len(stack) < 2:
                msg = f"Too few arguments for operator '{token}'"
                raise RPNError(msg)

            # Pop operands (note: order matters for non-commutative ops)
            # The top of stack is the "first" operand in RPN convention
            b = stack.pop()
            a = stack.pop()
            # For RPN "a b op", we compute op(b, a) to match original behavior
            # where b.__op__(a) is called
            result = BINARY_OPS[token](b, a)
            stack.append(result)
        elif token in UNARY_OPS:
            # Unary operator needs one operand
            if len(stack) < 1:
                msg = f"Too few arguments for operator '{token}'"
                raise RPNError(msg)

            operand = stack.pop()
            result = UNARY_OPS[token](operand)
            stack.append(result)
        else:
            msg = f"Unknown identifier '{token}'"
            raise RPNError(msg)

    # After processing, stack should have exactly one element
    if len(stack) == 0:
        msg = "Empty expression"
        raise RPNError(msg)

    if len(stack) > 1:
        remaining = ", ".join(str(x) for x in stack)
        msg = f"No remaining operator(s) for numbers {remaining}"
        raise RPNError(msg)

    return stack[0]
