"""RPN Calculator - A modern Reverse Polish Notation calculator library.

This library provides functionality to evaluate mathematical expressions
written in Reverse Polish Notation (RPN), also known as postfix notation.

Main Features
-------------
- Evaluate RPN expressions with arbitrary precision using Decimal
- Support for common binary operators: +, -, *, /, %, **, //
- Support for unary operators: abs, sqrt, ceil, floor
- Custom decimal context support for precision control
- Comprehensive error handling with descriptive messages

Quick Start
-----------
>>> from rpn_calc import solve_rpn
>>> solve_rpn("3 4 +")
Decimal('7')
>>> solve_rpn("2 3 4 + *")  # 2 * (3 + 4)
Decimal('14')
>>> solve_rpn("-5 abs 10 sqrt +")  # abs(-5) + sqrt(10)
Decimal('8.162277660168379331998893544')

API Reference
-------------
solve_rpn(equation, context=None)
    Evaluate an RPN expression.

RPNError
    Exception raised for invalid RPN input.

BinaryOperator
    Enum of supported binary operators.

UnaryOperator
    Enum of supported unary operators.
"""

from __future__ import annotations

from rpn_calc.exceptions import RPNError
from rpn_calc.operators import BinaryOperator, UnaryOperator, get_all_operators
from rpn_calc.rpn import solve_rpn

__all__ = [
    "BinaryOperator",
    "RPNError",
    "UnaryOperator",
    "get_all_operators",
    "solve_rpn",
]

__version__ = "0.1.0"
