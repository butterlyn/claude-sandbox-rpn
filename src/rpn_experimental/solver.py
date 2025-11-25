"""RPN expression solver.

This module provides the main solve_rpn function for evaluating Reverse Polish
Notation expressions.
"""

import decimal
import re
from decimal import Decimal

from rpn_experimental.exceptions import RPNError
from rpn_experimental.operators import (
    BinaryOperator,
    UnaryOperator,
    get_binary_operators,
    get_unary_operators,
)

# Set outer limits for exponents to their maximum values
decimal.DefaultContext.Emax = decimal.MAX_EMAX
decimal.DefaultContext.Emin = decimal.MIN_EMIN

# Regular expression representing a valid number (integer or decimal, with optional
# leading minus sign)
_NUMBER_PATTERN = re.compile(
    r"""
    ^                # Start of string
    -?               # Optional minus sign
    \d*              # Zero or more digits before decimal point
    \.?              # Optional decimal point
    \d+              # One or more digits after decimal point (or as whole number)
    $                # End of string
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

    """
    return _NUMBER_PATTERN.match(token) is not None


def _process_binary_operator(
    token: str,
    stack: list[Decimal],
) -> None:
    """Process a binary operator token.

    Parameters
    ----------
    token : str
        The binary operator token.
    stack : list[Decimal]
        The operand stack.

    Raises
    ------
    RPNError
        If there are too few arguments for the operator.

    """
    if len(stack) < 2:  # noqa: PLR2004
        msg = f"Too few arguments for operator '{token}'"
        raise RPNError(msg)

    operand1 = stack.pop()
    operand2 = stack.pop()

    operator = BinaryOperator(token)
    result = operator.apply(operand1, operand2)
    stack.append(result)


def _process_unary_operator(
    token: str,
    stack: list[Decimal],
) -> None:
    """Process a unary operator token.

    Parameters
    ----------
    token : str
        The unary operator token.
    stack : list[Decimal]
        The operand stack.

    Raises
    ------
    RPNError
        If there are too few arguments for the operator.

    """
    if len(stack) < 1:
        msg = f"Too few arguments for operator '{token}'"
        raise RPNError(msg)

    operand = stack.pop()

    operator = UnaryOperator(token)
    result = operator.apply(operand)
    stack.append(result)


def _process_token(
    token: str,
    stack: list[Decimal],
    binary_ops: frozenset[str],
    unary_ops: frozenset[str],
) -> None:
    """Process a single token in an RPN expression.

    Parameters
    ----------
    token : str
        The token to process.
    stack : list[Decimal]
        The operand stack.
    binary_ops : frozenset[str]
        Set of binary operator tokens.
    unary_ops : frozenset[str]
        Set of unary operator tokens.

    Raises
    ------
    RPNError
        If the token is invalid or there are insufficient arguments.

    """
    if _is_number(token):
        stack.append(Decimal(token))
    elif token in binary_ops:
        _process_binary_operator(token, stack)
    elif token in unary_ops:
        _process_unary_operator(token, stack)
    else:
        msg = f"Unknown identifier '{token}'"
        raise RPNError(msg)


def solve_rpn(
    expression: str,
    context: decimal.Context | None = None,
) -> Decimal:
    """Solve an arithmetic expression in Reverse Polish Notation.

    This function evaluates an RPN expression using arbitrary precision decimal
    arithmetic. It supports various binary and unary operators.

    Parameters
    ----------
    expression : str
        The RPN expression to evaluate. Tokens should be separated by whitespace.
        Supports integers, decimals, and negative numbers.
    context : decimal.Context | None, optional
        The decimal context to use for arithmetic operations. If None, uses
        the default context with maximum exponent limits.

    Returns
    -------
    Decimal
        The result of evaluating the expression.

    Raises
    ------
    RPNError
        If the expression is malformed, such as:
        - Unknown identifier (unrecognized token)
        - Too few arguments for an operator
        - Leftover numbers on the stack (missing operators)

    decimal.Overflow
        If a calculation results in overflow.
    decimal.InvalidOperation
        If an invalid operation is attempted (e.g., square root of negative).
    decimal.DivisionByZero
        If division by zero is attempted.

    Examples
    --------
    Basic arithmetic:

    >>> from rpn_experimental import solve_rpn
    >>> solve_rpn("3 5 +")
    Decimal('8')
    >>> solve_rpn("10 3 -")
    Decimal('7')
    >>> solve_rpn("4 5 *")
    Decimal('20')
    >>> solve_rpn("15 3 /")
    Decimal('5')

    Complex expressions:

    >>> solve_rpn("3 4 + 5 *")  # (3 + 4) * 5
    Decimal('35')
    >>> solve_rpn("3.4 -3 abs + 100 sqrt -")
    Decimal('3.6')

    Using unary operators:

    >>> solve_rpn("-5 abs")
    Decimal('5')
    >>> solve_rpn("9 sqrt")
    Decimal('3')
    >>> solve_rpn("3.7 ceil")
    Decimal('4')
    >>> solve_rpn("3.7 floor")
    Decimal('3')

    See Also
    --------
    BinaryOperator : Available binary operators.
    UnaryOperator : Available unary operators.

    """
    # Use provided context or default context
    if context is not None:
        decimal.setcontext(context)
    else:
        decimal.setcontext(decimal.DefaultContext)

    # Cache operator sets for performance
    binary_ops = get_binary_operators()
    unary_ops = get_unary_operators()

    stack: list[Decimal] = []

    # Split expression by whitespace and process each token
    tokens = re.split(r"\s+", expression.strip())

    for token in tokens:
        if token:  # Skip empty tokens (from multiple spaces)
            _process_token(token, stack, binary_ops, unary_ops)

    # Check for leftover values on the stack
    if len(stack) > 1:
        remaining = ", ".join(str(n) for n in stack)
        msg = f"No remaining operator(s) for numbers {remaining}"
        raise RPNError(msg)

    if len(stack) == 0:
        msg = "Empty expression"
        raise RPNError(msg)

    return stack[0]


def solve_rpn_safe(
    expression: str,
    context: decimal.Context | None = None,
) -> Decimal | RPNError | decimal.DecimalException:
    """Solve an RPN expression, returning errors instead of raising them.

    This is a safer variant of solve_rpn that catches exceptions and returns
    them as values instead of raising them. Useful for batch processing.

    Parameters
    ----------
    expression : str
        The RPN expression to evaluate.
    context : decimal.Context | None, optional
        The decimal context to use for arithmetic operations.

    Returns
    -------
    Decimal | RPNError | decimal.DecimalException
        The result of the calculation, or an error if one occurred.

    Examples
    --------
    >>> from rpn_experimental.solver import solve_rpn_safe
    >>> result = solve_rpn_safe("3 5 +")
    >>> isinstance(result, Decimal)
    True
    >>> error_result = solve_rpn_safe("3 +")
    >>> isinstance(error_result, RPNError)
    True

    """
    try:
        return solve_rpn(expression, context)
    except (RPNError, decimal.DecimalException) as e:
        return e


def validate_expression(expression: str) -> tuple[bool, str | None]:
    """Validate an RPN expression without evaluating it.

    Performs a dry-run parse of the expression to check for syntax errors
    without actually computing the result.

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
    >>> from rpn_experimental.solver import validate_expression
    >>> validate_expression("3 5 +")
    (True, None)
    >>> is_valid, error = validate_expression("3 +")
    >>> is_valid
    False
    >>> error
    "Too few arguments for operator '+'"

    """
    # Cache operator sets for performance
    binary_ops = get_binary_operators()
    unary_ops = get_unary_operators()

    stack_size = 0

    # Split expression by whitespace and process each token
    tokens = re.split(r"\s+", expression.strip())

    for token in tokens:
        if not token:
            continue

        if _is_number(token):
            stack_size += 1
        elif token in binary_ops:
            if stack_size < 2:  # noqa: PLR2004
                return False, f"Too few arguments for operator '{token}'"
            stack_size -= 1  # Two operands consumed, one result produced
        elif token in unary_ops:
            if stack_size < 1:
                return False, f"Too few arguments for operator '{token}'"
            # One operand consumed, one result produced - net change is 0
        else:
            return False, f"Unknown identifier '{token}'"

    # Check for leftover values on the stack
    if stack_size > 1:
        return False, "Too many operands (missing operators)"

    if stack_size == 0:
        return False, "Empty expression"

    return True, None
