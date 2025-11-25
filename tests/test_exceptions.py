"""Tests for rpn_calc.exceptions module.

This module contains comprehensive tests for all custom exception classes
in the RPN Calculator library.
"""

from __future__ import annotations

import pytest

from rpn_calc.exceptions import (
    EmptyExpressionError,
    ExcessOperandsError,
    InsufficientOperandsError,
    RPNError,
    UnknownOperatorError,
)


class TestRPNError:
    """Test suite for the RPNError base exception class."""

    def test_init_stores_message(self) -> None:
        """Test that __init__ stores the message correctly."""
        # ARRANGE
        message = "Test error message"

        # ACT
        error = RPNError(message)

        # ASSERT
        assert error.message == message

    def test_str_returns_message(self) -> None:
        """Test that __str__ returns the stored message."""
        # ARRANGE
        message = "Test error message"
        error = RPNError(message)

        # ACT
        result = str(error)

        # ASSERT
        assert result == message

    def test_repr_includes_class_name_and_message(self) -> None:
        """Test that __repr__ includes class name and quoted message."""
        # ARRANGE
        message = "Test error"
        error = RPNError(message)

        # ACT
        result = repr(error)

        # ASSERT
        assert result == "RPNError('Test error')"

    def test_is_exception_subclass(self) -> None:
        """Test that RPNError is a subclass of Exception."""
        # ARRANGE & ACT
        error = RPNError("test")

        # ASSERT
        assert isinstance(error, Exception)

    def test_can_be_raised_and_caught(self) -> None:
        """Test that RPNError can be raised and caught."""
        # ARRANGE
        message = "Test raise"

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            raise RPNError(message)

        assert exc_info.value.message == message

    @pytest.mark.parametrize(
        "message",
        [
            "",
            "Short",
            "A longer error message with details",
            "Message with special chars: !@#$%^&*()",
            "Message with unicode: äöü 日本語",
        ],
        ids=[
            "empty_message",
            "short_message",
            "long_message",
            "special_chars",
            "unicode",
        ],
    )
    def test_various_message_formats(self, message: str) -> None:
        """Test that various message formats are handled correctly."""
        # ARRANGE & ACT
        error = RPNError(message)

        # ASSERT
        assert error.message == message
        assert str(error) == message


class TestInsufficientOperandsError:
    """Test suite for the InsufficientOperandsError exception class."""

    def test_init_stores_all_attributes(self) -> None:
        """Test that __init__ stores operator, required, and available."""
        # ARRANGE
        operator = "+"
        required = 2
        available = 1

        # ACT
        error = InsufficientOperandsError(
            operator, required=required, available=available
        )

        # ASSERT
        assert error.operator == operator
        assert error.required == required
        assert error.available == available

    def test_message_format(self) -> None:
        """Test that the error message has the correct format."""
        # ARRANGE
        operator = "*"
        required = 2
        available = 0

        # ACT
        error = InsufficientOperandsError(
            operator, required=required, available=available
        )

        # ASSERT
        expected = (
            "Too few arguments for operator '*': requires 2, but only 0 available"
        )
        assert error.message == expected
        assert str(error) == expected

    def test_is_rpn_error_subclass(self) -> None:
        """Test that InsufficientOperandsError is a subclass of RPNError."""
        # ARRANGE & ACT
        error = InsufficientOperandsError("+", required=2, available=1)

        # ASSERT
        assert isinstance(error, RPNError)

    @pytest.mark.parametrize(
        ("operator", "required", "available"),
        [
            ("+", 2, 1),
            ("-", 2, 0),
            ("abs", 1, 0),
            ("sqrt", 1, 0),
            ("**", 2, 1),
            ("//", 2, 0),
        ],
        ids=[
            "add_one_missing",
            "subtract_two_missing",
            "abs_one_missing",
            "sqrt_one_missing",
            "power_one_missing",
            "floordiv_two_missing",
        ],
    )
    def test_various_operators(
        self, operator: str, required: int, available: int
    ) -> None:
        """Test error creation with various operators."""
        # ARRANGE & ACT
        error = InsufficientOperandsError(
            operator, required=required, available=available
        )

        # ASSERT
        assert error.operator == operator
        assert error.required == required
        assert error.available == available
        assert operator in str(error)


class TestUnknownOperatorError:
    """Test suite for the UnknownOperatorError exception class."""

    def test_init_stores_identifier(self) -> None:
        """Test that __init__ stores the identifier."""
        # ARRANGE
        identifier = "foo"

        # ACT
        error = UnknownOperatorError(identifier)

        # ASSERT
        assert error.identifier == identifier

    def test_message_format(self) -> None:
        """Test that the error message has the correct format."""
        # ARRANGE
        identifier = "unknown_op"

        # ACT
        error = UnknownOperatorError(identifier)

        # ASSERT
        expected = "Unknown identifier 'unknown_op'"
        assert error.message == expected
        assert str(error) == expected

    def test_is_rpn_error_subclass(self) -> None:
        """Test that UnknownOperatorError is a subclass of RPNError."""
        # ARRANGE & ACT
        error = UnknownOperatorError("test")

        # ASSERT
        assert isinstance(error, RPNError)

    @pytest.mark.parametrize(
        "identifier",
        [
            "foo",
            "bar123",
            "@#$",
            "",
            "very_long_identifier_name",
            "日本語",
        ],
        ids=[
            "simple_word",
            "alphanumeric",
            "special_chars",
            "empty",
            "long_identifier",
            "unicode",
        ],
    )
    def test_various_identifiers(self, identifier: str) -> None:
        """Test error creation with various identifier types."""
        # ARRANGE & ACT
        error = UnknownOperatorError(identifier)

        # ASSERT
        assert error.identifier == identifier
        assert identifier in str(error) or identifier == ""


class TestExcessOperandsError:
    """Test suite for the ExcessOperandsError exception class."""

    def test_init_stores_remaining(self) -> None:
        """Test that __init__ stores the remaining list."""
        # ARRANGE
        remaining = ["3", "4", "5"]

        # ACT
        error = ExcessOperandsError(remaining)

        # ASSERT
        assert error.remaining == remaining

    def test_message_format(self) -> None:
        """Test that the error message has the correct format."""
        # ARRANGE
        remaining = ["3", "4"]

        # ACT
        error = ExcessOperandsError(remaining)

        # ASSERT
        expected = "No remaining operator(s) for numbers 3, 4"
        assert error.message == expected
        assert str(error) == expected

    def test_is_rpn_error_subclass(self) -> None:
        """Test that ExcessOperandsError is a subclass of RPNError."""
        # ARRANGE & ACT
        error = ExcessOperandsError(["1", "2"])

        # ASSERT
        assert isinstance(error, RPNError)

    @pytest.mark.parametrize(
        "remaining",
        [
            ["1"],
            ["1", "2"],
            ["1", "2", "3"],
            ["3.14", "-2.71", "0"],
            ["-1", "-2", "-3", "-4", "-5"],
        ],
        ids=[
            "single_value",
            "two_values",
            "three_values",
            "decimal_values",
            "many_negative_values",
        ],
    )
    def test_various_remaining_lists(self, remaining: list[str]) -> None:
        """Test error creation with various remaining value lists."""
        # ARRANGE & ACT
        error = ExcessOperandsError(remaining)

        # ASSERT
        assert error.remaining == remaining
        for value in remaining:
            assert value in str(error)


class TestEmptyExpressionError:
    """Test suite for the EmptyExpressionError exception class."""

    def test_init_sets_correct_message(self) -> None:
        """Test that __init__ sets the correct error message."""
        # ARRANGE & ACT
        error = EmptyExpressionError()

        # ASSERT
        assert error.message == "Expression is empty"

    def test_str_returns_correct_message(self) -> None:
        """Test that __str__ returns the correct message."""
        # ARRANGE
        error = EmptyExpressionError()

        # ACT
        result = str(error)

        # ASSERT
        assert result == "Expression is empty"

    def test_is_rpn_error_subclass(self) -> None:
        """Test that EmptyExpressionError is a subclass of RPNError."""
        # ARRANGE & ACT
        error = EmptyExpressionError()

        # ASSERT
        assert isinstance(error, RPNError)

    def test_can_be_raised_and_caught_as_rpn_error(self) -> None:
        """Test that EmptyExpressionError can be caught as RPNError."""
        # ARRANGE & ACT & ASSERT
        with pytest.raises(RPNError):
            raise EmptyExpressionError


class TestExceptionHierarchy:
    """Test suite for verifying the exception class hierarchy."""

    @pytest.mark.parametrize(
        "exception_class",
        [
            InsufficientOperandsError,
            UnknownOperatorError,
            ExcessOperandsError,
            EmptyExpressionError,
        ],
        ids=[
            "InsufficientOperandsError",
            "UnknownOperatorError",
            "ExcessOperandsError",
            "EmptyExpressionError",
        ],
    )
    def test_all_subclasses_inherit_from_rpn_error(
        self,
        exception_class: type[RPNError],
    ) -> None:
        """Test that all custom exceptions inherit from RPNError."""
        # ARRANGE & ACT & ASSERT
        assert issubclass(exception_class, RPNError)
        assert issubclass(exception_class, Exception)

    def test_catching_base_catches_all_subclasses(self) -> None:
        """Test that catching RPNError catches all subclass instances."""
        # ARRANGE
        exceptions_to_test = [
            InsufficientOperandsError("+", required=2, available=1),
            UnknownOperatorError("foo"),
            ExcessOperandsError(["1", "2"]),
            EmptyExpressionError(),
        ]

        # ACT & ASSERT
        for exc in exceptions_to_test:
            with pytest.raises(RPNError):
                raise exc
