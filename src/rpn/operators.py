"""Operator definitions for the RPN calculator.

This module defines the binary and unary operators supported by the
RPN calculator, using Protocol classes for type safety.
"""

from collections.abc import Callable
from decimal import Decimal
from enum import Enum
from typing import Final


class BinaryOperator(Enum):
    """Supported binary operators for RPN calculations.

    Binary operators require two operands and perform operations
    like addition, subtraction, multiplication, etc.

    Attributes:
        ADD: Addition (+)
        SUB: Subtraction (-)
        MUL: Multiplication (*)
        DIV: True division (/)
        MOD: Modulo (%)
        FLOORDIV: Floor division (//)
        POW: Exponentiation (**)
    """

    ADD = "+"
    SUB = "-"
    MUL = "*"
    DIV = "/"
    MOD = "%"
    FLOORDIV = "//"
    POW = "**"


class UnaryOperator(Enum):
    """Supported unary operators for RPN calculations.

    Unary operators require one operand and perform operations
    like absolute value, square root, etc.

    Attributes:
        ABS: Absolute value (abs)
        SQRT: Square root (sqrt)
        CEIL: Ceiling - rounds up (ceil)
        FLOOR: Floor - rounds down (floor)
    """

    ABS = "abs"
    SQRT = "sqrt"
    CEIL = "ceil"
    FLOOR = "floor"


# Type alias for operator functions
BinaryOpFunc = Callable[[Decimal, Decimal], Decimal]
UnaryOpFunc = Callable[[Decimal], Decimal]


def _decimal_add(a: Decimal, b: Decimal) -> Decimal:
    """Add two Decimal numbers."""
    return a + b


def _decimal_sub(a: Decimal, b: Decimal) -> Decimal:
    """Subtract b from a."""
    return a - b


def _decimal_mul(a: Decimal, b: Decimal) -> Decimal:
    """Multiply two Decimal numbers."""
    return a * b


def _decimal_truediv(a: Decimal, b: Decimal) -> Decimal:
    """Perform true division of a by b."""
    return a / b


def _decimal_mod(a: Decimal, b: Decimal) -> Decimal:
    """Calculate a modulo b."""
    return a % b


def _decimal_floordiv(a: Decimal, b: Decimal) -> Decimal:
    """Perform floor division of a by b."""
    return a // b


def _decimal_pow(a: Decimal, b: Decimal) -> Decimal:
    """Raise a to the power of b."""
    return a**b


def _decimal_abs(a: Decimal) -> Decimal:
    """Return the absolute value of a."""
    return abs(a)


def _decimal_sqrt(a: Decimal) -> Decimal:
    """Return the square root of a."""
    return a.sqrt()


def _decimal_ceil(a: Decimal) -> Decimal:
    """Return the ceiling of a (round up)."""
    return Decimal(a.__ceil__())


def _decimal_floor(a: Decimal) -> Decimal:
    """Return the floor of a (round down)."""
    return Decimal(a.__floor__())


# Mapping of binary operator symbols to their implementations
BINARY_OPS: Final[dict[str, BinaryOpFunc]] = {
    "+": _decimal_add,
    "-": _decimal_sub,
    "*": _decimal_mul,
    "/": _decimal_truediv,
    "%": _decimal_mod,
    "//": _decimal_floordiv,
    "**": _decimal_pow,
}

# Mapping of unary operator symbols to their implementations
UNARY_OPS: Final[dict[str, UnaryOpFunc]] = {
    "abs": _decimal_abs,
    "sqrt": _decimal_sqrt,
    "ceil": _decimal_ceil,
    "floor": _decimal_floor,
}


def get_binary_operator(symbol: str) -> BinaryOpFunc | None:
    """Get the binary operator function for a given symbol.

    Args:
        symbol: The operator symbol (e.g., '+', '-', '*', '/', etc.)

    Returns:
        The operator function if found, None otherwise.
    """
    return BINARY_OPS.get(symbol)


def get_unary_operator(symbol: str) -> UnaryOpFunc | None:
    """Get the unary operator function for a given symbol.

    Args:
        symbol: The operator symbol (e.g., 'abs', 'sqrt', etc.)

    Returns:
        The operator function if found, None otherwise.
    """
    return UNARY_OPS.get(symbol)


def is_binary_operator(symbol: str) -> bool:
    """Check if a symbol is a valid binary operator.

    Args:
        symbol: The symbol to check.

    Returns:
        True if the symbol is a valid binary operator, False otherwise.
    """
    return symbol in BINARY_OPS


def is_unary_operator(symbol: str) -> bool:
    """Check if a symbol is a valid unary operator.

    Args:
        symbol: The symbol to check.

    Returns:
        True if the symbol is a valid unary operator, False otherwise.
    """
    return symbol in UNARY_OPS
