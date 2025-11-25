"""Custom exceptions for the RPN Calculator library.

This module defines all custom exceptions that can be raised
during RPN expression parsing and evaluation.
"""

from __future__ import annotations

import sys

# typing.override was added in Python 3.12
if sys.version_info >= (3, 12):
    from typing import override
else:
    from typing import TypeVar

    _F = TypeVar("_F")

    def override(func: _F) -> _F:
        """No-op decorator for Python < 3.12 compatibility."""
        return func


class RPNError(Exception):
    """Base exception for RPN-related errors.

    This exception is raised when an RPN expression cannot be parsed
    or evaluated due to invalid input, such as unknown operators,
    insufficient operands, or malformed expressions.

    Parameters
    ----------
    message : str
        A descriptive error message explaining what went wrong.

    Attributes
    ----------
    message : str
        The error message associated with this exception.

    Examples
    --------
    >>> raise RPNError("Unknown identifier 'foo'")
    Traceback (most recent call last):
        ...
    rpn_calc.exceptions.RPNError: Unknown identifier 'foo'
    """

    def __init__(self, message: str) -> None:
        """Initialize the RPNError with a descriptive message.

        Parameters
        ----------
        message : str
            A descriptive error message explaining what went wrong.
        """
        self.message = message
        super().__init__(message)

    @override
    def __str__(self) -> str:
        """Return the string representation of the error.

        Returns
        -------
        str
            The error message.
        """
        return self.message

    @override
    def __repr__(self) -> str:
        """Return a detailed string representation for debugging.

        Returns
        -------
        str
            A string representation including the class name and message.
        """
        return f"{self.__class__.__name__}({self.message!r})"


class InsufficientOperandsError(RPNError):
    """Exception raised when an operator has insufficient operands.

    This exception is a more specific form of RPNError that is raised
    when attempting to apply an operator but there are not enough
    values on the stack.

    Parameters
    ----------
    operator : str
        The operator that required more operands.
    required : int
        The number of operands required by the operator.
    available : int
        The number of operands actually available on the stack.

    Examples
    --------
    >>> raise InsufficientOperandsError("+", required=2, available=1)
    Traceback (most recent call last):
        ...
    rpn_calc.exceptions.InsufficientOperandsError: Too few arguments...
    """

    def __init__(self, operator: str, *, required: int, available: int) -> None:
        """Initialize the InsufficientOperandsError.

        Parameters
        ----------
        operator : str
            The operator that required more operands.
        required : int
            The number of operands required by the operator.
        available : int
            The number of operands actually available on the stack.
        """
        self.operator = operator
        self.required = required
        self.available = available
        message = (
            f"Too few arguments for operator '{operator}': "
            f"requires {required}, but only {available} available"
        )
        super().__init__(message)


class UnknownOperatorError(RPNError):
    """Exception raised when an unknown operator or identifier is encountered.

    This exception is raised when the parser encounters a token that
    is neither a valid number nor a known operator.

    Parameters
    ----------
    identifier : str
        The unknown identifier that was encountered.

    Examples
    --------
    >>> raise UnknownOperatorError("foo")
    Traceback (most recent call last):
        ...
    rpn_calc.exceptions.UnknownOperatorError: Unknown identifier 'foo'
    """

    def __init__(self, identifier: str) -> None:
        """Initialize the UnknownOperatorError.

        Parameters
        ----------
        identifier : str
            The unknown identifier that was encountered.
        """
        self.identifier = identifier
        message = f"Unknown identifier '{identifier}'"
        super().__init__(message)


class ExcessOperandsError(RPNError):
    """Exception raised when there are excess operands after evaluation.

    This exception is raised when the expression has been fully evaluated
    but there are still multiple values remaining on the stack, indicating
    that not all operands were consumed by operators.

    Parameters
    ----------
    remaining : list[str]
        The list of remaining operands as strings.

    Examples
    --------
    >>> raise ExcessOperandsError(["3", "4", "5"])
    Traceback (most recent call last):
        ...
    rpn_calc.exceptions.ExcessOperandsError: No remaining operator(s)...
    """

    def __init__(self, remaining: list[str]) -> None:
        """Initialize the ExcessOperandsError.

        Parameters
        ----------
        remaining : list[str]
            The list of remaining operands as strings.
        """
        self.remaining = remaining
        formatted = ", ".join(remaining)
        message = f"No remaining operator(s) for numbers {formatted}"
        super().__init__(message)


class EmptyExpressionError(RPNError):
    """Exception raised when an empty expression is provided.

    This exception is raised when the input expression is empty or
    contains only whitespace.

    Examples
    --------
    >>> raise EmptyExpressionError()
    Traceback (most recent call last):
        ...
    rpn_calc.exceptions.EmptyExpressionError: Expression is empty
    """

    def __init__(self) -> None:
        """Initialize the EmptyExpressionError."""
        super().__init__("Expression is empty")
