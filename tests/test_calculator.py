"""Tests for the RPN calculator module."""

import decimal
from decimal import Decimal, DivisionByZero, InvalidOperation

import pytest

from rpn import RPNError, solve_rpn


class TestBasicOperations:
    """Test basic arithmetic operations."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 4 +", Decimal("7")),
            ("10 5 +", Decimal("15")),
            ("0 0 +", Decimal("0")),
            ("-3 -4 +", Decimal("-7")),
            ("-3 4 +", Decimal("1")),
            ("3.5 2.5 +", Decimal("6.0")),
        ],
        ids=[
            "positive_integers",
            "larger_integers",
            "zeros",
            "negative_integers",
            "mixed_signs",
            "decimals",
        ],
    )
    def test_addition(self, expression: str, expected: Decimal) -> None:
        """Test addition operator."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("10 3 -", Decimal("7")),
            ("3 10 -", Decimal("-7")),
            ("5 5 -", Decimal("0")),
            ("-5 -3 -", Decimal("-2")),
            ("-5 3 -", Decimal("-8")),
            ("10.5 3.5 -", Decimal("7.0")),
        ],
        ids=[
            "positive_result",
            "negative_result",
            "zero_result",
            "both_negative",
            "first_negative",
            "decimals",
        ],
    )
    def test_subtraction(self, expression: str, expected: Decimal) -> None:
        """Test subtraction operator - order matters!

        This tests that the bug in the original library (wrong operand order)
        has been fixed. "10 3 -" should be 10 - 3 = 7, not 3 - 10 = -7.
        """
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 4 *", Decimal("12")),
            ("0 100 *", Decimal("0")),
            ("-3 4 *", Decimal("-12")),
            ("-3 -4 *", Decimal("12")),
            ("2.5 4 *", Decimal("10.0")),
        ],
        ids=[
            "positive_integers",
            "zero_multiply",
            "one_negative",
            "both_negative",
            "decimals",
        ],
    )
    def test_multiplication(self, expression: str, expected: Decimal) -> None:
        """Test multiplication operator."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("10 2 /", Decimal("5")),
            ("7 2 /", Decimal("3.5")),
            ("-10 2 /", Decimal("-5")),
            ("10 -2 /", Decimal("-5")),
            ("-10 -2 /", Decimal("5")),
            ("1 3 /", Decimal("1") / Decimal("3")),
        ],
        ids=[
            "even_division",
            "fractional_result",
            "negative_dividend",
            "negative_divisor",
            "both_negative",
            "recurring_decimal",
        ],
    )
    def test_division(self, expression: str, expected: Decimal) -> None:
        """Test true division operator - order matters!

        This tests that "10 2 /" is 10 / 2 = 5, not 2 / 10 = 0.2.
        """
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("7 3 //", Decimal("2")),
            ("10 3 //", Decimal("3")),
            ("-7 3 //", Decimal("-2")),  # Decimal uses truncated division
            ("7 -3 //", Decimal("-2")),  # Decimal uses truncated division
        ],
        ids=[
            "simple_floor",
            "larger_divisor",
            "negative_dividend",
            "negative_divisor",
        ],
    )
    def test_floor_division(self, expression: str, expected: Decimal) -> None:
        """Test floor division operator."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("7 3 %", Decimal("1")),
            ("10 5 %", Decimal("0")),
            ("10 3 %", Decimal("1")),
            ("-7 3 %", Decimal("-1")),  # Decimal modulo semantics (truncated)
        ],
        ids=[
            "simple_mod",
            "exact_divisor",
            "with_remainder",
            "negative_dividend",
        ],
    )
    def test_modulo(self, expression: str, expected: Decimal) -> None:
        """Test modulo operator."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("2 3 **", Decimal("8")),
            ("10 0 **", Decimal("1")),
            ("2 -1 **", Decimal("0.5")),
            ("4 0.5 **", Decimal("2")),
        ],
        ids=[
            "positive_exponent",
            "zero_exponent",
            "negative_exponent",
            "fractional_exponent",
        ],
    )
    def test_exponentiation(self, expression: str, expected: Decimal) -> None:
        """Test exponentiation operator."""
        assert solve_rpn(expression) == expected


class TestUnaryOperations:
    """Test unary operations."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("-5 abs", Decimal("5")),
            ("5 abs", Decimal("5")),
            ("0 abs", Decimal("0")),
            ("-3.14 abs", Decimal("3.14")),
        ],
        ids=[
            "negative",
            "positive",
            "zero",
            "negative_decimal",
        ],
    )
    def test_abs(self, expression: str, expected: Decimal) -> None:
        """Test absolute value operator."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("4 sqrt", Decimal("2")),
            ("2 sqrt", Decimal("2").sqrt()),
            ("0 sqrt", Decimal("0")),
            ("100 sqrt", Decimal("10")),
        ],
        ids=[
            "perfect_square",
            "irrational",
            "zero",
            "larger_perfect_square",
        ],
    )
    def test_sqrt(self, expression: str, expected: Decimal) -> None:
        """Test square root operator."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3.2 ceil", Decimal("4")),
            ("3.9 ceil", Decimal("4")),
            ("3 ceil", Decimal("3")),
            ("-3.2 ceil", Decimal("-3")),
            ("-3.9 ceil", Decimal("-3")),
        ],
        ids=[
            "small_fraction",
            "large_fraction",
            "integer",
            "negative_small_fraction",
            "negative_large_fraction",
        ],
    )
    def test_ceil(self, expression: str, expected: Decimal) -> None:
        """Test ceiling operator."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3.2 floor", Decimal("3")),
            ("3.9 floor", Decimal("3")),
            ("3 floor", Decimal("3")),
            ("-3.2 floor", Decimal("-4")),
            ("-3.9 floor", Decimal("-4")),
        ],
        ids=[
            "small_fraction",
            "large_fraction",
            "integer",
            "negative_small_fraction",
            "negative_large_fraction",
        ],
    )
    def test_floor(self, expression: str, expected: Decimal) -> None:
        """Test floor operator."""
        assert solve_rpn(expression) == expected


class TestComplexExpressions:
    """Test complex expressions with multiple operations."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 4 + 2 *", Decimal("14")),  # (3 + 4) * 2
            ("3 4 2 * +", Decimal("11")),  # 3 + (4 * 2)
            ("3 4 + 5 6 + *", Decimal("77")),  # (3 + 4) * (5 + 6)
            ("10 3 - 2 /", Decimal("3.5")),  # (10 - 3) / 2
            ("2 3 ** 4 +", Decimal("12")),  # 2^3 + 4
        ],
        ids=[
            "add_then_multiply",
            "multiply_then_add",
            "two_additions_multiply",
            "subtract_then_divide",
            "power_then_add",
        ],
    )
    def test_chained_operations(self, expression: str, expected: Decimal) -> None:
        """Test expressions with multiple operations."""
        assert solve_rpn(expression) == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            # Original lib example had bug with operator order
            # Correct: 3.4 + abs(-3) - sqrt(100) = 3.4 + 3 - 10 = -3.6
            ("3.4 -3 abs + 100 sqrt -", Decimal("-3.6")),
            ("-5 abs 2 ** 5 /", Decimal("5")),  # abs(-5)^2 / 5 = 5
            ("16 sqrt 2 /", Decimal("2")),  # sqrt(16) / 2 = 2
        ],
        ids=[
            "corrected_lib_example",
            "abs_power_divide",
            "sqrt_divide",
        ],
    )
    def test_mixed_unary_binary(self, expression: str, expected: Decimal) -> None:
        """Test expressions mixing unary and binary operators."""
        assert solve_rpn(expression) == expected


class TestEdgeCases:
    """Test edge cases and boundary conditions."""

    def test_single_number(self) -> None:
        """Test expression with just a single number."""
        assert solve_rpn("42") == Decimal("42")

    def test_negative_single_number(self) -> None:
        """Test expression with just a negative number."""
        assert solve_rpn("-42") == Decimal("-42")

    def test_decimal_number(self) -> None:
        """Test expression with a decimal number."""
        assert solve_rpn("3.14159") == Decimal("3.14159")

    def test_scientific_notation(self) -> None:
        """Test numbers in scientific notation."""
        assert solve_rpn("1e10") == Decimal("1e10")
        assert solve_rpn("1.5e-3") == Decimal("0.0015")

    def test_whitespace_handling(self) -> None:
        """Test handling of various whitespace."""
        assert solve_rpn("  3   4   +  ") == Decimal("7")
        assert solve_rpn("\t3\t4\t+\t") == Decimal("7")

    def test_leading_decimal_point(self) -> None:
        """Test numbers with leading decimal point."""
        assert solve_rpn(".5 .5 +") == Decimal("1.0")


class TestErrors:
    """Test error handling."""

    def test_empty_expression(self) -> None:
        """Test empty expression raises RPNError."""
        with pytest.raises(RPNError, match="Empty expression"):
            solve_rpn("")

    def test_whitespace_only_expression(self) -> None:
        """Test whitespace-only expression raises RPNError."""
        with pytest.raises(RPNError, match="Empty expression"):
            solve_rpn("   ")

    def test_unknown_operator(self) -> None:
        """Test unknown operator raises RPNError."""
        with pytest.raises(RPNError, match="Unknown identifier 'xyz'"):
            solve_rpn("3 4 xyz")

    def test_unknown_identifier(self) -> None:
        """Test unknown identifier (not a number or operator) raises RPNError."""
        with pytest.raises(RPNError, match="Unknown identifier 'a'"):
            solve_rpn("3 a +")

    @pytest.mark.parametrize(
        ("expression", "operator"),
        [
            ("3 +", r"\+"),
            ("5 -", "-"),
            ("+", r"\+"),
        ],
        ids=[
            "one_arg_for_binary",
            "subtraction_one_arg",
            "no_args",
        ],
    )
    def test_too_few_args_for_binary(
        self, expression: str, operator: str
    ) -> None:
        """Test too few arguments for binary operator."""
        with pytest.raises(
            RPNError, match=f"Too few arguments for operator '{operator}'"
        ):
            solve_rpn(expression)

    def test_too_few_args_for_unary(self) -> None:
        """Test too few arguments for unary operator."""
        with pytest.raises(RPNError, match="Too few arguments for operator 'abs'"):
            solve_rpn("abs")

    @pytest.mark.parametrize(
        "expression",
        [
            "3 3 3 +",
            "1 2 3 4 +",
            "5 6",
        ],
        ids=[
            "three_numbers_one_op",
            "four_numbers_one_op",
            "two_numbers_no_op",
        ],
    )
    def test_remaining_numbers(self, expression: str) -> None:
        """Test leftover numbers on stack raises RPNError."""
        with pytest.raises(RPNError, match="No remaining operator"):
            solve_rpn(expression)

    def test_division_by_zero(self) -> None:
        """Test division by zero raises decimal.DivisionByZero."""
        with pytest.raises(DivisionByZero):
            solve_rpn("5 0 /")

    def test_modulo_by_zero(self) -> None:
        """Test modulo by zero raises decimal.InvalidOperation."""
        with pytest.raises(InvalidOperation):
            solve_rpn("5 0 %")

    def test_sqrt_of_negative(self) -> None:
        """Test square root of negative number raises decimal.InvalidOperation."""
        with pytest.raises(InvalidOperation):
            solve_rpn("-5 sqrt")


class TestContextHandling:
    """Test decimal context handling."""

    def test_custom_precision(
        self, high_precision_context: decimal.Context
    ) -> None:
        """Test using a custom high-precision context."""
        # Use a calculation that benefits from high precision
        result = solve_rpn("1 3 /", context=high_precision_context)
        # High precision should give more decimal places
        assert len(str(result)) > 10

    def test_low_precision(self, low_precision_context: decimal.Context) -> None:
        """Test using a low-precision context."""
        result = solve_rpn("1 3 /", context=low_precision_context)
        # Result should have fewer digits due to low precision
        str_result = str(result)
        # Remove the "0." prefix and count significant digits
        assert len(str_result.replace("0.", "").replace("-", "")) <= 5


class TestOperandOrder:
    """Test that operand order is correct (bug fix verification).

    The original python-rpn library had a bug where binary operators
    were applied in the wrong order because both operands were popped
    without considering order. These tests verify the fix.
    """

    def test_subtraction_order(self) -> None:
        """Test subtraction applies operands in correct order.

        "5 3 -" should mean push 5, push 3, then compute 5 - 3 = 2.
        The bug would compute 3 - 5 = -2.
        """
        assert solve_rpn("5 3 -") == Decimal("2")

    def test_division_order(self) -> None:
        """Test division applies operands in correct order.

        "10 2 /" should mean push 10, push 2, then compute 10 / 2 = 5.
        The bug would compute 2 / 10 = 0.2.
        """
        assert solve_rpn("10 2 /") == Decimal("5")

    def test_floor_division_order(self) -> None:
        """Test floor division applies operands in correct order.

        "7 3 //" should mean push 7, push 3, then compute 7 // 3 = 2.
        The bug would compute 3 // 7 = 0.
        """
        assert solve_rpn("7 3 //") == Decimal("2")

    def test_modulo_order(self) -> None:
        """Test modulo applies operands in correct order.

        "7 3 %" should mean push 7, push 3, then compute 7 % 3 = 1.
        The bug would compute 3 % 7 = 3.
        """
        assert solve_rpn("7 3 %") == Decimal("1")

    def test_exponentiation_order(self) -> None:
        """Test exponentiation applies operands in correct order.

        "2 3 **" should mean push 2, push 3, then compute 2 ** 3 = 8.
        The bug would compute 3 ** 2 = 9.
        """
        assert solve_rpn("2 3 **") == Decimal("8")
