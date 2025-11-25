"""Exceptions for the RPN calculator library.

This module defines the custom exceptions used throughout the library.
"""

class RPNError(Exception):
    """Base exception for RPN library errors.

    All custom exceptions in this library inherit from this class.
    """


class RPNZeroDivisionError(RPNError):
    """Raised when division by zero is attempted.

    This includes standard division, floor division, and modulo operations
    where the divisor is zero.
    """


class MalformedExpressionError(RPNError):
    """Raised when an RPN expression is malformed.

    This can happen if there are too many operands, too few operands for an
    operator, or invalid tokens.
    """


class InvalidTokenError(MalformedExpressionError):
    """Raised when a token cannot be parsed."""

    def __init__(self, token: str) -> None:
        """Initialize the exception with the invalid token."""
        super().__init__(f"Invalid token: '{token}'")


class NotEnoughOperandsError(MalformedExpressionError):
    """Raised when there are not enough operands for an operator."""

    def __init__(self, operator: str) -> None:
        """Initialize the exception with the operator."""
        super().__init__(f"Not enough operands for operator '{operator}'")


class EmptyExpressionError(MalformedExpressionError):
    """Raised when the expression is empty."""

    def __init__(self) -> None:
        """Initialize the exception."""
        super().__init__("Expression is empty")


class StackError(MalformedExpressionError):
    """Raised when the stack has an invalid state after evaluation."""

    def __init__(self, count: int) -> None:
        """Initialize the exception with the stack count."""
        super().__init__(
            f"Expression resulted in {count} values on stack, expected 1"
        )
