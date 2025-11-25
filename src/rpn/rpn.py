"""Reverse Polish Notation calculator implementation."""

from __future__ import annotations

import decimal
import re
from decimal import Context, Decimal
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable

# Set outer limits for exponents to their limits
decimal.DefaultContext.Emax = decimal.MAX_EMAX
decimal.DefaultContext.Emin = decimal.MIN_EMIN


class BinaryOperator(str, Enum):
    """Binary operators supported by the RPN calculator."""

    ADD = "+"
    SUBTRACT = "-"
    MULTIPLY = "*"
    DIVIDE = "/"
    MODULO = "%"
    POWER = "**"
    FLOOR_DIVIDE = "//"


class UnaryOperator(str, Enum):
    """Unary operators supported by the RPN calculator."""

    ABS = "abs"
    SQRT = "sqrt"
    CEIL = "ceil"
    FLOOR = "floor"


# Binary operators mapping
_BINARY_OPERATORS: dict[str, Callable[[Decimal, Decimal], Decimal]] = {
    BinaryOperator.ADD: Decimal.__add__,
    BinaryOperator.SUBTRACT: Decimal.__sub__,
    BinaryOperator.MULTIPLY: Decimal.__mul__,
    BinaryOperator.DIVIDE: Decimal.__truediv__,
    BinaryOperator.MODULO: Decimal.__mod__,
    BinaryOperator.POWER: Decimal.__pow__,
    BinaryOperator.FLOOR_DIVIDE: Decimal.__floordiv__,
}

# Unary operators mapping
# Note: __ceil__ and __floor__ return int, so we wrap them
def _ceil_wrapper(value: Decimal) -> Decimal:
    """Wrap __ceil__ to return Decimal."""
    return Decimal(value.__ceil__())


def _floor_wrapper(value: Decimal) -> Decimal:
    """Wrap __floor__ to return Decimal."""
    return Decimal(value.__floor__())


_UNARY_OPERATORS: dict[str, Callable[[Decimal], Decimal]] = {
    UnaryOperator.ABS: Decimal.__abs__,
    UnaryOperator.SQRT: Decimal.sqrt,
    UnaryOperator.CEIL: _ceil_wrapper,
    UnaryOperator.FLOOR: _floor_wrapper,
}

# Regular expression representing a basic number.
_NUMBER_PATTERN = re.compile(
    r"""(?x)
    -?          # optional minus sign
    \d*         # zero or more digits
    \.?         # optional decimal point
    \d+         # one or more digits
    """,
)


class RPNError(Exception):
    """Exception raised for bad RPN input.

    Parameters
    ----------
    message : str
        Error message describing what went wrong.

    Attributes
    ----------
    message : str
        Error message describing what went wrong.
    """

    def __init__(self, message: str) -> None:
        """Initialize RPNError with a message.

        Parameters
        ----------
        message : str
            Error message describing what went wrong.
        """
        self.message = message
        super().__init__(self.message)

    def __str__(self) -> str:
        """Return the error message.

        Returns
        -------
        str
            The error message.
        """
        return self.message


def solve_rpn(
    equation: str,
    context: Context | None = None,
) -> Decimal:
    """Solve an arithmetic problem in Reverse Polish Notation.

    Parameters
    ----------
    equation : str
        Space-separated RPN expression containing numbers and operators.
        Binary operators: +, -, *, /, %, **, //
        Unary operators: abs, sqrt, ceil, floor
    context : Context, optional
        Decimal context to use for calculations. If None, uses
        decimal.DefaultContext.

    Returns
    -------
    Decimal
        The result of evaluating the RPN expression.

    Raises
    ------
    RPNError
        If the expression is invalid (e.g., too few operands, unknown operator,
        too many operands remaining).
    decimal.DivisionByZero
        If division by zero occurs.
    decimal.InvalidOperation
        If an invalid operation is attempted (e.g., sqrt of negative number).
    decimal.Overflow
        If the result exceeds the maximum representable value.

    Examples
    --------
    >>> solve_rpn("3 5 +")
    Decimal('8')
    >>> solve_rpn("3.4 -3 abs + 100 sqrt -")
    Decimal('3.6')
    >>> solve_rpn("5 4 * 3 +")
    Decimal('23')
    """
    if context is None:
        context = decimal.DefaultContext

    decimal.setcontext(context)

    stack: list[Decimal] = []
    tokens = re.split(r"\s+", equation.strip())

    for token in tokens:
        if not token:  # Skip empty tokens from multiple spaces
            continue

        if _NUMBER_PATTERN.match(token):
            # ARRANGE: Token is a number
            stack.append(Decimal(token))
        elif token in _BINARY_OPERATORS:
            # ARRANGE: Token is a binary operator
            if len(stack) < 2:
                raise RPNError(f"Too few arguments for operator '{token}'")

            # ACT: Pop two operands and apply operator
            # Note: pop order matches original implementation (right operand first)
            # Original: binary_ops[unit](stack.pop(), stack.pop())
            # This pops right operand first, then left operand
            right_operand = stack.pop()
            left_operand = stack.pop()
            # Function is called with (left, right) but we want (right, left) to match original
            result = _BINARY_OPERATORS[token](right_operand, left_operand)
            stack.append(result)
        elif token in _UNARY_OPERATORS:
            # ARRANGE: Token is a unary operator
            if len(stack) < 1:
                raise RPNError(f"Too few arguments for operator '{token}'")

            # ACT: Pop one operand and apply operator
            operand = stack.pop()
            result = _UNARY_OPERATORS[token](operand)
            stack.append(result)
        else:
            # ARRANGE: Token is unknown
            raise RPNError(f"Unknown identifier '{token}'")

    # ASSERT: Check that exactly one value remains
    if len(stack) > 1:
        remaining = ", ".join(map(str, stack))
        raise RPNError(f"No remaining operator(s) for numbers {remaining}")

    if len(stack) == 0:
        raise RPNError("Empty expression")

    return stack[0]
