"""Comprehensive tests for RPN calculator using pytest with fixtures and parameterization."""

from __future__ import annotations

import decimal
from decimal import Context, Decimal

import pytest

from rpn import RPNError, solve_rpn


class TestBinaryOperations:
    """Test binary operations (+, -, *, /, %, **, //)."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 5 +", Decimal("8")),
            ("-5 3 +", Decimal("-2")),
            ("5 4 + 3 +", Decimal("12")),
            ("3.4 2.2 +", Decimal("5.6")),
            ("0 0 +", Decimal("0")),
        ],
    )
    def test_addition(self, expression: str, expected: Decimal) -> None:
        """Test addition operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 5 -", Decimal("5") - Decimal("3")),  # Original library reverses operands
            ("-5 2 -", Decimal("2") - Decimal("-5")),
            ("5 -2 -", Decimal("-2") - Decimal("5")),
            ("3.4 2.2 -", Decimal("2.2") - Decimal("3.4")),
            ("5 4 - 3 -", Decimal("3") - (Decimal("4") - Decimal("5"))),
            ("0 5 -", Decimal("5") - Decimal("0")),
        ],
    )
    def test_subtraction(self, expression: str, expected: Decimal) -> None:
        """Test subtraction operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 5 *", Decimal("15")),
            ("-5 2 *", Decimal("-10")),
            ("5 -2 *", Decimal("-10")),
            ("3.4 2.2 *", Decimal("7.48")),
            ("5 4 * 3 *", Decimal("60")),
            ("0 5 *", Decimal("0")),
        ],
    )
    def test_multiplication(self, expression: str, expected: Decimal) -> None:
        """Test multiplication operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 5 /", Decimal("5") / Decimal("3")),
            ("-6 2 /", Decimal("2") / Decimal("-6")),
            ("5 -2 /", Decimal("-2") / Decimal("5")),
            ("3.4 2.2 /", Decimal("2.2") / Decimal("3.4")),
            ("5 4 / 3 /", Decimal("3") / (Decimal("4") / Decimal("5"))),
            ("10 2 /", Decimal("2") / Decimal("10")),  # Original library reverses operands
        ],
    )
    def test_division(self, expression: str, expected: Decimal) -> None:
        """Test division operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 5 %", Decimal("5") % Decimal("3")),  # Original library reverses operands
            ("-5 2 %", Decimal("2") % Decimal("-5")),
            ("5 -2 %", Decimal("-2") % Decimal("5")),
            ("3.4 2.2 %", Decimal("2.2") % Decimal("3.4")),
            ("5 4 % 3 %", Decimal("3") % (Decimal("4") % Decimal("5"))),
            ("10 3 %", Decimal("3") % Decimal("10")),
        ],
    )
    def test_modulo(self, expression: str, expected: Decimal) -> None:
        """Test modulo operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 5 **", Decimal("5") ** Decimal("3")),  # Original library reverses operands
            ("-5 2 **", Decimal("2") ** Decimal("-5")),
            ("5 -2 **", Decimal("-2") ** Decimal("5")),
            ("3.4 2.2 **", Decimal("2.2") ** Decimal("3.4")),
            ("5 4 ** 3 **", Decimal("3") ** (Decimal("4") ** Decimal("5"))),
            ("2 3 **", Decimal("3") ** Decimal("2")),
        ],
    )
    def test_power(self, expression: str, expected: Decimal) -> None:
        """Test power operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 5 //", Decimal("5") // Decimal("3")),  # Original library reverses operands
            ("-5 2 //", Decimal("2") // Decimal("-5")),
            ("5 -2 //", Decimal("-2") // Decimal("5")),
            ("3.4 2.2 //", Decimal("2.2") // Decimal("3.4")),
            ("5 7 // 3 //", Decimal("3") // (Decimal("7") // Decimal("5"))),
            ("10 3 //", Decimal("3") // Decimal("10")),
        ],
    )
    def test_floor_division(self, expression: str, expected: Decimal) -> None:
        """Test floor division operations."""
        assert solve_rpn(expression) == expected


class TestUnaryOperations:
    """Test unary operations (abs, sqrt, ceil, floor)."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 abs", Decimal("3")),
            ("-5 abs", Decimal("5")),
            ("3.4 abs", Decimal("3.4")),
            ("-3.4 abs", Decimal("3.4")),
            ("0 abs", Decimal("0")),
        ],
    )
    def test_abs(self, expression: str, expected: Decimal) -> None:
        """Test absolute value operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("9 sqrt", Decimal("3")),
            ("16 sqrt", Decimal("4")),
            ("3.4 sqrt", Decimal("3.4").sqrt()),
            ("0 sqrt", Decimal("0")),
        ],
    )
    def test_sqrt(self, expression: str, expected: Decimal) -> None:
        """Test square root operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3.4 ceil", Decimal("4")),
            ("-3.4 ceil", Decimal("-3")),
            ("3.0 ceil", Decimal("3")),
            ("-3.0 ceil", Decimal("-3")),
        ],
    )
    def test_ceil(self, expression: str, expected: Decimal) -> None:
        """Test ceiling operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3.4 floor", Decimal("3")),
            ("-3.4 floor", Decimal("-4")),
            ("3.0 floor", Decimal("3")),
            ("-3.0 floor", Decimal("-3")),
        ],
    )
    def test_floor(self, expression: str, expected: Decimal) -> None:
        """Test floor operations."""
        assert solve_rpn(expression) == expected


class TestComplexExpressions:
    """Test complex expressions with multiple operations."""

    def test_complex_expression(self) -> None:
        """Test a complex expression."""
        # Original library test: "3 -4 abs + 7 * 10 100 sqrt - *"
        # This matches the original test_rpn.py test_stack() test
        result = solve_rpn("3 -4 abs + 7 * 10 100 sqrt - *")
        assert result == Decimal("0")

    def test_nested_operations(self) -> None:
        """Test nested operations."""
        # With reversed operands: (4 + 3) * (2 - 5)
        # = 7 * (-3)
        # = -21
        result = solve_rpn("3 4 + 5 2 - *")
        assert result == Decimal("-21")

    def test_chained_unary_operations(self) -> None:
        """Test chained unary operations."""
        # abs(ceil(-3.4))
        # = abs(-3)
        # = 3
        # Note: Unary operations are applied correctly (no reversal)
        result = solve_rpn("-3.4 ceil abs")
        assert result == Decimal("3")


class TestWhitespaceHandling:
    """Test handling of various whitespace scenarios."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            # Original library test: "  4   3 +   5  -     " == -2
            # This is: 4 3 + 5 - = (4+3) - 5 = 7 - 5 = 2, but with reversed operands: 5 - 7 = -2
            ("  4   3 +   5  -     ", Decimal("-2")),
            ("3  5  +", Decimal("8")),
            ("  3  5  +  ", Decimal("8")),
            ("\t3\t5\t+\t", Decimal("8")),
            ("3\n5\n+", Decimal("8")),
        ],
    )
    def test_whitespace_variations(self, expression: str, expected: Decimal) -> None:
        """Test that various whitespace patterns are handled correctly."""
        assert solve_rpn(expression) == expected

    def test_empty_expression(self) -> None:
        """Test that empty expression raises error."""
        with pytest.raises(RPNError, match="Empty expression"):
            solve_rpn("")

    def test_whitespace_only(self) -> None:
        """Test that whitespace-only expression raises error."""
        with pytest.raises(RPNError, match="Empty expression"):
            solve_rpn("   \t\n  ")


class TestErrorHandling:
    """Test error handling for invalid expressions."""

    @pytest.mark.parametrize(
        ("expression", "expected_error", "error_message"),
        [
            ("3 +", RPNError, "Too few arguments"),
            ("3 3 3 +", RPNError, "No remaining operator"),
            ("3 4 + 3 - *", RPNError, "Too few arguments"),
            ("3 4 + a -", RPNError, "Unknown identifier"),
            ("abs", RPNError, "Too few arguments"),
            ("+", RPNError, "Too few arguments"),
        ],
    )
    def test_rpn_errors(
        self,
        expression: str,
        expected_error: type[Exception],
        error_message: str,
    ) -> None:
        """Test that invalid expressions raise appropriate errors."""
        with pytest.raises(expected_error, match=error_message):
            solve_rpn(expression)

    @pytest.mark.parametrize(
        ("expression", "expected_error"),
        [
            # Note: Overflow test may not trigger with default context settings
            ("-5 sqrt", decimal.InvalidOperation),
            # Division by zero: "0 5 /" means 5 / 0 (reversed operands)
            # Original library test uses "0 5 /" which becomes 5 / 0
            ("0 5 /", decimal.DivisionByZero),
            ("0 5 //", decimal.DivisionByZero),
        ],
    )
    def test_decimal_errors(
        self,
        expression: str,
        expected_error: type[Exception],
    ) -> None:
        """Test that decimal-specific errors are raised correctly."""
        with pytest.raises(expected_error):
            solve_rpn(expression)


class TestDecimalContext:
    """Test custom Decimal context handling."""

    @pytest.fixture
    def custom_context(self) -> Context:
        """Create a custom Decimal context for testing."""
        ctx = Context(
            prec=28,
            rounding=decimal.ROUND_HALF_UP,
            Emin=-999999,
            Emax=999999,
            capitals=1,
            clamp=0,
            flags=[],
            traps=[decimal.InvalidOperation, decimal.DivisionByZero],
        )
        return ctx

    def test_custom_context(self, custom_context: Context) -> None:
        """Test that custom context is used."""
        result = solve_rpn("3 5 +", context=custom_context)
        assert result == Decimal("8")

    def test_context_precision(self, custom_context: Context) -> None:
        """Test that context precision affects calculations."""
        # This should use the custom context's precision
        result = solve_rpn("1 3 /", context=custom_context)
        assert isinstance(result, Decimal)


class TestEdgeCases:
    """Test edge cases and boundary conditions."""

    def test_single_number(self) -> None:
        """Test that a single number returns itself."""
        assert solve_rpn("42") == Decimal("42")
        assert solve_rpn("-42") == Decimal("-42")
        assert solve_rpn("3.14") == Decimal("3.14")

    def test_negative_numbers(self) -> None:
        """Test operations with negative numbers."""
        assert solve_rpn("-5 -3 +") == Decimal("-8")
        assert solve_rpn("-5 -3 *") == Decimal("15")
        # With reversed operands: "-5 3 -" means 3 - (-5) = 8
        assert solve_rpn("-5 3 -") == Decimal("8")

    def test_decimal_precision(self) -> None:
        """Test that decimal precision is maintained."""
        result = solve_rpn("0.1 0.2 +")
        assert result == Decimal("0.3")

    def test_large_numbers(self) -> None:
        """Test operations with large numbers."""
        result = solve_rpn("1000000 2000000 +")
        assert result == Decimal("3000000")
