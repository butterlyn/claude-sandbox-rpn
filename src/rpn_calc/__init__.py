"""RPN Calc - A modern Reverse Polish Notation calculator library.

This library provides a clean API for evaluating arithmetic expressions
written in Reverse Polish Notation (RPN).

Examples
--------
>>> from rpn_calc import solve_rpn
>>> solve_rpn("3 4 +")
Decimal('7')

>>> solve_rpn("15 7 1 1 + - / 3 * 2 1 1 + + -")
Decimal('5')

"""

from __future__ import annotations

from rpn_calc.rpn import RPNError, solve_rpn

__version__ = "0.1.0"

__all__ = ["RPNError", "__version__", "solve_rpn"]
