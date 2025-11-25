"""Custom exceptions for the RPN library.

This module defines custom exceptions raised during RPN expression parsing
and evaluation.
"""


class RPNError(Exception):
    """Exception raised for RPN input errors.

    This exception is raised when an RPN expression is malformed or contains
    invalid tokens.

    Parameters
    ----------
    message : str
        A descriptive error message explaining the cause of the error.

    Attributes
    ----------
    message : str
        The error message associated with this exception.

    Examples
    --------
    >>> from rpn_experimental import RPNError
    >>> raise RPNError("Too few arguments for operator '+'")
    Traceback (most recent call last):
        ...
    rpn_experimental.exceptions.RPNError: Too few arguments for operator '+'

    """

    def __init__(self, message: str) -> None:
        """Initialize the RPNError with a message.

        Parameters
        ----------
        message : str
            A descriptive error message.

        """
        super().__init__(message)
        self.message = message

    def __str__(self) -> str:
        """Return the error message.

        Returns
        -------
        str
            The error message associated with this exception.

        """
        return self.message
