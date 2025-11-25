"""Operators for the RPN calculator.

This module defines the binary and unary operators supported by the RPN
calculator using string enums for type-safe operator handling.
"""

from __future__ import annotations

import sys
from decimal import Decimal
from enum import Enum
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from collections.abc import Callable

if sys.version_info >= (3, 11):
    from enum import StrEnum
else:
    # Backport StrEnum for Python 3.10
    class StrEnum(str, Enum):  # type: ignore[no-redef]
        """A string enumeration."""

        def __str__(self) -> str:
            """Return the string value of the enum member."""
            return str(self.value)


class BinaryOperator(StrEnum):
    """Binary operators that operate on two operands.

    Each operator is represented by its symbolic token as used in RPN expressions.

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
    FLOORDIV : str
        Floor division operator (//).
    POW : str
        Exponentiation operator (**).

    Examples
    --------
    >>> from rpn_experimental import BinaryOperator
    >>> BinaryOperator.ADD
    <BinaryOperator.ADD: '+'>
    >>> str(BinaryOperator.ADD)
    '+'

    """

    ADD = "+"
    SUB = "-"
    MUL = "*"
    DIV = "/"
    MOD = "%"
    FLOORDIV = "//"
    POW = "**"

    def apply(self, operand1: Decimal, operand2: Decimal) -> Decimal:
        """Apply this binary operator to two operands.

        In RPN notation, this computes operand1 op operand2.
        For example, `apply(5, 3)` with SUB computes `5 - 3 = 2`.

        When used with the solve_rpn function, operand1 is the first value
        popped from the stack (top of stack), and operand2 is the second
        value popped.

        Parameters
        ----------
        operand1 : Decimal
            The first operand (left operand in infix notation).
        operand2 : Decimal
            The second operand (right operand in infix notation).

        Returns
        -------
        Decimal
            The result of applying the operator.

        Examples
        --------
        >>> from decimal import Decimal
        >>> from rpn_experimental import BinaryOperator
        >>> BinaryOperator.ADD.apply(Decimal("3"), Decimal("5"))
        Decimal('8')
        >>> BinaryOperator.SUB.apply(Decimal("5"), Decimal("3"))  # 5 - 3
        Decimal('2')

        """
        operation = _BINARY_OPERATIONS[self]
        return operation(operand1, operand2)


class UnaryOperator(StrEnum):
    """Unary operators that operate on a single operand.

    Each operator is represented by its symbolic token as used in RPN expressions.

    Attributes
    ----------
    ABS : str
        Absolute value operator (abs).
    SQRT : str
        Square root operator (sqrt).
    CEIL : str
        Ceiling (round up) operator (ceil).
    FLOOR : str
        Floor (round down) operator (floor).

    Examples
    --------
    >>> from rpn_experimental import UnaryOperator
    >>> UnaryOperator.ABS
    <UnaryOperator.ABS: 'abs'>
    >>> str(UnaryOperator.ABS)
    'abs'

    """

    ABS = "abs"
    SQRT = "sqrt"
    CEIL = "ceil"
    FLOOR = "floor"

    def apply(self, operand: Decimal) -> Decimal:
        """Apply this unary operator to an operand.

        Parameters
        ----------
        operand : Decimal
            The operand to apply the operator to.

        Returns
        -------
        Decimal
            The result of applying the operator.

        Examples
        --------
        >>> from decimal import Decimal
        >>> from rpn_experimental import UnaryOperator
        >>> UnaryOperator.ABS.apply(Decimal("-5"))
        Decimal('5')
        >>> UnaryOperator.SQRT.apply(Decimal("4"))
        Decimal('2')

        """
        operation = _UNARY_OPERATIONS[self]
        return operation(operand)


# Mapping of binary operators to their implementation functions
_BINARY_OPERATIONS: dict[BinaryOperator, Callable[[Decimal, Decimal], Decimal]] = {
    BinaryOperator.ADD: Decimal.__add__,
    BinaryOperator.SUB: Decimal.__sub__,
    BinaryOperator.MUL: Decimal.__mul__,
    BinaryOperator.DIV: Decimal.__truediv__,
    BinaryOperator.MOD: Decimal.__mod__,
    BinaryOperator.FLOORDIV: Decimal.__floordiv__,
    BinaryOperator.POW: Decimal.__pow__,
}


def _ceil(value: Decimal) -> Decimal:
    """Compute the ceiling of a Decimal value.

    Parameters
    ----------
    value : Decimal
        The value to compute the ceiling of.

    Returns
    -------
    Decimal
        The smallest integer greater than or equal to the value.

    """
    return Decimal(value.__ceil__())


def _floor(value: Decimal) -> Decimal:
    """Compute the floor of a Decimal value.

    Parameters
    ----------
    value : Decimal
        The value to compute the floor of.

    Returns
    -------
    Decimal
        The largest integer less than or equal to the value.

    """
    return Decimal(value.__floor__())


# Mapping of unary operators to their implementation functions
_UNARY_OPERATIONS: dict[UnaryOperator, Callable[[Decimal], Decimal]] = {
    UnaryOperator.ABS: Decimal.__abs__,
    UnaryOperator.SQRT: Decimal.sqrt,
    UnaryOperator.CEIL: _ceil,
    UnaryOperator.FLOOR: _floor,
}


def get_binary_operators() -> frozenset[str]:
    """Get all binary operator tokens.

    Returns
    -------
    frozenset[str]
        A frozen set of all binary operator string tokens.

    Examples
    --------
    >>> from rpn_experimental.operators import get_binary_operators
    >>> '+' in get_binary_operators()
    True

    """
    return frozenset(op.value for op in BinaryOperator)


def get_unary_operators() -> frozenset[str]:
    """Get all unary operator tokens.

    Returns
    -------
    frozenset[str]
        A frozen set of all unary operator string tokens.

    Examples
    --------
    >>> from rpn_experimental.operators import get_unary_operators
    >>> 'abs' in get_unary_operators()
    True

    """
    return frozenset(op.value for op in UnaryOperator)
