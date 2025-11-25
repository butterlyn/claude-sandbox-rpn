"""Operator definitions for the RPN Calculator.

This module defines the supported operators using string enums for type safety
and provides mappings from operator symbols to their implementations.
"""

from __future__ import annotations

import math
import sys
from collections.abc import Callable
from decimal import Decimal
from enum import Enum
from typing import TYPE_CHECKING

# StrEnum was added in Python 3.11, use str + Enum for older versions
if sys.version_info >= (3, 11):
    from enum import StrEnum
else:

    class StrEnum(str, Enum):
        """String enumeration for Python 3.10 compatibility."""


if TYPE_CHECKING:
    from typing import Final


class BinaryOperator(StrEnum):
    """Enumeration of supported binary operators.

    Binary operators require two operands and produce one result.
    In RPN notation, the second operand is popped first, then the first.

    Attributes
    ----------
    ADD : str
        Addition operator (+)
    SUBTRACT : str
        Subtraction operator (-)
    MULTIPLY : str
        Multiplication operator (*)
    DIVIDE : str
        True division operator (/)
    MODULO : str
        Modulo operator (%)
    FLOOR_DIVIDE : str
        Floor division operator (//)
    POWER : str
        Exponentiation operator (**)
    """

    ADD = "+"
    SUBTRACT = "-"
    MULTIPLY = "*"
    DIVIDE = "/"
    MODULO = "%"
    FLOOR_DIVIDE = "//"
    POWER = "**"


class UnaryOperator(StrEnum):
    """Enumeration of supported unary operators.

    Unary operators require one operand and produce one result.

    Attributes
    ----------
    ABS : str
        Absolute value operator (abs)
    SQRT : str
        Square root operator (sqrt)
    CEIL : str
        Ceiling/round up operator (ceil)
    FLOOR : str
        Floor/round down operator (floor)
    """

    ABS = "abs"
    SQRT = "sqrt"
    CEIL = "ceil"
    FLOOR = "floor"


def _decimal_add(a: Decimal, b: Decimal) -> Decimal:
    """Add two Decimal values.

    Parameters
    ----------
    a : Decimal
        The first operand.
    b : Decimal
        The second operand.

    Returns
    -------
    Decimal
        The sum of a and b.
    """
    return a + b


def _decimal_subtract(a: Decimal, b: Decimal) -> Decimal:
    """Subtract two Decimal values.

    Parameters
    ----------
    a : Decimal
        The first operand (minuend).
    b : Decimal
        The second operand (subtrahend).

    Returns
    -------
    Decimal
        The difference (a - b).
    """
    return a - b


def _decimal_multiply(a: Decimal, b: Decimal) -> Decimal:
    """Multiply two Decimal values.

    Parameters
    ----------
    a : Decimal
        The first operand.
    b : Decimal
        The second operand.

    Returns
    -------
    Decimal
        The product of a and b.
    """
    return a * b


def _decimal_divide(a: Decimal, b: Decimal) -> Decimal:
    """Divide two Decimal values (true division).

    Parameters
    ----------
    a : Decimal
        The dividend.
    b : Decimal
        The divisor.

    Returns
    -------
    Decimal
        The quotient (a / b).

    Raises
    ------
    decimal.DivisionByZero
        If b is zero.
    """
    return a / b


def _decimal_modulo(a: Decimal, b: Decimal) -> Decimal:
    """Compute the modulo of two Decimal values.

    Parameters
    ----------
    a : Decimal
        The dividend.
    b : Decimal
        The divisor.

    Returns
    -------
    Decimal
        The remainder (a % b).

    Raises
    ------
    decimal.DivisionByZero
        If b is zero.
    """
    return a % b


def _decimal_floor_divide(a: Decimal, b: Decimal) -> Decimal:
    """Compute the floor division of two Decimal values.

    Parameters
    ----------
    a : Decimal
        The dividend.
    b : Decimal
        The divisor.

    Returns
    -------
    Decimal
        The floor quotient (a // b).

    Raises
    ------
    decimal.DivisionByZero
        If b is zero.
    """
    return a // b


def _decimal_power(a: Decimal, b: Decimal) -> Decimal:
    """Raise a Decimal to a power.

    Parameters
    ----------
    a : Decimal
        The base.
    b : Decimal
        The exponent.

    Returns
    -------
    Decimal
        The result (a ** b).

    Raises
    ------
    decimal.Overflow
        If the result is too large.
    decimal.InvalidOperation
        If the operation is invalid (e.g., negative base with fractional exponent).
    """
    return a**b


def _decimal_abs(x: Decimal) -> Decimal:
    """Compute the absolute value of a Decimal.

    Parameters
    ----------
    x : Decimal
        The input value.

    Returns
    -------
    Decimal
        The absolute value of x.
    """
    return abs(x)


def _decimal_sqrt(x: Decimal) -> Decimal:
    """Compute the square root of a Decimal.

    Parameters
    ----------
    x : Decimal
        The input value.

    Returns
    -------
    Decimal
        The square root of x.

    Raises
    ------
    decimal.InvalidOperation
        If x is negative.
    """
    return x.sqrt()


def _decimal_ceil(x: Decimal) -> Decimal:
    """Compute the ceiling of a Decimal.

    Parameters
    ----------
    x : Decimal
        The input value.

    Returns
    -------
    Decimal
        The smallest integer >= x.
    """
    return Decimal(math.ceil(x))


def _decimal_floor(x: Decimal) -> Decimal:
    """Compute the floor of a Decimal.

    Parameters
    ----------
    x : Decimal
        The input value.

    Returns
    -------
    Decimal
        The largest integer <= x.
    """
    return Decimal(math.floor(x))


# Type aliases for operator functions
BinaryOpFunc = Callable[[Decimal, Decimal], Decimal]
UnaryOpFunc = Callable[[Decimal], Decimal]

# Mapping of binary operator symbols to their implementations
BINARY_OPERATORS: Final[dict[str, BinaryOpFunc]] = {
    BinaryOperator.ADD: _decimal_add,
    BinaryOperator.SUBTRACT: _decimal_subtract,
    BinaryOperator.MULTIPLY: _decimal_multiply,
    BinaryOperator.DIVIDE: _decimal_divide,
    BinaryOperator.MODULO: _decimal_modulo,
    BinaryOperator.FLOOR_DIVIDE: _decimal_floor_divide,
    BinaryOperator.POWER: _decimal_power,
}

# Mapping of unary operator symbols to their implementations
UNARY_OPERATORS: Final[dict[str, UnaryOpFunc]] = {
    UnaryOperator.ABS: _decimal_abs,
    UnaryOperator.SQRT: _decimal_sqrt,
    UnaryOperator.CEIL: _decimal_ceil,
    UnaryOperator.FLOOR: _decimal_floor,
}


def get_binary_operator(symbol: str) -> BinaryOpFunc | None:
    """Get the function for a binary operator symbol.

    Parameters
    ----------
    symbol : str
        The operator symbol (e.g., "+", "-", "*").

    Returns
    -------
    BinaryOpFunc | None
        The operator function if the symbol is a valid binary operator,
        None otherwise.

    Examples
    --------
    >>> from decimal import Decimal
    >>> func = get_binary_operator("+")
    >>> func(Decimal("3"), Decimal("4"))
    Decimal('7')
    """
    return BINARY_OPERATORS.get(symbol)


def get_unary_operator(symbol: str) -> UnaryOpFunc | None:
    """Get the function for a unary operator symbol.

    Parameters
    ----------
    symbol : str
        The operator symbol (e.g., "abs", "sqrt").

    Returns
    -------
    UnaryOpFunc | None
        The operator function if the symbol is a valid unary operator,
        None otherwise.

    Examples
    --------
    >>> from decimal import Decimal
    >>> func = get_unary_operator("abs")
    >>> func(Decimal("-5"))
    Decimal('5')
    """
    return UNARY_OPERATORS.get(symbol)


def is_binary_operator(symbol: str) -> bool:
    """Check if a symbol is a valid binary operator.

    Parameters
    ----------
    symbol : str
        The symbol to check.

    Returns
    -------
    bool
        True if the symbol is a valid binary operator, False otherwise.

    Examples
    --------
    >>> is_binary_operator("+")
    True
    >>> is_binary_operator("abs")
    False
    """
    return symbol in BINARY_OPERATORS


def is_unary_operator(symbol: str) -> bool:
    """Check if a symbol is a valid unary operator.

    Parameters
    ----------
    symbol : str
        The symbol to check.

    Returns
    -------
    bool
        True if the symbol is a valid unary operator, False otherwise.

    Examples
    --------
    >>> is_unary_operator("sqrt")
    True
    >>> is_unary_operator("+")
    False
    """
    return symbol in UNARY_OPERATORS


def is_operator(symbol: str) -> bool:
    """Check if a symbol is any valid operator.

    Parameters
    ----------
    symbol : str
        The symbol to check.

    Returns
    -------
    bool
        True if the symbol is a valid binary or unary operator.

    Examples
    --------
    >>> is_operator("+")
    True
    >>> is_operator("sqrt")
    True
    >>> is_operator("foo")
    False
    """
    return is_binary_operator(symbol) or is_unary_operator(symbol)
