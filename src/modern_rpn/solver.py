"""Solver module for RPN expressions.

This module provides the main functionality to solve RPN expressions.
"""
from modern_rpn.exceptions import (
    EmptyExpressionError,
    InvalidTokenError,
    NotEnoughOperandsError,
    StackError,
)
from modern_rpn.operators import Operator, evaluate_operator

MIN_OPERANDS = 2


def solve(expression: str) -> float:
    """Solve a Reverse Polish Notation expression.

    Parameters
    ----------
    expression : str
        The RPN expression to solve. Tokens are space-separated.

    Returns
    -------
    float
        The result of the expression.

    Raises
    ------
    MalformedExpressionError
        If the expression is invalid.
    RPNZeroDivisionError
        If the expression involves division by zero.

    """
    if not expression or not expression.strip():
        raise EmptyExpressionError

    tokens = expression.split()
    stack: list[float] = []

    for token in tokens:
        # check if token is an operator
        try:
            op = Operator(token)
            # It is an operator
            if len(stack) < MIN_OPERANDS:
                raise NotEnoughOperandsError(token)

            b = stack.pop()
            a = stack.pop()

            # Evaluate
            result = evaluate_operator(op, a, b)
            stack.append(result)
            continue
        except ValueError:
            # Not an operator, try to parse as number
            pass

        try:
            value = float(token)
            stack.append(value)
        except ValueError as err:
            raise InvalidTokenError(token) from err

    if len(stack) != 1:
        raise StackError(len(stack))

    return stack[0]
