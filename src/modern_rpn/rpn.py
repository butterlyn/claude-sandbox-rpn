"""Core Reverse Polish Notation evaluation utilities."""

from __future__ import annotations

import decimal
import re
from collections.abc import Callable
from decimal import Context, Decimal, getcontext, localcontext
from enum import Enum
from typing import Final

__all__ = ["BinaryOperator", "RPNError", "UnaryOperator", "solve_rpn"]

BinaryOperation = Callable[[Decimal, Decimal], Decimal]
UnaryOperation = Callable[[Decimal], Decimal]

_NUMBER_PATTERN: Final[re.Pattern[str]] = re.compile(
    r"""
    -?                  # optional minus sign
    (?:\d+\.\d*|\d*\.\d+|\d+)  # decimal forms
    (?:[eE][+-]?\d+)?   # optional exponent
    """,
    re.VERBOSE,
)
_WHITESPACE_PATTERN: Final[re.Pattern[str]] = re.compile(r"\s+")

_EMPTY_EXPRESSION_ERROR: Final[str] = "Expression must contain at least one token."
_UNKNOWN_IDENTIFIER_TEMPLATE: Final[str] = "Unknown identifier '{token}'."
_LEFTOVER_VALUES_TEMPLATE: Final[str] = "No remaining operator(s) for numbers {values}."
_TOO_FEW_ARGUMENTS_TEMPLATE: Final[str] = "Too few arguments for operator '{token}'."

_MIN_BINARY_OPERANDS: Final[int] = 2
_MIN_UNARY_OPERANDS: Final[int] = 1


def _create_default_context() -> Context:
    """Return an application-specific decimal context."""
    base_context = getcontext().copy()
    return Context(
        prec=base_context.prec,
        rounding=base_context.rounding,
        Emin=decimal.MIN_EMIN,
        Emax=decimal.MAX_EMAX,
        capitals=base_context.capitals,
        clamp=base_context.clamp,
        traps=base_context.traps.copy(),
    )


_DEFAULT_CONTEXT: Final[Context] = _create_default_context()


class RPNError(ValueError):
    """Raised when an RPN expression cannot be evaluated."""

    def __init__(self, message: str) -> None:
        """Store a human readable error message."""
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        """Return the message for backward compatibility with legacy API."""
        return self.message


class _StringEnum(str, Enum):
    """Helper mixin that ensures values behave like plain strings."""

    def __str__(self) -> str:
        """Return the raw string value."""
        return str(self.value)


class BinaryOperator(_StringEnum):
    """Supported binary operations for the evaluator."""

    ADD = "+"
    SUBTRACT = "-"
    MULTIPLY = "*"
    TRUE_DIVIDE = "/"
    MODULO = "%"
    POWER = "**"
    FLOOR_DIVIDE = "//"

    def apply(self, left: Decimal, right: Decimal) -> Decimal:
        """Apply the underlying operation to two operands."""
        operation = _BINARY_FUNCTIONS[self]
        return operation(left, right)


class UnaryOperator(_StringEnum):
    """Supported unary operations for the evaluator."""

    ABSOLUTE = "abs"
    SQUARE_ROOT = "sqrt"
    CEILING = "ceil"
    FLOOR = "floor"

    def apply(self, operand: Decimal) -> Decimal:
        """Apply the unary operation to a single operand."""
        operation = _UNARY_FUNCTIONS[self]
        return operation(operand)


_BINARY_FUNCTIONS: Final[dict[BinaryOperator, BinaryOperation]] = {
    BinaryOperator.ADD: lambda left, right: left + right,
    BinaryOperator.SUBTRACT: lambda left, right: left - right,
    BinaryOperator.MULTIPLY: lambda left, right: left * right,
    BinaryOperator.TRUE_DIVIDE: lambda left, right: left / right,
    BinaryOperator.MODULO: lambda left, right: left % right,
    BinaryOperator.POWER: lambda left, right: left**right,
    BinaryOperator.FLOOR_DIVIDE: lambda left, right: left // right,
}

_UNARY_FUNCTIONS: Final[dict[UnaryOperator, UnaryOperation]] = {
    UnaryOperator.ABSOLUTE: lambda operand: abs(operand),
    UnaryOperator.SQUARE_ROOT: lambda operand: operand.sqrt(),
    UnaryOperator.CEILING: lambda operand: operand.to_integral_value(
        rounding=decimal.ROUND_CEILING
    ),
    UnaryOperator.FLOOR: lambda operand: operand.to_integral_value(
        rounding=decimal.ROUND_FLOOR
    ),
}

_BINARY_BY_SYMBOL: Final[dict[str, BinaryOperator]] = {
    operator.value: operator for operator in BinaryOperator
}
_UNARY_BY_SYMBOL: Final[dict[str, UnaryOperator]] = {
    operator.value: operator for operator in UnaryOperator
}


def solve_rpn(expression: str, *, context: Context | None = None) -> Decimal:
    """
    Evaluate an arithmetic expression written in Reverse Polish Notation.

    Parameters
    ----------
    expression:
        Expression written using whitespace separated tokens.
    context:
        Optional ``decimal.Context`` used for evaluation. When omitted, a context
        mirroring the legacy library defaults is used.

    Returns
    -------
    Decimal
        The computed value of the expression.

    Raises
    ------
    RPNError
        Raised when the token stream is invalid or does not reduce to a single value.
    decimal.ArithmeticError
        Propagated for arithmetic domain issues (e.g., division by zero).
    """
    tokens = _tokenize(expression)
    if not tokens:
        raise RPNError(_EMPTY_EXPRESSION_ERROR)

    working_context = context.copy() if context is not None else _DEFAULT_CONTEXT.copy()
    stack: list[Decimal] = []

    with localcontext(working_context) as active_context:
        for token in tokens:
            if _NUMBER_PATTERN.fullmatch(token):
                stack.append(active_context.create_decimal(token))
                continue

            if _try_apply_binary(token, stack):
                continue

            if _try_apply_unary(token, stack):
                continue

            unknown_identifier_message = _UNKNOWN_IDENTIFIER_TEMPLATE.format(
                token=token
            )
            raise RPNError(unknown_identifier_message)

        if len(stack) != 1:
            remaining_values = ", ".join(map(str, stack))
            remaining_message = _LEFTOVER_VALUES_TEMPLATE.format(
                values=remaining_values
            )
            raise RPNError(remaining_message)

        return stack[0]


def _tokenize(expression: str) -> list[str]:
    """Split the expression into tokens and filter empty entries."""
    stripped = expression.strip()
    if not stripped:
        return []
    return [token for token in _WHITESPACE_PATTERN.split(stripped) if token]


def _try_apply_binary(token: str, stack: list[Decimal]) -> bool:
    """Apply a binary operator if the token is recognized."""
    operator = _BINARY_BY_SYMBOL.get(token)
    if operator is None:
        return False
    if len(stack) < _MIN_BINARY_OPERANDS:
        message = _TOO_FEW_ARGUMENTS_TEMPLATE.format(token=token)
        raise RPNError(message)
    right = stack.pop()
    left = stack.pop()
    stack.append(operator.apply(left, right))
    return True


def _try_apply_unary(token: str, stack: list[Decimal]) -> bool:
    """Apply a unary operator if the token is recognized."""
    operator = _UNARY_BY_SYMBOL.get(token)
    if operator is None:
        return False
    if len(stack) < _MIN_UNARY_OPERANDS:
        message = _TOO_FEW_ARGUMENTS_TEMPLATE.format(token=token)
        raise RPNError(message)
    operand = stack.pop()
    stack.append(operator.apply(operand))
    return True
