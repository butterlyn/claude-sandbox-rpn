"""Operator definitions for the RPN calculator.

This module defines the supported operators as string enums and provides
mappings to their corresponding Decimal methods.
"""

from __future__ import annotations

import sys
from collections.abc import Callable, Mapping
from decimal import Decimal
from enum import Enum

if sys.version_info >= (3, 11):  # pragma: no cover
    from enum import StrEnum
else:  # pragma: no cover
    # Backport for Python 3.10
    class StrEnum(str, Enum):
        """String enumeration backport for Python 3.10."""

        def __new__(cls, value: str) -> StrEnum:
            """Create a new StrEnum member."""
            member = str.__new__(cls, value)
            member._value_ = value
            return member

        def __str__(self) -> str:
            """Return the string value."""
            return str(self.value)


class BinaryOperator(StrEnum):
    """Binary operators that require two operands.

    These operators pop two values from the stack, apply the operation,
    and push the result back.

    Attributes
    ----------
    ADD : str
        Addition operator (+).
    SUB : str
        Subtraction operator (-).
    MUL : str
        Multiplication operator (*).
    DIV : str
        True division operator (/).
    MOD : str
        Modulo operator (%).
    POW : str
        Exponentiation operator (**).
    FLOORDIV : str
        Floor division operator (//).
    """

    ADD = "+"
    SUB = "-"
    MUL = "*"
    DIV = "/"
    MOD = "%"
    POW = "**"
    FLOORDIV = "//"


class UnaryOperator(StrEnum):
    """Unary operators that require one operand.

    These operators pop one value from the stack, apply the operation,
    and push the result back.

    Attributes
    ----------
    ABS : str
        Absolute value operator (abs).
    SQRT : str
        Square root operator (sqrt).
    CEIL : str
        Ceiling operator (ceil).
    FLOOR : str
        Floor operator (floor).
    """

    ABS = "abs"
    SQRT = "sqrt"
    CEIL = "ceil"
    FLOOR = "floor"


# Type aliases for operator functions
BinaryOpFunc = Callable[[Decimal, Decimal], Decimal]
UnaryOpFunc = Callable[[Decimal], Decimal]


def _decimal_add(a: Decimal, b: Decimal) -> Decimal:
    """Add two Decimal values.

    Parameters
    ----------
    a : Decimal
        First operand.
    b : Decimal
        Second operand.

    Returns
    -------
    Decimal
        The sum of a and b.
    """
    return a + b


def _decimal_sub(a: Decimal, b: Decimal) -> Decimal:
    """Subtract two Decimal values.

    Parameters
    ----------
    a : Decimal
        First operand.
    b : Decimal
        Second operand.

    Returns
    -------
    Decimal
        The result of a - b.
    """
    return a - b


def _decimal_mul(a: Decimal, b: Decimal) -> Decimal:
    """Multiply two Decimal values.

    Parameters
    ----------
    a : Decimal
        First operand.
    b : Decimal
        Second operand.

    Returns
    -------
    Decimal
        The product of a and b.
    """
    return a * b


def _decimal_div(a: Decimal, b: Decimal) -> Decimal:
    """Divide two Decimal values (true division).

    Parameters
    ----------
    a : Decimal
        Dividend.
    b : Decimal
        Divisor.

    Returns
    -------
    Decimal
        The quotient of a / b.

    Raises
    ------
    decimal.DivisionByZero
        If b is zero.
    """
    return a / b


def _decimal_mod(a: Decimal, b: Decimal) -> Decimal:
    """Calculate modulo of two Decimal values.

    Parameters
    ----------
    a : Decimal
        Dividend.
    b : Decimal
        Divisor.

    Returns
    -------
    Decimal
        The remainder of a % b.
    """
    return a % b


def _decimal_pow(a: Decimal, b: Decimal) -> Decimal:
    """Raise a Decimal to a power.

    Parameters
    ----------
    a : Decimal
        Base.
    b : Decimal
        Exponent.

    Returns
    -------
    Decimal
        The result of a ** b.

    Raises
    ------
    decimal.Overflow
        If the result is too large.
    decimal.InvalidOperation
        If the operation is mathematically undefined.
    """
    return a**b


def _decimal_floordiv(a: Decimal, b: Decimal) -> Decimal:
    """Floor divide two Decimal values.

    Parameters
    ----------
    a : Decimal
        Dividend.
    b : Decimal
        Divisor.

    Returns
    -------
    Decimal
        The floor of a / b.

    Raises
    ------
    decimal.DivisionByZero
        If b is zero.
    """
    return a // b


def _decimal_abs(a: Decimal) -> Decimal:
    """Calculate absolute value of a Decimal.

    Parameters
    ----------
    a : Decimal
        Input value.

    Returns
    -------
    Decimal
        The absolute value of a.
    """
    return abs(a)


def _decimal_sqrt(a: Decimal) -> Decimal:
    """Calculate square root of a Decimal.

    Parameters
    ----------
    a : Decimal
        Input value.

    Returns
    -------
    Decimal
        The square root of a.

    Raises
    ------
    decimal.InvalidOperation
        If a is negative.
    """
    return a.sqrt()


def _decimal_ceil(a: Decimal) -> Decimal:
    """Calculate ceiling of a Decimal.

    Parameters
    ----------
    a : Decimal
        Input value.

    Returns
    -------
    Decimal
        The smallest integer >= a, as a Decimal.
    """
    return Decimal(a.__ceil__())


def _decimal_floor(a: Decimal) -> Decimal:
    """Calculate floor of a Decimal.

    Parameters
    ----------
    a : Decimal
        Input value.

    Returns
    -------
    Decimal
        The largest integer <= a, as a Decimal.
    """
    return Decimal(a.__floor__())


# Mapping of binary operator symbols to their functions
BINARY_OPS: Mapping[str, BinaryOpFunc] = {
    BinaryOperator.ADD: _decimal_add,
    BinaryOperator.SUB: _decimal_sub,
    BinaryOperator.MUL: _decimal_mul,
    BinaryOperator.DIV: _decimal_div,
    BinaryOperator.MOD: _decimal_mod,
    BinaryOperator.POW: _decimal_pow,
    BinaryOperator.FLOORDIV: _decimal_floordiv,
}

# Mapping of unary operator symbols to their functions
UNARY_OPS: Mapping[str, UnaryOpFunc] = {
    UnaryOperator.ABS: _decimal_abs,
    UnaryOperator.SQRT: _decimal_sqrt,
    UnaryOperator.CEIL: _decimal_ceil,
    UnaryOperator.FLOOR: _decimal_floor,
}


def get_all_operators() -> frozenset[str]:
    """Get all supported operator symbols.

    Returns
    -------
    frozenset[str]
        A frozen set of all operator symbols (both binary and unary).
    """
    return frozenset(BINARY_OPS.keys()) | frozenset(UNARY_OPS.keys())
