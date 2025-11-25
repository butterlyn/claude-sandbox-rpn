"""Tests for rpn_calc.exceptions module.

This module contains unit tests for the RPNError exception class.
"""

from __future__ import annotations

import pytest

from rpn_calc.exceptions import RPNError


class TestRPNError:
    """Test suite for the RPNError exception class."""

    def test_init_stores_message(self) -> None:
        """RPNError should store the message passed to its constructor."""
        # ARRANGE
        message = "Test error message"

        # ACT
        error = RPNError(message)

        # ASSERT
        assert error.message == message

    def test_str_returns_message(self) -> None:
        """RPNError's string representation should return the message."""
        # ARRANGE
        message = "Custom error message"
        error = RPNError(message)

        # ACT
        result = str(error)

        # ASSERT
        assert result == message

    def test_repr_includes_class_name_and_message(self) -> None:
        """RPNError's repr should include class name and quoted message."""
        # ARRANGE
        message = "Error for repr"
        error = RPNError(message)

        # ACT
        result = repr(error)

        # ASSERT
        assert result == "RPNError('Error for repr')"

    def test_inherits_from_exception(self) -> None:
        """RPNError should be a subclass of Exception."""
        # ARRANGE & ACT & ASSERT
        assert issubclass(RPNError, Exception)

    def test_can_be_raised_and_caught(self) -> None:
        """RPNError should be raisable and catchable."""
        # ARRANGE
        message = "Raised error"

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            raise RPNError(message)

        assert exc_info.value.message == message

    def test_can_be_caught_as_exception(self) -> None:
        """RPNError should be catchable as a generic Exception."""
        # ARRANGE
        message = "Generic catch test"

        # ACT & ASSERT
        with pytest.raises(Exception) as exc_info:
            raise RPNError(message)

        assert isinstance(exc_info.value, RPNError)

    @pytest.mark.parametrize(
        "message",
        [
            pytest.param("", id="empty_message"),
            pytest.param("Simple message", id="simple_message"),
            pytest.param("Message with 'quotes'", id="message_with_quotes"),
            pytest.param("Message with\nnewline", id="message_with_newline"),
            pytest.param("Message with special chars: !@#$%", id="special_chars"),
            pytest.param("Unicode: 日本語 émoji 🎉", id="unicode_message"),
        ],
    )
    def test_handles_various_message_formats(self, message: str) -> None:
        """RPNError should handle various message formats correctly."""
        # ARRANGE & ACT
        error = RPNError(message)

        # ASSERT
        assert error.message == message
        assert str(error) == message

    def test_args_contains_message(self) -> None:
        """RPNError's args attribute should contain the message."""
        # ARRANGE
        message = "Test for args"

        # ACT
        error = RPNError(message)

        # ASSERT
        assert error.args == (message,)
