"""Reverse Polish Notation calculator module.

This module provides functionality to evaluate arithmetic expressions
written in Reverse Polish Notation (RPN), also known as postfix notation.
"""

from __future__ import annotations

import decimal
import re
import sys
from decimal import Context, Decimal, InvalidOperation
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable

if sys.version_info >= (3, 11):
    from enum import StrEnum
else:
    from enum import Enum

    class StrEnum(str, Enum):
        """String Enum for Python < 3.11 compatibility."""


# Set outer limits for exponents to their limits
decimal.DefaultContext.Emax = decimal.MAX_EMAX
decimal.DefaultContext.Emin = decimal.MIN_EMIN


class BinaryOperator(StrEnum):
    """Binary operators supported in RPN expressions."""

    ADD = "+"
    SUBTRACT = "-"
    MULTIPLY = "*"
    DIVIDE = "/"
    MODULO = "%"
    POWER = "**"
    FLOOR_DIVIDE = "//"


class UnaryOperator(StrEnum):
    """Unary operators supported in RPN expressions."""

    ABS = "abs"
    SQRT = "sqrt"
    CEIL = "ceil"
    FLOOR = "floor"


def _add(x: Decimal, y: Decimal) -> Decimal:
    return x.__add__(y)


def _sub(x: Decimal, y: Decimal) -> Decimal:
    return x.__sub__(y)


def _mul(x: Decimal, y: Decimal) -> Decimal:
    return x.__mul__(y)


def _div(x: Decimal, y: Decimal) -> Decimal:
    return x.__truediv__(y)


def _mod(x: Decimal, y: Decimal) -> Decimal:
    return x.__mod__(y)


def _pow(x: Decimal, y: Decimal) -> Decimal:
    return x.__pow__(y)


def _floordiv(x: Decimal, y: Decimal) -> Decimal:
    return x.__floordiv__(y)


def _abs(x: Decimal) -> Decimal:
    return x.__abs__()


def _sqrt(x: Decimal) -> Decimal:
    return x.sqrt()


def _ceil(x: Decimal) -> Decimal:
    return Decimal(x.__ceil__())


def _floor(x: Decimal) -> Decimal:
    return Decimal(x.__floor__())


# Binary operator implementations
BINARY_OPS: dict[str, Callable[[Decimal, Decimal], Decimal]] = {
    BinaryOperator.ADD: _add,
    BinaryOperator.SUBTRACT: _sub,
    BinaryOperator.MULTIPLY: _mul,
    BinaryOperator.DIVIDE: _div,
    BinaryOperator.MODULO: _mod,
    BinaryOperator.POWER: _pow,
    BinaryOperator.FLOOR_DIVIDE: _floordiv,
}

# Unary operator implementations
UNARY_OPS: dict[str, Callable[[Decimal], Decimal]] = {
    UnaryOperator.ABS: _abs,
    UnaryOperator.SQRT: _sqrt,
    UnaryOperator.CEIL: _ceil,
    UnaryOperator.FLOOR: _floor,
}

# Regular expression representing a basic number
NUMBER_PATTERN = re.compile(
    r"""
    -?      # optional minus sign
    \d*     # zero or more digits
    \.?     # optional decimal point
    \d+     # one or more digits
    """,
    re.VERBOSE,
)


class RPNError(Exception):
    """Exception for bad RPN input.

    Parameters
    ----------
    message : str
        The error message describing what went wrong.

    Attributes
    ----------
    message : str
        The error message.

    """

    def __init__(self, message: str) -> None:
        """Initialize the RPNError with a message.

        Parameters
        ----------
        message : str
            The error message describing what went wrong.

        """
        self.message = message
        super().__init__(message)

    def __str__(self) -> str:
        """Return string representation of the error.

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

    This function evaluates an expression written in Reverse Polish Notation
    (RPN), where operators follow their operands. For example, "3 4 +" evaluates
    to 7.

    Parameters
    ----------
    equation : str
        The RPN expression to evaluate. Numbers and operators should be
        separated by whitespace.
    context : decimal.Context, optional
        The decimal context to use for calculations. Defaults to
        decimal.DefaultContext if None.

    Returns
    -------
    Decimal
        The result of evaluating the RPN expression.

    Raises
    ------
    RPNError
        If the expression is malformed, contains unknown operators,
        has too few arguments for an operator, or has leftover operands.

    Examples
    --------
    >>> solve_rpn("3 4 +")
    Decimal('7')

    >>> solve_rpn("15 7 1 1 + - / 3 * 2 1 1 + + -")
    Decimal('5')

    >>> solve_rpn("10 sqrt")
    Decimal('3.16227766...')

    Notes
    -----
    Supported binary operators: +, -, *, /, %, **, //
    Supported unary operators: abs, sqrt, ceil, floor

    The function uses Python's Decimal type for arbitrary precision arithmetic.

    """
    if context is None:
        context = decimal.DefaultContext
    decimal.setcontext(context)

    # Handle empty or whitespace-only expressions
    stripped = equation.strip()
    if not stripped:
        msg = "Empty expression"
        raise RPNError(msg)

    stack: list[Decimal] = []

    for token in re.split(r"\s+", stripped):
        if NUMBER_PATTERN.fullmatch(token):
            # Token is a number, push it onto the stack
            stack.append(Decimal(token))
        elif token in BINARY_OPS:
            # Token is a binary operator
            min_args = 2
            if len(stack) < min_args:
                msg = f"Too few arguments for operator '{token}'"
                raise RPNError(msg)

            # Pop two operands (note: order matters for non-commutative ops)
            second = stack.pop()
            first = stack.pop()

            try:
                result = BINARY_OPS[token](first, second)
                stack.append(result)
            except (InvalidOperation, decimal.DivisionByZero) as e:
                if "DivisionByZero" in str(type(e).__name__):
                    msg = "Division by zero"
                    raise RPNError(msg) from e
                msg = f"Invalid operation: {e}"
                raise RPNError(msg) from e
        elif token in UNARY_OPS:
            # Token is a unary operator
            if len(stack) < 1:
                msg = f"Too few arguments for operator '{token}'"
                raise RPNError(msg)

            operand = stack.pop()

            try:
                result = UNARY_OPS[token](operand)
                stack.append(result)
            except InvalidOperation as e:
                msg = f"Invalid operation: {e}"
                raise RPNError(msg) from e
        else:
            # Unknown token
            msg = f"Unknown identifier '{token}'"
            raise RPNError(msg)

    # After processing all tokens, stack should contain exactly one element
    if len(stack) > 1:
        numbers_str = ", ".join(str(num) for num in stack)
        msg = f"No remaining operator(s) for numbers {numbers_str}"
        raise RPNError(msg)

    return stack[0]
