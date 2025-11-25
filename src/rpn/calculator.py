"""Core RPN calculator implementation.

This module provides the main `solve_rpn` function that evaluates
expressions written in Reverse Polish Notation.
"""

import decimal
import re
from decimal import Decimal
from typing import Final

from rpn.operators import get_binary_operator, get_unary_operator

# Set outer limits for exponents to their limits for high precision calculations
decimal.DefaultContext.Emax = decimal.MAX_EMAX
decimal.DefaultContext.Emin = decimal.MIN_EMIN

# Regex for a valid number (integer or decimal, with optional sign)
NUMBER_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"""
    ^                   # Start of string
    -?                  # Optional minus sign
    (?:                 # Non-capturing group for the number
        \d+             # One or more digits
        (?:\.\d*)?      # Optional decimal point with zero or more digits
        |               # OR
        \.\d+           # Decimal point followed by one or more digits
    )
    (?:[eE][+-]?\d+)?   # Optional exponent
    $                   # End of string
    """,
    re.VERBOSE,
)


class RPNError(Exception):
    """Exception raised for invalid RPN input.

    This exception is raised when the RPN expression is malformed,
    such as having too few operands for an operator, unknown operators,
    or leftover numbers on the stack.

    Attributes:
        message: A description of the error.
    """

    def __init__(self, message: str) -> None:
        """Initialize the RPNError with an error message.

        Args:
            message: A description of the error.
        """
        self.message = message
        super().__init__(message)

    def __str__(self) -> str:
        """Return the error message."""
        return self.message


def _is_number(token: str) -> bool:
    """Check if a token represents a valid number.

    Args:
        token: The token to check.

    Returns:
        True if the token is a valid number, False otherwise.
    """
    return NUMBER_PATTERN.match(token) is not None


def solve_rpn(
    expression: str,
    context: decimal.Context | None = None,
) -> Decimal:
    """Solve an arithmetic expression in Reverse Polish Notation.

    Evaluates an expression where operators follow their operands.
    For example, "3 4 +" evaluates to 7 (3 + 4).

    Supported binary operators:
        +, -, *, /, %, //, **

    Supported unary operators:
        abs, sqrt, ceil, floor

    Args:
        expression: The RPN expression to evaluate. Tokens should be
            separated by whitespace.
        context: Optional decimal context for controlling precision
            and rounding. Defaults to decimal.DefaultContext.

    Returns:
        The result of evaluating the expression as a Decimal.

    Raises:
        RPNError: If the expression is invalid (empty, malformed,
            unknown operator, or incorrect number of operands).
        decimal.DivisionByZero: If division by zero is attempted.
        decimal.InvalidOperation: If an invalid operation is performed
            (e.g., square root of negative number).
        decimal.Overflow: If the result is too large to represent.

    Example:
        >>> solve_rpn("3 4 +")
        Decimal('7')
        >>> solve_rpn("10 3 -")
        Decimal('7')
        >>> solve_rpn("3 4 + 2 *")
        Decimal('14')
        >>> solve_rpn("-5 abs")
        Decimal('5')
    """
    if context is not None:
        decimal.setcontext(context)

    # Handle empty or whitespace-only input
    stripped = expression.strip()
    if not stripped:
        raise RPNError("Empty expression")

    # Tokenize the expression
    tokens = re.split(r"\s+", stripped)

    stack: list[Decimal] = []

    for token in tokens:
        if _is_number(token):
            # Push number onto the stack
            stack.append(Decimal(token))

        elif (binary_op := get_binary_operator(token)) is not None:
            # Binary operator: requires two operands
            if len(stack) < 2:
                raise RPNError(f"Too few arguments for operator '{token}'")

            # Pop operands in correct order: second operand first, then first
            # This is crucial for non-commutative operations like subtraction
            b = stack.pop()
            a = stack.pop()
            result = binary_op(a, b)
            stack.append(result)

        elif (unary_op := get_unary_operator(token)) is not None:
            # Unary operator: requires one operand
            if len(stack) < 1:
                raise RPNError(f"Too few arguments for operator '{token}'")

            operand = stack.pop()
            result = unary_op(operand)
            stack.append(result)

        else:
            raise RPNError(f"Unknown identifier '{token}'")

    # After processing all tokens, stack should have exactly one value
    if len(stack) == 0:
        raise RPNError("Expression resulted in empty stack")

    if len(stack) > 1:
        remaining = ", ".join(str(x) for x in stack)
        raise RPNError(f"No remaining operator(s) for numbers {remaining}")

    return stack[0]
