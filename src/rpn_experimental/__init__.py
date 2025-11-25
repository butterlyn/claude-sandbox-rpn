"""Reverse Polish Notation (RPN) calculator library.

A modern, type-safe implementation of a Reverse Polish Notation calculator
for Python, supporting both binary and unary operators with arbitrary precision
decimal arithmetic.

Example
-------
>>> from rpn_experimental import solve_rpn
>>> result = solve_rpn("3.4 -3 abs + 100 sqrt -")
>>> print(result)  # 3.6

"""

from rpn_experimental.exceptions import RPNError
from rpn_experimental.operators import BinaryOperator, UnaryOperator
from rpn_experimental.solver import solve_rpn, solve_rpn_safe, validate_expression

__all__ = [
    "BinaryOperator",
    "RPNError",
    "UnaryOperator",
    "solve_rpn",
    "solve_rpn_safe",
    "validate_expression",
]

__version__ = "0.1.0"
