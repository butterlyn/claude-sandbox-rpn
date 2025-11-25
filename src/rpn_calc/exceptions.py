"""Custom exceptions for the RPN calculator library.

This module defines the custom exception hierarchy used throughout
the RPN calculator library.
"""

from __future__ import annotations


class RPNError(Exception):
    """Exception raised for invalid RPN input or evaluation errors.

    Parameters
    ----------
    message : str
        A human-readable description of the error.

    Attributes
    ----------
    message : str
        The error message describing what went wrong.

    Examples
    --------
    >>> raise RPNError("Too few arguments for operator '+'")
    Traceback (most recent call last):
        ...
    rpn_calc.exceptions.RPNError: Too few arguments for operator '+'
    """

    def __init__(self, message: str) -> None:
        """Initialize the RPNError with a message.

        Parameters
        ----------
        message : str
            A human-readable description of the error.
        """
        self.message = message
        super().__init__(message)

    def __str__(self) -> str:
        """Return the string representation of the error.

        Returns
        -------
        str
            The error message.
        """
        return self.message

    def __repr__(self) -> str:
        """Return the detailed representation of the error.

        Returns
        -------
        str
            A string representation suitable for debugging.
        """
        return f"{self.__class__.__name__}({self.message!r})"
