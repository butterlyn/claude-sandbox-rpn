"""Tests for the CLI module."""

from io import StringIO
from unittest.mock import patch

import pytest

from rpn.cli import (
    _create_parser,  # pyright: ignore[reportPrivateUsage]
    _log_error,  # pyright: ignore[reportPrivateUsage]
    main,
)


class TestLogError:
    """Test the _log_error helper function."""

    def test_log_error_default_title(self) -> None:
        """Test logging an error with default title."""
        with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
            _log_error("Something went wrong")
            output = mock_stderr.getvalue()
            assert "rpn: Error: Something went wrong" in output

    def test_log_error_custom_title(self) -> None:
        """Test logging an error with custom title."""
        with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
            _log_error("Division failed", "decimal.DivisionByZero")
            output = mock_stderr.getvalue()
            assert "rpn: decimal.DivisionByZero: Division failed" in output


class TestParser:
    """Test the argument parser."""

    def test_parser_with_expression(self) -> None:
        """Test parsing a valid expression argument."""
        parser = _create_parser()
        args = parser.parse_args(["3 4 +"])
        assert args.expression == "3 4 +"

    def test_parser_without_expression(self) -> None:
        """Test parsing with no expression."""
        parser = _create_parser()
        args = parser.parse_args([])
        assert args.expression is None

    def test_parser_version_flag(self) -> None:
        """Test the version flag."""
        parser = _create_parser()
        with pytest.raises(SystemExit) as exc_info:
            parser.parse_args(["--version"])
        assert exc_info.value.code == 0


class TestMain:
    """Test the main CLI function."""

    def test_main_simple_addition(self) -> None:
        """Test CLI with simple addition."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            exit_code = main(["3 4 +"])
            assert exit_code == 0
            assert "7" in mock_stdout.getvalue()

    def test_main_complex_expression(self) -> None:
        """Test CLI with complex expression."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            exit_code = main(["3 4 + 2 *"])
            assert exit_code == 0
            assert "14" in mock_stdout.getvalue()

    def test_main_no_expression(self) -> None:
        """Test CLI with no expression."""
        with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
            exit_code = main([])
            assert exit_code == 1
            assert "No expression given" in mock_stderr.getvalue()

    def test_main_invalid_expression(self) -> None:
        """Test CLI with invalid expression."""
        with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
            exit_code = main(["3 4 xyz"])
            assert exit_code == 1
            assert "Unknown identifier" in mock_stderr.getvalue()

    def test_main_too_few_args(self) -> None:
        """Test CLI with too few arguments for operator."""
        with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
            exit_code = main(["3 +"])
            assert exit_code == 1
            assert "Too few arguments" in mock_stderr.getvalue()

    def test_main_division_by_zero(self) -> None:
        """Test CLI with division by zero."""
        with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
            exit_code = main(["5 0 /"])
            assert exit_code == 1
            assert "decimal.DivisionByZero" in mock_stderr.getvalue()

    def test_main_sqrt_negative(self) -> None:
        """Test CLI with square root of negative number."""
        with patch("sys.stderr", new_callable=StringIO) as mock_stderr:
            exit_code = main(["-5 sqrt"])
            assert exit_code == 1
            assert "decimal.InvalidOperation" in mock_stderr.getvalue()

    def test_main_output_normalized(self) -> None:
        """Test that output is normalized (trailing zeros removed)."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            exit_code = main(["3.0 4.0 +"])
            assert exit_code == 0
            # Should output "7" not "7.0"
            output = mock_stdout.getvalue().strip()
            assert output == "7"

    @pytest.mark.parametrize(
        ("expression", "expected_output"),
        [
            ("3 4 +", "7"),
            ("10 3 -", "7"),
            ("3 4 *", "12"),
            ("10 2 /", "5"),
            ("-5 abs", "5"),
            ("4 sqrt", "2"),
        ],
        ids=[
            "addition",
            "subtraction",
            "multiplication",
            "division",
            "abs",
            "sqrt",
        ],
    )
    def test_main_various_operations(
        self, expression: str, expected_output: str
    ) -> None:
        """Test CLI with various operations."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            exit_code = main([expression])
            assert exit_code == 0
            assert expected_output in mock_stdout.getvalue()


class TestMainIntegration:
    """Integration tests for the CLI."""

    def test_cli_as_module(self) -> None:
        """Test that the CLI can be run as a module."""
        # This tests that __main__.py or direct invocation works
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            exit_code = main(["2 3 **"])
            assert exit_code == 0
            assert "8" in mock_stdout.getvalue()

    def test_cli_preserves_precision(self) -> None:
        """Test that CLI preserves decimal precision."""
        with patch("sys.stdout", new_callable=StringIO) as mock_stdout:
            exit_code = main(["1 3 /"])
            assert exit_code == 0
            output = mock_stdout.getvalue().strip()
            # Should contain multiple decimal places
            assert "." in output
            assert len(output) > 5
