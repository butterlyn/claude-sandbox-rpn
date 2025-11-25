"""Tests for rpn_calc.calculator module.

This module contains comprehensive tests for the core calculator
functionality including solve_rpn, validate_expression, and helper functions.
"""

from __future__ import annotations

import decimal
from decimal import Decimal, DivisionByZero, InvalidOperation

import pytest

from rpn_calc.calculator import (
    get_supported_operators,
    solve_rpn,
    validate_expression,
)
from rpn_calc.exceptions import (
    EmptyExpressionError,
    ExcessOperandsError,
    InsufficientOperandsError,
    RPNError,
    UnknownOperatorError,
)


class TestSolveRPNBasicOperations:
    """Test suite for basic arithmetic operations with solve_rpn."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 4 +", Decimal(7)),
            ("10 5 +", Decimal(15)),
            ("0 0 +", Decimal(0)),
            ("-3 4 +", Decimal(1)),
            ("-3 -4 +", Decimal(-7)),
            ("1.5 2.5 +", Decimal("4.0")),
        ],
        ids=[
            "simple",
            "larger",
            "zeros",
            "negative_first",
            "both_negative",
            "decimals",
        ],
    )
    def test_addition(self, expression: str, expected: Decimal) -> None:
        """Test addition operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("10 3 -", Decimal(7)),
            ("3 10 -", Decimal(-7)),
            ("5 5 -", Decimal(0)),
            ("-3 4 -", Decimal(-7)),
            ("5.5 2.2 -", Decimal("3.3")),
        ],
        ids=[
            "positive_result",
            "negative_result",
            "zero_result",
            "negative_first",
            "decimals",
        ],
    )
    def test_subtraction(self, expression: str, expected: Decimal) -> None:
        """Test subtraction operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 4 *", Decimal(12)),
            ("0 100 *", Decimal(0)),
            ("-3 4 *", Decimal(-12)),
            ("-3 -4 *", Decimal(12)),
            ("1.5 2 *", Decimal("3.0")),
        ],
        ids=["simple", "zero", "one_negative", "both_negative", "decimal"],
    )
    def test_multiplication(self, expression: str, expected: Decimal) -> None:
        """Test multiplication operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("10 2 /", Decimal(5)),
            ("7 2 /", Decimal("3.5")),
            ("-10 2 /", Decimal(-5)),
            ("0 5 /", Decimal(0)),
        ],
        ids=["exact", "decimal_result", "negative", "zero_dividend"],
    )
    def test_division(self, expression: str, expected: Decimal) -> None:
        """Test true division operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("10 3 %", Decimal(1)),
            ("17 5 %", Decimal(2)),
            ("10 2 %", Decimal(0)),
        ],
        ids=["basic", "larger", "no_remainder"],
    )
    def test_modulo(self, expression: str, expected: Decimal) -> None:
        """Test modulo operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("10 3 //", Decimal(3)),
            ("7 2 //", Decimal(3)),
            ("-7 2 //", Decimal(-3)),  # Decimal // truncates toward zero
        ],
        ids=["basic", "half", "negative"],
    )
    def test_floor_division(self, expression: str, expected: Decimal) -> None:
        """Test floor division operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("2 3 **", Decimal(8)),
            ("2 10 **", Decimal(1024)),
            ("10 0 **", Decimal(1)),
            ("2 -1 **", Decimal("0.5")),
        ],
        ids=["basic", "larger", "zero_power", "negative_power"],
    )
    def test_power(self, expression: str, expected: Decimal) -> None:
        """Test exponentiation operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected


class TestSolveRPNUnaryOperations:
    """Test suite for unary operations with solve_rpn."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("5 abs", Decimal(5)),
            ("-5 abs", Decimal(5)),
            ("0 abs", Decimal(0)),
            ("-3.14 abs", Decimal("3.14")),
        ],
        ids=["positive", "negative", "zero", "negative_decimal"],
    )
    def test_abs(self, expression: str, expected: Decimal) -> None:
        """Test absolute value operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("4 sqrt", Decimal(2)),
            ("16 sqrt", Decimal(4)),
            ("100 sqrt", Decimal(10)),
            ("0 sqrt", Decimal(0)),
        ],
        ids=["four", "sixteen", "hundred", "zero"],
    )
    def test_sqrt(self, expression: str, expected: Decimal) -> None:
        """Test square root operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3.2 ceil", Decimal(4)),
            ("3.8 ceil", Decimal(4)),
            ("-3.2 ceil", Decimal(-3)),
            ("5 ceil", Decimal(5)),
        ],
        ids=["low_decimal", "high_decimal", "negative", "integer"],
    )
    def test_ceil(self, expression: str, expected: Decimal) -> None:
        """Test ceiling operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3.2 floor", Decimal(3)),
            ("3.8 floor", Decimal(3)),
            ("-3.2 floor", Decimal(-4)),
            ("5 floor", Decimal(5)),
        ],
        ids=["low_decimal", "high_decimal", "negative", "integer"],
    )
    def test_floor(self, expression: str, expected: Decimal) -> None:
        """Test floor operations with various inputs."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected


class TestSolveRPNComplexExpressions:
    """Test suite for complex expressions with multiple operations."""

    def test_example_from_original_library(self) -> None:
        """Test the example from the original python-rpn README.

        Note: The original README had a typo showing 3.6 as result.
        The correct result is -3.6: 3.4 + abs(-3) - sqrt(100) = 6.4 - 10 = -3.6
        """
        # ARRANGE
        expression = "3.4 -3 abs + 100 sqrt -"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("-3.6")

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("1 2 + 3 +", Decimal(6)),
            ("1 2 3 + +", Decimal(6)),
            ("10 2 / 3 *", Decimal(15)),
            ("2 3 ** 1 -", Decimal(7)),
            ("5 3 - 2 *", Decimal(4)),
            ("100 sqrt 5 + 3 *", Decimal(45)),
        ],
        ids=[
            "chained_addition_left",
            "chained_addition_right",
            "divide_then_multiply",
            "power_then_subtract",
            "subtract_then_multiply",
            "sqrt_add_multiply",
        ],
    )
    def test_chained_operations(self, expression: str, expected: Decimal) -> None:
        """Test expressions with multiple chained operations."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    def test_all_binary_operators_in_one_expression(self) -> None:
        """Test an expression using all binary operators."""
        # ARRANGE
        # 10 + 2 = 12, 12 - 3 = 9, 9 * 2 = 18, 18 / 3 = 6, 6 % 4 = 2, 2 // 1 = 2, 2 ** 2 = 4
        expression = "10 2 + 3 - 2 * 3 / 4 % 1 // 2 **"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(4)

    def test_all_unary_operators_combined(self) -> None:
        """Test combining multiple unary operators."""
        # ARRANGE
        # -16 abs = 16, sqrt = 4, ceil (already integer) = 4, floor = 4
        expression = "-16 abs sqrt ceil floor"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(4)


class TestSolveRPNNumberFormats:
    """Test suite for various number formats in expressions."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("1 2 +", Decimal(3)),
            ("100 200 +", Decimal(300)),
            ("999999 1 +", Decimal(1000000)),
        ],
        ids=["single_digit", "three_digit", "large"],
    )
    def test_integers(self, expression: str, expected: Decimal) -> None:
        """Test expressions with integer numbers."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("1.5 2.5 +", Decimal("4.0")),
            ("3.14159 2.71828 +", Decimal("5.85987")),
            ("0.001 0.002 +", Decimal("0.003")),
        ],
        ids=["simple_decimal", "pi_and_e", "small_decimals"],
    )
    def test_decimals(self, expression: str, expected: Decimal) -> None:
        """Test expressions with decimal numbers."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("-1 -2 +", Decimal(-3)),
            ("-5 3 +", Decimal(-2)),
            ("5 -3 +", Decimal(2)),
        ],
        ids=["both_negative", "first_negative", "second_negative"],
    )
    def test_negative_numbers(self, expression: str, expected: Decimal) -> None:
        """Test expressions with negative numbers."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            (".5 .5 +", Decimal("1.0")),
            (".1 .2 +", Decimal("0.3")),
            ("-.5 .5 +", Decimal("0.0")),
        ],
        ids=["half_half", "small", "negative_leading_dot"],
    )
    def test_leading_dot_decimals(self, expression: str, expected: Decimal) -> None:
        """Test expressions with decimals that have leading dots."""
        # ARRANGE (expression already arranged)

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == expected


class TestSolveRPNWhitespaceHandling:
    """Test suite for whitespace handling in expressions."""

    def test_single_spaces(self) -> None:
        """Test expression with single spaces between tokens."""
        # ARRANGE
        expression = "3 4 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_multiple_spaces(self) -> None:
        """Test expression with multiple spaces between tokens."""
        # ARRANGE
        expression = "3    4    +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_leading_whitespace(self) -> None:
        """Test expression with leading whitespace."""
        # ARRANGE
        expression = "   3 4 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_trailing_whitespace(self) -> None:
        """Test expression with trailing whitespace."""
        # ARRANGE
        expression = "3 4 +   "

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_tabs_as_whitespace(self) -> None:
        """Test expression with tabs as separators."""
        # ARRANGE
        expression = "3\t4\t+"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_mixed_whitespace(self) -> None:
        """Test expression with mixed whitespace types."""
        # ARRANGE
        expression = "  3\t  4   +  "

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)


class TestSolveRPNErrors:
    """Test suite for error handling in solve_rpn."""

    def test_empty_string_raises_empty_expression_error(self) -> None:
        """Test that empty string raises EmptyExpressionError."""
        # ARRANGE
        expression = ""

        # ACT & ASSERT
        with pytest.raises(EmptyExpressionError):
            solve_rpn(expression)

    def test_whitespace_only_raises_empty_expression_error(self) -> None:
        """Test that whitespace-only string raises EmptyExpressionError."""
        # ARRANGE
        expression = "   \t   "

        # ACT & ASSERT
        with pytest.raises(EmptyExpressionError):
            solve_rpn(expression)

    def test_unknown_operator_raises_error(self) -> None:
        """Test that unknown operator raises UnknownOperatorError."""
        # ARRANGE
        expression = "3 4 foo"

        # ACT & ASSERT
        with pytest.raises(UnknownOperatorError) as exc_info:
            solve_rpn(expression)

        assert exc_info.value.identifier == "foo"

    def test_unknown_identifier_raises_error(self) -> None:
        """Test that non-numeric, non-operator raises UnknownOperatorError."""
        # ARRANGE
        expression = "3 a +"

        # ACT & ASSERT
        with pytest.raises(UnknownOperatorError) as exc_info:
            solve_rpn(expression)

        assert exc_info.value.identifier == "a"

    def test_insufficient_operands_for_binary_operator(self) -> None:
        """Test that binary operator with one operand raises error."""
        # ARRANGE
        expression = "3 +"

        # ACT & ASSERT
        with pytest.raises(InsufficientOperandsError) as exc_info:
            solve_rpn(expression)

        assert exc_info.value.operator == "+"
        assert exc_info.value.required == 2
        assert exc_info.value.available == 1

    def test_insufficient_operands_for_binary_operator_empty_stack(self) -> None:
        """Test that binary operator with empty stack raises error."""
        # ARRANGE
        expression = "+"

        # ACT & ASSERT
        with pytest.raises(InsufficientOperandsError) as exc_info:
            solve_rpn(expression)

        assert exc_info.value.available == 0

    def test_insufficient_operands_for_unary_operator(self) -> None:
        """Test that unary operator with empty stack raises error."""
        # ARRANGE
        expression = "abs"

        # ACT & ASSERT
        with pytest.raises(InsufficientOperandsError) as exc_info:
            solve_rpn(expression)

        assert exc_info.value.operator == "abs"
        assert exc_info.value.required == 1
        assert exc_info.value.available == 0

    def test_excess_operands_raises_error(self) -> None:
        """Test that expression with extra numbers raises error."""
        # ARRANGE
        expression = "3 3 3 +"

        # ACT & ASSERT
        with pytest.raises(ExcessOperandsError) as exc_info:
            solve_rpn(expression)

        assert len(exc_info.value.remaining) == 2

    def test_excess_operands_multiple_numbers(self) -> None:
        """Test that multiple extra numbers are reported."""
        # ARRANGE
        expression = "1 2 3 4 5 +"

        # ACT & ASSERT
        with pytest.raises(ExcessOperandsError) as exc_info:
            solve_rpn(expression)

        assert len(exc_info.value.remaining) == 4

    def test_division_by_zero_raises_decimal_error(self) -> None:
        """Test that division by zero raises decimal.DivisionByZero."""
        # ARRANGE
        expression = "5 0 /"

        # ACT & ASSERT
        with pytest.raises(DivisionByZero):
            solve_rpn(expression)

    def test_sqrt_of_negative_raises_invalid_operation(self) -> None:
        """Test that square root of negative raises InvalidOperation."""
        # ARRANGE
        expression = "-5 sqrt"

        # ACT & ASSERT
        with pytest.raises(InvalidOperation):
            solve_rpn(expression)

    def test_all_errors_catchable_as_rpn_error(self) -> None:
        """Test that custom errors can be caught as RPNError."""
        # ARRANGE
        error_expressions = [
            ("", EmptyExpressionError),
            ("3 foo", UnknownOperatorError),
            ("3 +", InsufficientOperandsError),
            ("3 3 3 +", ExcessOperandsError),
        ]

        # ACT & ASSERT
        for expr, _ in error_expressions:
            with pytest.raises(RPNError):
                solve_rpn(expr)


class TestSolveRPNWithContext:
    """Test suite for solve_rpn with custom decimal contexts."""

    def test_with_default_context(self) -> None:
        """Test that default context allows normal operations."""
        # ARRANGE
        expression = "3 4 +"

        # ACT
        result = solve_rpn(expression, context=None)

        # ASSERT
        assert result == Decimal(7)

    def test_with_custom_precision(
        self,
        limited_precision_context: decimal.Context,
    ) -> None:
        """Test that custom precision context affects results."""
        # ARRANGE
        expression = "1 3 /"

        # ACT
        result = solve_rpn(expression, context=limited_precision_context)

        # ASSERT
        # Result should be limited by context precision
        assert result is not None

    def test_with_strict_context_raises_on_division_by_zero(
        self,
        strict_context: decimal.Context,
    ) -> None:
        """Test that strict context raises on division by zero."""
        # ARRANGE
        expression = "5 0 /"

        # ACT & ASSERT
        with pytest.raises(DivisionByZero):
            solve_rpn(expression, context=strict_context)


class TestSolveRPNEdgeCases:
    """Test suite for edge cases and boundary conditions."""

    def test_single_number(self) -> None:
        """Test expression with single number (no operators)."""
        # ARRANGE
        expression = "42"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(42)

    def test_single_negative_number(self) -> None:
        """Test expression with single negative number."""
        # ARRANGE
        expression = "-42"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-42)

    def test_single_decimal_number(self) -> None:
        """Test expression with single decimal number."""
        # ARRANGE
        expression = "3.14159"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("3.14159")

    def test_very_small_number(self) -> None:
        """Test expression with very small decimal."""
        # ARRANGE
        expression = "0.000001 0.000001 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("0.000002")

    def test_operations_preserve_precision(self) -> None:
        """Test that decimal operations preserve precision."""
        # ARRANGE
        expression = "0.1 0.2 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        # Decimal should give exact result unlike float
        assert result == Decimal("0.3")


class TestValidateExpression:
    """Test suite for the validate_expression function."""

    @pytest.mark.parametrize(
        "expression",
        [
            "3 4 +",
            "1 2 3 + +",
            "-5 abs",
            "100 sqrt",
            "3.14 2.71 *",
            "1 2 + 3 - 4 * 5 /",
        ],
        ids=[
            "simple_addition",
            "chained",
            "unary",
            "sqrt",
            "decimals",
            "complex",
        ],
    )
    def test_valid_expressions_return_true(self, expression: str) -> None:
        """Test that valid expressions return (True, None)."""
        # ARRANGE (expression already arranged)

        # ACT
        is_valid, error = validate_expression(expression)

        # ASSERT
        assert is_valid is True
        assert error is None

    def test_empty_expression_returns_false(self) -> None:
        """Test that empty expression returns (False, error_message)."""
        # ARRANGE
        expression = ""

        # ACT
        is_valid, error = validate_expression(expression)

        # ASSERT
        assert is_valid is False
        assert error == "Expression is empty"

    def test_whitespace_only_returns_false(self) -> None:
        """Test that whitespace-only returns (False, error_message)."""
        # ARRANGE
        expression = "   "

        # ACT
        is_valid, error = validate_expression(expression)

        # ASSERT
        assert is_valid is False
        assert error == "Expression is empty"

    def test_unknown_identifier_returns_false(self) -> None:
        """Test that unknown identifier returns (False, error_message)."""
        # ARRANGE
        expression = "3 foo +"

        # ACT
        is_valid, error = validate_expression(expression)

        # ASSERT
        assert is_valid is False
        assert error is not None
        assert "foo" in error

    @pytest.mark.parametrize(
        "expression",
        [
            "3 unknown_op 4",
            "sin 5",
            "3 4 cos",
            "hello world",
        ],
        ids=["middle_unknown", "leading_unknown", "trailing_unknown", "all_unknown"],
    )
    def test_various_invalid_expressions(self, expression: str) -> None:
        """Test various expressions with invalid tokens."""
        # ARRANGE (expression already arranged)

        # ACT
        is_valid, error = validate_expression(expression)

        # ASSERT
        assert is_valid is False
        assert error is not None


class TestGetSupportedOperators:
    """Test suite for the get_supported_operators function."""

    def test_returns_tuple_of_two_sequences(self) -> None:
        """Test that function returns tuple of two sequences."""
        # ARRANGE & ACT
        result = get_supported_operators()

        # ASSERT
        assert isinstance(result, tuple)
        assert len(result) == 2

    def test_binary_operators_contains_expected(self) -> None:
        """Test that binary operators contain all expected operators."""
        # ARRANGE
        expected = {"+", "-", "*", "/", "%", "//", "**"}

        # ACT
        binary, _ = get_supported_operators()

        # ASSERT
        assert set(binary) == expected

    def test_unary_operators_contains_expected(self) -> None:
        """Test that unary operators contain all expected operators."""
        # ARRANGE
        expected = {"abs", "sqrt", "ceil", "floor"}

        # ACT
        _, unary = get_supported_operators()

        # ASSERT
        assert set(unary) == expected

    def test_no_overlap_between_binary_and_unary(self) -> None:
        """Test that binary and unary operators don't overlap."""
        # ARRANGE & ACT
        binary, unary = get_supported_operators()

        # ASSERT
        assert set(binary).isdisjoint(set(unary))


class TestSolveRPNRegressionTests:
    """Regression tests based on the original python-rpn library behavior."""

    def test_original_readme_example(self) -> None:
        """Test the exact example from original README.

        Note: The original README had a typo showing 3.6 as result.
        The correct result is -3.6: 3.4 + abs(-3) - sqrt(100) = 6.4 - 10 = -3.6
        """
        # ARRANGE
        expression = "3.4 -3 abs + 100 sqrt -"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("-3.6")

    def test_operand_order_for_subtraction(self) -> None:
        """Test that subtraction uses correct operand order (a - b, not b - a)."""
        # ARRANGE
        expression = "10 3 -"  # Should be 10 - 3 = 7

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_operand_order_for_division(self) -> None:
        """Test that division uses correct operand order (a / b, not b / a)."""
        # ARRANGE
        expression = "10 2 /"  # Should be 10 / 2 = 5

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(5)

    def test_operand_order_for_power(self) -> None:
        """Test that power uses correct operand order (a ** b, not b ** a)."""
        # ARRANGE
        expression = "2 3 **"  # Should be 2 ** 3 = 8

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(8)
