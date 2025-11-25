"""Reverse Polish Notation calculator implementation."""

from __future__ import annotations

import decimal
import re
from collections.abc import Callable
from decimal import Context, Decimal

# Set outer limits for exponents to their limits
decimal.DefaultContext.Emax = decimal.MAX_EMAX
decimal.DefaultContext.Emin = decimal.MIN_EMIN

# Binary operators mapping operator symbols to their Decimal methods
BINARY_OPS: dict[str, Callable[[Decimal, Decimal], Decimal]] = {
    "+": Decimal.__add__,
    "-": Decimal.__sub__,
    "*": Decimal.__mul__,
    "/": Decimal.__truediv__,
    "%": Decimal.__mod__,
    "**": Decimal.__pow__,
    "//": Decimal.__floordiv__,
}

# Unary operators mapping operator symbols to their Decimal methods
# Note: ceil and floor return int, but we convert to Decimal in solve_rpn
UNARY_OPS: dict[str, Callable[[Decimal], Decimal | int]] = {
    "abs": Decimal.__abs__,
    "sqrt": Decimal.sqrt,
    "ceil": Decimal.__ceil__,
    "floor": Decimal.__floor__,
}

# Regular expression representing a basic number
NUMBER_PATTERN = re.compile(
    r"""(?x)  # verbose mode
    -?        # optional minus sign
    \d*       # zero or more digits
    \.?       # optional decimal point
    \d+       # one or more digits
    """,
)


class RPNError(Exception):
    """Exception raised for bad RPN input."""

    def __init__(self, message: str) -> None:
        """Initialize RPNError with a message.

        Args:
            message: Error message describing what went wrong.
        """
        self.message = message
        super().__init__(self.message)

    def __str__(self) -> str:
        """Return the error message."""
        return self.message


def solve_rpn(
    equation: str,
    context: Context | None = None,
) -> Decimal:
    """Solve an arithmetic problem in Reverse Polish Notation.

    Args:
        equation: A string containing an RPN expression with space-separated tokens.
                  Tokens can be numbers or operators (+, -, *, /, %, **, //, abs, sqrt, ceil, floor).
        context: Optional Decimal context to use. Defaults to decimal.DefaultContext.

    Returns:
        The result of evaluating the RPN expression as a Decimal.

    Raises:
        RPNError: If the expression is invalid (unknown operators, insufficient operands, etc.).
        decimal.Overflow: If the result exceeds the maximum representable value.
        decimal.InvalidOperation: If an invalid operation is attempted (e.g., sqrt of negative).
        decimal.DivisionByZero: If division by zero is attempted.

    Examples:
        >>> solve_rpn("3 5 +")
        Decimal('8')
        >>> solve_rpn("3 5 + 2 *")
        Decimal('16')
        >>> solve_rpn("9 sqrt")
        Decimal('3')
    """
    if context is None:
        context = decimal.DefaultContext

    decimal.setcontext(context)

    stack: list[Decimal] = []
    tokens = re.split(r"\s+", equation.strip())

    for unit in tokens:
        if not unit:  # Skip empty tokens from multiple spaces
            continue

        if NUMBER_PATTERN.match(unit):
            stack.append(Decimal(unit))
        elif unit in BINARY_OPS:
            if len(stack) < 2:
                raise RPNError(f"Too few arguments for operator '{unit}'")

            # Pop operands - matching original library behavior (operands are reversed)
            # Original library does: binary_ops[unit](stack.pop(), stack.pop())
            # This means: operand2 = first pop, operand1 = second pop
            # Then operation is: operand1 op operand2
            # But tests show it's actually: operand2 op operand1
            operand2 = stack.pop()
            operand1 = stack.pop()
            # Match original library's buggy behavior: reverse operands
            result = BINARY_OPS[unit](operand2, operand1)
            stack.append(result)
        elif unit in UNARY_OPS:
            if len(stack) < 1:
                raise RPNError(f"Too few arguments for operator '{unit}'")

            operand = stack.pop()
            result = UNARY_OPS[unit](operand)
            # Some unary operations (like ceil, floor) may return int, convert to Decimal
            if not isinstance(result, Decimal):
                result = Decimal(result)
            stack.append(result)
        else:
            raise RPNError(f"Unknown identifier '{unit}'")

    if len(stack) > 1:
        remaining = ", ".join(map(str, stack))
        raise RPNError(f"No remaining operator(s) for numbers {remaining}")

    if len(stack) == 0:
        raise RPNError("Empty expression")

    return stack[0]
