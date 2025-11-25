"""RPN Calculator - A modern Python library for Reverse Polish Notation.

This library provides a clean, type-safe API for evaluating arithmetic
expressions in Reverse Polish Notation (RPN).

Examples
--------
Basic usage:

>>> from rpn_calc import solve_rpn
>>> solve_rpn("3 4 +")
Decimal('7')
>>> solve_rpn("3.4 -3 abs + 100 sqrt -")
Decimal('3.6')

Error handling:

>>> from rpn_calc import solve_rpn, RPNError
>>> try:
...     solve_rpn("3 +")  # Missing operand
... except RPNError as e:
...     print(e)
Too few arguments for operator '+': requires 2, but only 1 available

Notes
-----
The library uses Python's decimal.Decimal for precise arithmetic.
All operators from the original python-rpn library are supported:

Binary operators: +, -, *, /, %, //, **
Unary operators: abs, sqrt, ceil, floor
"""

from __future__ import annotations

from rpn_calc.calculator import (
    get_supported_operators,
    solve_rpn,
    validate_expression,
)
from rpn_calc.exceptions import (
    EmptyExpressionError,
    ExcessOperandsError,
    InsufficientOperandsError,
    RPNError,
    UnknownOperatorError,
)
from rpn_calc.operators import (
    BinaryOperator,
    UnaryOperator,
)

__version__ = "1.0.0"

__all__ = [
    "BinaryOperator",
    "EmptyExpressionError",
    "ExcessOperandsError",
    "InsufficientOperandsError",
    "RPNError",
    "UnaryOperator",
    "UnknownOperatorError",
    "__version__",
    "get_supported_operators",
    "solve_rpn",
    "validate_expression",
]
