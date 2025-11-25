"""Reverse Polish Notation calculator for Python.

This module provides a calculator that evaluates expressions written in
Reverse Polish Notation (RPN), also known as postfix notation.

Example:
    >>> from rpn import solve_rpn
    >>> solve_rpn("3 4 +")
    Decimal('7')
    >>> solve_rpn("3 4 + 2 *")
    Decimal('14')
"""

from rpn.calculator import RPNError, solve_rpn
from rpn.operators import BinaryOperator, UnaryOperator

__all__ = [
    "BinaryOperator",
    "RPNError",
    "UnaryOperator",
    "solve_rpn",
]

__version__ = "0.1.0"
