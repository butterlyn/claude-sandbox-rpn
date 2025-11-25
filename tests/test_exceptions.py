"""Tests for the RPNError exception class."""

import pytest

from rpn_experimental import RPNError


class TestRPNError:
    """Tests for the RPNError exception class."""

    def test_init_stores_message(self) -> None:
        """RPNError should store the message passed to __init__."""
        # Arrange
        message = "Test error message"

        # Act
        error = RPNError(message)

        # Assert
        assert error.message == message

    def test_str_returns_message(self) -> None:
        """RPNError.__str__ should return the stored message."""
        # Arrange
        message = "Test error message"
        error = RPNError(message)

        # Act
        result = str(error)

        # Assert
        assert result == message

    def test_repr_contains_message(self) -> None:
        """RPNError repr should include the error message."""
        # Arrange
        message = "Test error message"
        error = RPNError(message)

        # Act
        result = repr(error)

        # Assert
        assert message in result

    def test_is_exception_subclass(self) -> None:
        """RPNError should be a subclass of Exception."""
        # Act & Assert
        assert issubclass(RPNError, Exception)

    def test_can_be_raised_and_caught(self) -> None:
        """RPNError should be raisable and catchable."""
        # Arrange
        message = "This is an error"

        # Act & Assert
        with pytest.raises(RPNError) as exc_info:
            raise RPNError(message)

        assert str(exc_info.value) == message

    def test_can_be_caught_as_exception(self) -> None:
        """RPNError should be catchable as a generic Exception."""
        # Arrange
        message = "Generic catch test"

        # Act & Assert
        with pytest.raises(RPNError) as exc_info:
            raise RPNError(message)

        # Verify it's also an instance of Exception (inheritance)
        assert isinstance(exc_info.value, Exception)

    @pytest.mark.parametrize(
        "message",
        [
            "",
            "Simple message",
            "Too few arguments for operator '+'",
            "Unknown identifier 'xyz'",
            "No remaining operator(s) for numbers 1, 2, 3",
            "Message with special chars: !@#$%^&*()",
            "Message with unicode: \u2603 \u2764 \u2708",
        ],
        ids=[
            "empty_message",
            "simple_message",
            "too_few_arguments",
            "unknown_identifier",
            "no_remaining_operators",
            "special_characters",
            "unicode_characters",
        ],
    )
    def test_various_message_types(self, message: str) -> None:
        """RPNError should handle various message string types correctly."""
        # Arrange & Act
        error = RPNError(message)

        # Assert
        assert error.message == message
        assert str(error) == message

    def test_message_attribute_is_string(self) -> None:
        """RPNError.message attribute should always be a string."""
        # Arrange
        message = "Test message"

        # Act
        error = RPNError(message)

        # Assert
        assert isinstance(error.message, str)

    def test_args_contains_message(self) -> None:
        """RPNError.args should contain the error message."""
        # Arrange
        message = "Test message for args"

        # Act
        error = RPNError(message)

        # Assert
        assert message in error.args
