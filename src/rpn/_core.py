# Copyright (c) 2025 Nicholas Butterly
"""Core Reverse Polish Notation evaluation utilities."""

from __future__ import annotations

import decimal
import re
from collections.abc import Callable
from decimal import Context, Decimal
from enum import Enum
from typing import Final, TypeAlias

NumberToken: TypeAlias = str
Stack: TypeAlias = list[Decimal]
BinaryOperatorFunc: TypeAlias = Callable[[Decimal, Decimal], Decimal]
UnaryOperatorFunc: TypeAlias = Callable[[Decimal], Decimal | int]
MIN_BINARY_OPERANDS: Final[int] = 2
MIN_UNARY_OPERANDS: Final[int] = 1

_NUMBER_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"""(?x)
    ^-?                     # optional leading minus sign
    (?:\d+\.?\d*|\.\d+)     # decimal literal with optional leading digits
    (?:[eE][+-]?\d+)?$      # optional exponent
    """,
)


class RPNError(Exception):
    """Domain-specific error raised for invalid Reverse Polish Notation input."""

    def __init__(self, message: str) -> None:
        """Store an immutable error message."""
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        """Return the human-readable error message.

        Returns
        -------
        str
            The stored exception message.

        """
        return self.message


class BinaryOperatorSymbol(str, Enum):
    """String enumerations representing supported binary operator symbols."""

    ADD = "+"
    SUBTRACT = "-"
    MULTIPLY = "*"
    TRUE_DIVIDE = "/"
    MODULO = "%"
    POWER = "**"
    FLOOR_DIVIDE = "//"


class UnaryOperatorSymbol(str, Enum):
    """String enumerations representing supported unary operator symbols."""

    ABSOLUTE = "abs"
    SQRT = "sqrt"
    CEIL = "ceil"
    FLOOR = "floor"


_BINARY_OPERATOR_FUNCTIONS: Final[dict[BinaryOperatorSymbol, BinaryOperatorFunc]] = {
    BinaryOperatorSymbol.ADD: Decimal.__add__,
    BinaryOperatorSymbol.SUBTRACT: Decimal.__sub__,
    BinaryOperatorSymbol.MULTIPLY: Decimal.__mul__,
    BinaryOperatorSymbol.TRUE_DIVIDE: Decimal.__truediv__,
    BinaryOperatorSymbol.MODULO: Decimal.__mod__,
    BinaryOperatorSymbol.POWER: Decimal.__pow__,
    BinaryOperatorSymbol.FLOOR_DIVIDE: Decimal.__floordiv__,
}

_UNARY_OPERATOR_FUNCTIONS: Final[dict[UnaryOperatorSymbol, UnaryOperatorFunc]] = {
    UnaryOperatorSymbol.ABSOLUTE: Decimal.__abs__,
    UnaryOperatorSymbol.SQRT: Decimal.sqrt,
    UnaryOperatorSymbol.CEIL: Decimal.__ceil__,
    UnaryOperatorSymbol.FLOOR: Decimal.__floor__,
}

# Public dictionaries that maintain backwards compatibility with the legacy library.
binary_ops: Final[dict[str, BinaryOperatorFunc]] = {
    symbol.value: func for (symbol, func) in _BINARY_OPERATOR_FUNCTIONS.items()
}
unary_ops: Final[dict[str, UnaryOperatorFunc]] = {
    symbol.value: func for (symbol, func) in _UNARY_OPERATOR_FUNCTIONS.items()
}


def solve_rpn(equation: str, *, context: Context | None = None) -> Decimal:
    """Evaluate an arithmetic expression written in Reverse Polish Notation (RPN).

    Parameters
    ----------
    equation:
        The whitespace-delimited RPN expression to evaluate.
    context:
        Optional decimal context that will be used for all intermediate
        computations. If omitted, the current global context is used.

    Returns
    -------
    Decimal
        The final value residing at the top of the evaluation stack.

    Raises
    ------
    RPNError
        Raised when the expression contains invalid tokens or lacks the
        appropriate number of operands for an operator.

    """
    tokens = _tokenize(equation)
    stack: Stack = []
    decimal_context = context or decimal.getcontext()

    with decimal.localcontext(decimal_context):
        for token in tokens:
            if _is_number(token):
                stack.append(_to_decimal(token))
                continue

            if token in binary_ops:
                _apply_binary_operator(stack, token)
                continue

            if token in unary_ops:
                _apply_unary_operator(stack, token)
                continue

            message = f"Unknown identifier '{token}'"
            raise RPNError(message)

        if len(stack) != 1:
            remaining = ", ".join(str(item) for item in stack)
            message = (
                "Expression did not resolve to a single value "
                f"(remaining stack: {remaining})"
            )
            raise RPNError(message)

        return stack[0]


def _tokenize(equation: str) -> list[NumberToken]:
    """Split the expression into meaningful tokens while rejecting empty input.

    Returns
    -------
    list[str]
        The whitespace-delimited tokens extracted from the equation.

    Raises
    ------
    RPNError
        Raised when the input expression is empty or only whitespace.

    """
    if not equation or not equation.strip():
        message = "Expression must contain at least one token."
        raise RPNError(message)
    return [token for token in re.split(r"\s+", equation.strip()) if token]


def _is_number(token: NumberToken) -> bool:
    """Return True when the token resembles a valid decimal literal.

    Returns
    -------
    bool
        True when the token matches the numeric pattern, False otherwise.

    """
    return bool(_NUMBER_PATTERN.match(token))


def _to_decimal(token: NumberToken) -> Decimal:
    """Convert a numeric token into a Decimal while surfacing invalid literals.

    Returns
    -------
    Decimal
        The parsed decimal value for the token.

    Raises
    ------
    RPNError
        Raised when the token represents an invalid decimal literal.

    """
    try:
        return Decimal(token)
    except decimal.InvalidOperation as exc:  # pragma: no cover
        message = f"Token '{token}' is not a valid decimal literal."
        raise RPNError(message) from exc


def _apply_binary_operator(stack: Stack, operator: str) -> None:
    """Apply a binary operator to the top-most stack operands.

    Raises
    ------
    RPNError
        Raised when insufficient operands are available.

    """
    if len(stack) < MIN_BINARY_OPERANDS:
        message = f"Too few arguments for operator '{operator}'"
        raise RPNError(message)

    right = stack.pop()
    left = stack.pop()

    result = binary_ops[operator](left, right)
    stack.append(result)


def _apply_unary_operator(stack: Stack, operator: str) -> None:
    """Apply a unary operator to the top-most stack operand.

    Raises
    ------
    RPNError
        Raised when no operands are available.

    """
    if len(stack) < MIN_UNARY_OPERANDS:
        message = f"Too few arguments for operator '{operator}'"
        raise RPNError(message)

    operand = stack.pop()
    result = unary_ops[operator](operand)
    stack.append(result if isinstance(result, Decimal) else Decimal(result))


__all__ = [
    "BinaryOperatorSymbol",
    "RPNError",
    "UnaryOperatorSymbol",
    "binary_ops",
    "solve_rpn",
    "unary_ops",
]
