"""Operators module for RPN calculator.

This module defines the supported operators and the logic to evaluate them.
"""
import math
import operator
from collections.abc import Callable
from enum import Enum

from modern_rpn.exceptions import RPNZeroDivisionError


class Operator(str, Enum):
    """Enum representing supported mathematical operators."""

    ADD = "+"
    SUBTRACT = "-"
    MULTIPLY = "*"
    DIVIDE = "/"
    POWER = "^"
    MODULO = "%"
    FLOOR_DIV = "//"


def _safe_div(a: float, b: float) -> float:
    if b == 0:
        msg = "Division by zero"
        raise RPNZeroDivisionError(msg)
    return a / b


def _safe_mod(a: float, b: float) -> float:
    if b == 0:
        msg = "Modulo by zero"
        raise RPNZeroDivisionError(msg)
    return a % b


def _safe_floor_div(a: float, b: float) -> float:
    if b == 0:
        msg = "Floor division by zero"
        raise RPNZeroDivisionError(msg)
    return a // b


_OPERATIONS: dict[Operator, Callable[[float, float], float]] = {
    Operator.ADD: operator.add,
    Operator.SUBTRACT: operator.sub,
    Operator.MULTIPLY: operator.mul,
    Operator.DIVIDE: _safe_div,
    Operator.POWER: math.pow,
    Operator.MODULO: _safe_mod,
    Operator.FLOOR_DIV: _safe_floor_div,
}


def evaluate_operator(op: Operator, a: float, b: float) -> float:
    """Evaluate a binary operation.

    Parameters
    ----------
    op : Operator
        The operator to apply.
    a : float
        The first operand (left side).
    b : float
        The second operand (right side).

    Returns
    -------
    float
        The result of the operation.

    Raises
    ------
    RPNZeroDivisionError
        If division by zero is attempted.

    """
    func = _OPERATIONS.get(op)
    if func is None:
        msg = f"Operator {op} not implemented"
        raise NotImplementedError(msg)
    return func(a, b)
