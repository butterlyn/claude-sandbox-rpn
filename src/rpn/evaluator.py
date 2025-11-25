from __future__ import annotations

from collections.abc import Callable
from decimal import (
    ROUND_CEILING,
    ROUND_FLOOR,
    Context,
    Decimal,
    InvalidOperation,
    getcontext,
    localcontext,
)
from typing import Final

BinaryOperator = Callable[[Decimal, Decimal], Decimal]
UnaryOperator = Callable[[Decimal], Decimal]


BINARY_OPERATORS: Final[dict[str, BinaryOperator]] = {
    "+": lambda lhs, rhs: lhs + rhs,
    "-": lambda lhs, rhs: lhs - rhs,
    "*": lambda lhs, rhs: lhs * rhs,
    "/": lambda lhs, rhs: lhs / rhs,
    "%": lambda lhs, rhs: lhs % rhs,
    "**": lambda lhs, rhs: lhs**rhs,
    "//": lambda lhs, rhs: lhs // rhs,
}

UNARY_OPERATORS: Final[dict[str, UnaryOperator]] = {
    "abs": lambda value: abs(value),
    "sqrt": lambda value: value.sqrt(),
    "ceil": lambda value: value.to_integral_value(rounding=ROUND_CEILING),
    "floor": lambda value: value.to_integral_value(rounding=ROUND_FLOOR),
}


class RPNError(Exception):
    """Exception raised for invalid Reverse Polish Notation expressions."""

    def __init__(self, message: str) -> None:
        super().__init__(message)
        self.message = message


def solve_rpn(equation: str, *, context: Context | None = None) -> Decimal:
    """Evaluate an expression written in Reverse Polish Notation."""

    if not isinstance(equation, str):  # pyright: ignore[reportUnnecessaryIsInstance]
        raise TypeError("equation must be a string")

    tokens = equation.split()
    if not tokens:
        raise RPNError("No equation given")

    ctx = (context.copy() if context is not None else getcontext().copy())
    stack: list[Decimal] = []

    with localcontext(ctx):
        for token in tokens:
            number = _maybe_decimal(token)
            if number is not None:
                stack.append(number)
                continue

            if operator := BINARY_OPERATORS.get(token):
                rhs = _pop_operand(stack, token)
                lhs = _pop_operand(stack, token)
                stack.append(operator(lhs, rhs))
                continue

            if operator := UNARY_OPERATORS.get(token):
                operand = _pop_operand(stack, token)
                stack.append(operator(operand))
                continue

            raise RPNError(f"Unknown identifier '{token}'")

    if len(stack) != 1:
        numbers = ", ".join(str(item) for item in stack)
        raise RPNError(f"No remaining operator(s) for numbers {numbers}")

    return stack[0]


def _maybe_decimal(token: str) -> Decimal | None:
    try:
        return Decimal(token)
    except (InvalidOperation, ValueError):
        return None


def _pop_operand(stack: list[Decimal], operator: str) -> Decimal:
    try:
        return stack.pop()
    except IndexError as exc:
        raise RPNError(f"Too few arguments for operator '{operator}'") from exc
