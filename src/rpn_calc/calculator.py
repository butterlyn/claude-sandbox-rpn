"""Core calculator functionality for the RPN Calculator.

This module provides the main solve_rpn function that evaluates
Reverse Polish Notation expressions.
"""

from __future__ import annotations

import decimal
import re
from decimal import Decimal
from typing import TYPE_CHECKING

from rpn_calc.exceptions import (
    EmptyExpressionError,
    ExcessOperandsError,
    InsufficientOperandsError,
    UnknownOperatorError,
)
from rpn_calc.operators import (
    get_binary_operator,
    get_unary_operator,
    is_binary_operator,
    is_unary_operator,
)

if TYPE_CHECKING:
    from collections.abc import Sequence

# Regular expression for matching valid numbers
# Matches optional minus sign, optional digits, optional decimal point, required digits
_NUMBER_PATTERN: re.Pattern[str] = re.compile(
    r"""
    ^                   # Start of string
    -?                  # Optional minus sign
    \d*                 # Zero or more digits (before decimal)
    \.?                 # Optional decimal point
    \d+                 # One or more digits (required)
    $                   # End of string
    """,
    re.VERBOSE,
)


def _is_number(token: str) -> bool:
    """Check if a token represents a valid number.

    Parameters
    ----------
    token : str
        The token to check.

    Returns
    -------
    bool
        True if the token is a valid number, False otherwise.

    Examples
    --------
    >>> _is_number("123")
    True
    >>> _is_number("-3.14")
    True
    >>> _is_number(".5")
    True
    >>> _is_number("abc")
    False
    """
    return bool(_NUMBER_PATTERN.match(token))


def _tokenize(expression: str) -> list[str]:
    """Split an expression into tokens.

    Parameters
    ----------
    expression : str
        The RPN expression to tokenize.

    Returns
    -------
    list[str]
        A list of tokens (numbers and operators).

    Examples
    --------
    >>> _tokenize("3 4 +")
    ['3', '4', '+']
    >>> _tokenize("  1   2   3  ")
    ['1', '2', '3']
    """
    return re.split(r"\s+", expression.strip())


def solve_rpn(
    expression: str,
    context: decimal.Context | None = None,
) -> Decimal:
    """Solve an arithmetic expression in Reverse Polish Notation.

    Evaluates the given RPN expression and returns the result as a Decimal.
    The expression should consist of numbers and operators separated by
    whitespace.

    Parameters
    ----------
    expression : str
        The RPN expression to evaluate. Numbers and operators should be
        separated by whitespace.
    context : decimal.Context | None, optional
        The decimal context to use for arithmetic operations.
        If None, uses a context with maximum precision limits.
        Default is None.

    Returns
    -------
    Decimal
        The result of evaluating the expression.

    Raises
    ------
    RPNError
        Base exception for all RPN-related errors.
    EmptyExpressionError
        If the expression is empty or contains only whitespace.
    UnknownOperatorError
        If an unknown operator or identifier is encountered.
    InsufficientOperandsError
        If an operator does not have enough operands on the stack.
    ExcessOperandsError
        If there are unused operands after evaluation.
    decimal.DivisionByZero
        If division by zero is attempted.
    decimal.InvalidOperation
        If an invalid operation is attempted (e.g., sqrt of negative).
    decimal.Overflow
        If a result exceeds the maximum representable value.

    Examples
    --------
    Basic arithmetic:

    >>> solve_rpn("3 4 +")
    Decimal('7')
    >>> solve_rpn("10 3 -")
    Decimal('7')
    >>> solve_rpn("6 7 *")
    Decimal('42')
    >>> solve_rpn("15 3 /")
    Decimal('5')

    Complex expressions:

    >>> solve_rpn("3.4 -3 abs + 100 sqrt -")
    Decimal('3.6')
    >>> solve_rpn("2 3 ** 1 -")
    Decimal('7')

    Using unary operators:

    >>> solve_rpn("-5 abs")
    Decimal('5')
    >>> solve_rpn("16 sqrt")
    Decimal('4')

    Notes
    -----
    The implementation uses the Decimal type for precise arithmetic.
    The order of operands for binary operators follows standard RPN
    convention: the first operand pushed is the left operand.

    For example, "10 3 -" computes 10 - 3 = 7, not 3 - 10.
    """
    # Set up decimal context
    if context is None:
        # Use a context with maximum precision limits
        context = decimal.Context(
            prec=decimal.MAX_PREC,
            Emax=decimal.MAX_EMAX,
            Emin=decimal.MIN_EMIN,
        )

    # Apply the context
    decimal.setcontext(context)

    # Tokenize the expression
    stripped = expression.strip()
    if not stripped:
        raise EmptyExpressionError

    tokens = _tokenize(stripped)

    # Filter out empty tokens (in case of multiple spaces)
    tokens = [t for t in tokens if t]

    if not tokens:
        raise EmptyExpressionError

    # Process tokens using a stack
    stack: list[Decimal] = []

    for token in tokens:
        if _is_number(token):
            # Push number onto stack
            stack.append(Decimal(token))
        elif is_binary_operator(token):
            # Binary operator: pop two operands
            if len(stack) < 2:
                raise InsufficientOperandsError(
                    token,
                    required=2,
                    available=len(stack),
                )

            # Pop in reverse order (second operand first)
            b = stack.pop()
            a = stack.pop()

            # Get and apply the operator
            op_func = get_binary_operator(token)
            if op_func is None:  # pragma: no cover
                # This should never happen due to is_binary_operator check
                raise UnknownOperatorError(token)

            result = op_func(a, b)
            stack.append(result)
        elif is_unary_operator(token):
            # Unary operator: pop one operand
            if len(stack) < 1:
                raise InsufficientOperandsError(
                    token,
                    required=1,
                    available=0,
                )

            operand = stack.pop()

            # Get and apply the operator
            op_func = get_unary_operator(token)
            if op_func is None:  # pragma: no cover
                # This should never happen due to is_unary_operator check
                raise UnknownOperatorError(token)

            result = op_func(operand)
            stack.append(result)
        else:
            # Unknown token
            raise UnknownOperatorError(token)

    # Check for excess operands
    if len(stack) > 1:
        remaining = [str(x) for x in stack]
        raise ExcessOperandsError(remaining)

    # Return the single result
    return stack[0]


def validate_expression(expression: str) -> tuple[bool, str | None]:
    """Validate an RPN expression without evaluating it.

    This function checks if an expression is syntactically valid
    (all tokens are valid numbers or operators) but does not check
    if the operand counts are correct for full evaluation.

    Parameters
    ----------
    expression : str
        The RPN expression to validate.

    Returns
    -------
    tuple[bool, str | None]
        A tuple of (is_valid, error_message). If valid, error_message is None.

    Examples
    --------
    >>> validate_expression("3 4 +")
    (True, None)
    >>> validate_expression("3 foo +")
    (False, "Unknown identifier 'foo'")
    >>> validate_expression("")
    (False, 'Expression is empty')
    """
    stripped = expression.strip()
    if not stripped:
        return False, "Expression is empty"

    tokens = _tokenize(stripped)
    tokens = [t for t in tokens if t]

    if not tokens:
        return False, "Expression is empty"

    for token in tokens:
        is_valid_token = (
            _is_number(token) or is_binary_operator(token) or is_unary_operator(token)
        )
        if not is_valid_token:
            return False, f"Unknown identifier '{token}'"

    return True, None


def get_supported_operators() -> tuple[Sequence[str], Sequence[str]]:
    """Get lists of all supported operators.

    Returns
    -------
    tuple[Sequence[str], Sequence[str]]
        A tuple of (binary_operators, unary_operators) where each is
        a sequence of operator symbols.

    Examples
    --------
    >>> binary, unary = get_supported_operators()
    >>> "+" in binary
    True
    >>> "sqrt" in unary
    True
    """
    from rpn_calc.operators import BINARY_OPERATORS, UNARY_OPERATORS

    return tuple(BINARY_OPERATORS.keys()), tuple(UNARY_OPERATORS.keys())
