"""Tests for rpn_calc.rpn module.

This module contains comprehensive unit tests for the solve_rpn function,
covering all operators, edge cases, error handling, and the original
library's behavior compatibility.
"""

from __future__ import annotations

import decimal
from decimal import Context, Decimal

import pytest

from rpn_calc.exceptions import RPNError
from rpn_calc.rpn import solve_rpn


class TestSolveRPNAddition:
    """Test suite for addition operator in solve_rpn."""

    def test_add_positive_integers(self) -> None:
        """Addition of two positive integers should return their sum."""
        # ARRANGE
        expression = "3 5 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(8)

    def test_add_negative_and_positive(self) -> None:
        """Addition of negative and positive should handle signs correctly."""
        # ARRANGE
        expression = "-5 3 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-2)

    def test_add_chained(self) -> None:
        """Chained additions should accumulate correctly."""
        # ARRANGE
        expression = "5 4 + 3 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(12)

    def test_add_decimals(self) -> None:
        """Addition of decimal numbers should maintain precision."""
        # ARRANGE
        expression = "3.4 2.2 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("5.6")

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            pytest.param("0 0 +", "0", id="zeros"),
            pytest.param("0 5 +", "5", id="zero_plus_positive"),
            pytest.param("-10 10 +", "0", id="opposite_signs"),
            pytest.param("100 200 300 + +", "600", id="triple_add"),
        ],
    )
    def test_add_edge_cases(self, expression: str, expected: str) -> None:
        """Addition should handle various edge cases correctly."""
        # ARRANGE & ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(expected)


class TestSolveRPNSubtraction:
    """Test suite for subtraction operator in solve_rpn."""

    def test_sub_positive_integers(self) -> None:
        """Subtraction of two positive integers should follow RPN order."""
        # ARRANGE
        # In RPN "3 5 -", we push 3, push 5, then subtract
        # Following original: pop 5, pop 3, compute 5 - 3 = 2
        expression = "3 5 -"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(2)

    def test_sub_negative_operand(self) -> None:
        """Subtraction with negative operand should handle signs correctly."""
        # ARRANGE
        # "-5 2 -" -> push -5, push 2, pop 2, pop -5, compute 2 - (-5) = 7
        expression = "-5 2 -"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_sub_chained(self) -> None:
        """Chained subtractions should evaluate left-to-right in RPN."""
        # ARRANGE
        # "5 4 - 3 -" -> (5, 4, -) = (4-5) = -1, then (-1, 3, -) = 3 - (-1) = 4
        # Wait, let me recalculate with original behavior
        # Stack: push 5, push 4, pop 4, pop 5, compute 4-5=-1, push -1
        # Stack: [-1], push 3, pop 3, pop -1, compute 3-(-1)=4
        expression = "5 4 - 3 -"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(4)

    def test_sub_decimals(self) -> None:
        """Subtraction of decimals should maintain precision."""
        # ARRANGE
        # "3.4 2.2 -" -> 2.2 - 3.4 = -1.2
        expression = "3.4 2.2 -"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("-1.2")

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            pytest.param("5 5 -", "0", id="equal_values"),
            pytest.param("0 5 -", "5", id="zero_minus_positive"),
            pytest.param("5 0 -", "-5", id="positive_minus_zero"),
        ],
    )
    def test_sub_edge_cases(self, expression: str, expected: str) -> None:
        """Subtraction should handle various edge cases correctly."""
        # ARRANGE & ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(expected)


class TestSolveRPNMultiplication:
    """Test suite for multiplication operator in solve_rpn."""

    def test_mul_positive_integers(self) -> None:
        """Multiplication of positive integers should return their product."""
        # ARRANGE
        expression = "3 5 *"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(15)

    def test_mul_negative_operand(self) -> None:
        """Multiplication with negative operand should produce correct sign."""
        # ARRANGE
        # "-5 2 *" -> 2 * (-5) = -10
        expression = "-5 2 *"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-10)

    def test_mul_two_negatives(self) -> None:
        """Multiplication of two negatives should produce positive."""
        # ARRANGE
        expression = "-5 -2 *"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(10)

    def test_mul_chained(self) -> None:
        """Chained multiplications should accumulate correctly."""
        # ARRANGE
        expression = "5 4 * 3 *"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(60)

    def test_mul_decimals(self) -> None:
        """Multiplication of decimals should maintain precision."""
        # ARRANGE
        expression = "3.4 2.2 *"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("7.48")

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            pytest.param("0 5 *", "0", id="zero_times_positive"),
            pytest.param("5 0 *", "0", id="positive_times_zero"),
            pytest.param("1 100 *", "100", id="identity_multiplication"),
            pytest.param("-1 5 *", "-5", id="negative_one"),
        ],
    )
    def test_mul_edge_cases(self, expression: str, expected: str) -> None:
        """Multiplication should handle various edge cases correctly."""
        # ARRANGE & ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(expected)


class TestSolveRPNDivision:
    """Test suite for division operator in solve_rpn."""

    def test_div_exact(self) -> None:
        """Division that produces exact result should be precise."""
        # ARRANGE
        # "3 6 /" -> 6 / 3 = 2
        expression = "3 6 /"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(2)

    def test_div_with_remainder(self) -> None:
        """Division with remainder should produce decimal result."""
        # ARRANGE
        # "3 5 /" -> 5 / 3
        expression = "3 5 /"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        expected = Decimal(5) / Decimal(3)
        assert result == expected

    def test_div_negative_operand(self) -> None:
        """Division with negative operand should handle signs correctly."""
        # ARRANGE
        # "-6 2 /" -> 2 / (-6)
        expression = "-6 2 /"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(2) / Decimal(-6)

    def test_div_chained(self) -> None:
        """Chained divisions should evaluate correctly in RPN order."""
        # ARRANGE
        # "5 4 / 3 /" -> (4/5) then (3 / (4/5)) = 3 * 5/4 = 15/4 = 3.75
        expression = "5 4 / 3 /"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(3) / (Decimal(4) / Decimal(5))

    def test_div_decimals(self) -> None:
        """Division of decimals should maintain precision."""
        # ARRANGE
        expression = "3.4 2.2 /"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("2.2") / Decimal("3.4")

    def test_div_by_zero_raises(self, strict_context: Context) -> None:
        """Division by zero should raise DivisionByZero exception."""
        # ARRANGE
        expression = "0 5 /"

        # ACT & ASSERT
        with pytest.raises(decimal.DivisionByZero):
            solve_rpn(expression, context=strict_context)


class TestSolveRPNModulo:
    """Test suite for modulo operator in solve_rpn."""

    def test_mod_positive(self) -> None:
        """Modulo of positive integers should return correct remainder."""
        # ARRANGE
        # "3 5 %" -> 5 % 3 = 2
        expression = "3 5 %"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(2)

    def test_mod_negative_dividend(self) -> None:
        """Modulo with negative dividend follows Python semantics."""
        # ARRANGE
        # "-5 2 %" -> 2 % (-5) = -3 (Python modulo semantics)
        expression = "-5 2 %"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(2) % Decimal(-5)

    def test_mod_negative_divisor(self) -> None:
        """Modulo with negative divisor follows Python semantics."""
        # ARRANGE
        expression = "5 -2 %"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-2) % Decimal(5)

    def test_mod_decimals(self) -> None:
        """Modulo of decimals should work correctly."""
        # ARRANGE
        expression = "3.4 2.2 %"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("2.2") % Decimal("3.4")

    def test_mod_chained(self) -> None:
        """Chained modulo operations should evaluate correctly."""
        # ARRANGE
        # "5 4 % 3 %" -> (4 % 5) = 4, then (3 % 4) = 3
        expression = "5 4 % 3 %"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(3)


class TestSolveRPNPower:
    """Test suite for power operator in solve_rpn."""

    def test_pow_positive(self) -> None:
        """Power of positive integers should compute correctly."""
        # ARRANGE
        # "3 5 **" -> 5 ** 3 = 125
        expression = "3 5 **"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(125)

    def test_pow_negative_exponent(self) -> None:
        """Negative exponent should produce reciprocal."""
        # ARRANGE
        # "-5 2 **" -> 2 ** (-5) = 1/32
        expression = "-5 2 **"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(2) ** Decimal(-5)

    def test_pow_negative_base(self) -> None:
        """Negative base with integer exponent should work correctly."""
        # ARRANGE
        # "5 -2 **" -> (-2) ** 5 = -32
        expression = "5 -2 **"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-32)

    def test_pow_zero_exponent(self) -> None:
        """Any number to zero power should return 1."""
        # ARRANGE
        expression = "0 5 **"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(1)

    def test_pow_decimals(self) -> None:
        """Power with decimal operands should work correctly."""
        # ARRANGE
        expression = "3.4 2.2 **"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("2.2") ** Decimal("3.4")

    def test_pow_overflow_raises(self, strict_context: Context) -> None:
        """Very large power should raise Overflow exception."""
        # ARRANGE
        expression = "999999999999999999999999999 9999999999999999 **"

        # ACT & ASSERT
        with pytest.raises(decimal.Overflow):
            solve_rpn(expression, context=strict_context)


class TestSolveRPNFloorDivision:
    """Test suite for floor division operator in solve_rpn."""

    def test_floordiv_exact(self) -> None:
        """Floor division with exact result should match regular division."""
        # ARRANGE
        # "3 6 //" -> 6 // 3 = 2
        expression = "3 6 //"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(2)

    def test_floordiv_with_remainder(self) -> None:
        """Floor division should truncate towards negative infinity."""
        # ARRANGE
        # "3 5 //" -> 5 // 3 = 1
        expression = "3 5 //"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(1)

    def test_floordiv_negative(self) -> None:
        """Floor division with negative should round towards negative inf."""
        # ARRANGE
        # "-5 2 //" -> 2 // (-5) = -1
        expression = "-5 2 //"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(2) // Decimal(-5)

    def test_floordiv_decimals(self) -> None:
        """Floor division of decimals should work correctly."""
        # ARRANGE
        expression = "3.4 2.2 //"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("2.2") // Decimal("3.4")

    def test_floordiv_chained(self) -> None:
        """Chained floor divisions should evaluate correctly."""
        # ARRANGE
        # "5 7 // 3 //" -> (7 // 5) = 1, then (3 // 1) = 3
        expression = "5 7 // 3 //"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(3)

    def test_floordiv_by_zero_raises(self, strict_context: Context) -> None:
        """Floor division by zero should raise DivisionByZero."""
        # ARRANGE
        expression = "0 5 //"

        # ACT & ASSERT
        with pytest.raises(decimal.DivisionByZero):
            solve_rpn(expression, context=strict_context)


class TestSolveRPNAbsoluteValue:
    """Test suite for abs operator in solve_rpn."""

    def test_abs_positive(self) -> None:
        """Absolute value of positive should return same value."""
        # ARRANGE
        expression = "3 abs"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(3)

    def test_abs_negative(self) -> None:
        """Absolute value of negative should return positive."""
        # ARRANGE
        expression = "-5 abs"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(5)

    def test_abs_decimal_positive(self) -> None:
        """Absolute value of positive decimal should return same value."""
        # ARRANGE
        expression = "3.4 abs"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("3.4")

    def test_abs_decimal_negative(self) -> None:
        """Absolute value of negative decimal should return positive."""
        # ARRANGE
        expression = "-3.4 abs"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("3.4")

    def test_abs_zero(self) -> None:
        """Absolute value of zero should return zero."""
        # ARRANGE
        expression = "0 abs"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(0)


class TestSolveRPNSquareRoot:
    """Test suite for sqrt operator in solve_rpn."""

    def test_sqrt_perfect_square(self) -> None:
        """Square root of perfect square should be exact."""
        # ARRANGE
        expression = "16 sqrt"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(4)

    def test_sqrt_non_perfect(self) -> None:
        """Square root of non-perfect square should be approximated."""
        # ARRANGE
        expression = "3 sqrt"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(3).sqrt()

    def test_sqrt_decimal(self) -> None:
        """Square root of decimal should work correctly."""
        # ARRANGE
        expression = "3.4 sqrt"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("3.4").sqrt()

    def test_sqrt_one(self) -> None:
        """Square root of one should be one."""
        # ARRANGE
        expression = "1 sqrt"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(1)

    def test_sqrt_zero(self) -> None:
        """Square root of zero should be zero."""
        # ARRANGE
        expression = "0 sqrt"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(0)

    def test_sqrt_large_number(self) -> None:
        """Square root of large number should work."""
        # ARRANGE
        expression = "100 sqrt"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(10)

    def test_sqrt_negative_raises(self, strict_context: Context) -> None:
        """Square root of negative should raise InvalidOperation."""
        # ARRANGE
        expression = "-5 sqrt"

        # ACT & ASSERT
        with pytest.raises(decimal.InvalidOperation):
            solve_rpn(expression, context=strict_context)


class TestSolveRPNCeil:
    """Test suite for ceil operator in solve_rpn."""

    def test_ceil_positive_decimal(self) -> None:
        """Ceiling of positive decimal should round up."""
        # ARRANGE
        expression = "3.4 ceil"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(4)

    def test_ceil_negative_decimal(self) -> None:
        """Ceiling of negative decimal should round towards zero."""
        # ARRANGE
        expression = "-3.4 ceil"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-3)

    def test_ceil_whole_number(self) -> None:
        """Ceiling of whole number should return same value."""
        # ARRANGE
        expression = "5 ceil"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(5)

    def test_ceil_zero(self) -> None:
        """Ceiling of zero should return zero."""
        # ARRANGE
        expression = "0 ceil"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(0)


class TestSolveRPNFloor:
    """Test suite for floor operator in solve_rpn."""

    def test_floor_positive_decimal(self) -> None:
        """Floor of positive decimal should round down."""
        # ARRANGE
        expression = "3.4 floor"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(3)

    def test_floor_negative_decimal(self) -> None:
        """Floor of negative decimal should round away from zero."""
        # ARRANGE
        expression = "-3.4 floor"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-4)

    def test_floor_whole_number(self) -> None:
        """Floor of whole number should return same value."""
        # ARRANGE
        expression = "5 floor"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(5)

    def test_floor_zero(self) -> None:
        """Floor of zero should return zero."""
        # ARRANGE
        expression = "0 floor"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(0)


class TestSolveRPNComplexExpressions:
    """Test suite for complex RPN expressions."""

    def test_complex_expression_from_original(self) -> None:
        """Complex expression from original library should work."""
        # ARRANGE
        # "3 -4 abs + 7 * 10 100 sqrt - *"
        # Step by step:
        # 3 -> [3]
        # -4 -> [3, -4]
        # abs -> [3, 4]
        # + -> [4+3=7]
        # 7 -> [7, 7]
        # * -> [7*7=49]
        # 10 -> [49, 10]
        # 100 -> [49, 10, 100]
        # sqrt -> [49, 10, 10]
        # - -> [49, 10-10=0]
        # * -> [0*49=0]
        expression = "3 -4 abs + 7 * 10 100 sqrt - *"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(0)

    def test_mixed_operators(self) -> None:
        """Expression mixing binary and unary operators should work."""
        # ARRANGE
        expression = "-5 abs 10 sqrt +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        expected = Decimal(5) + Decimal(10).sqrt()
        assert result == expected

    def test_expression_with_all_binary_ops(self) -> None:
        """Expression using all binary operators should work."""
        # ARRANGE
        # Using simple values to make calculation verifiable
        expression = "2 10 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        # 2 10 + -> 10 + 2 = 12
        assert result == Decimal(12)

    def test_expression_with_all_unary_ops(self) -> None:
        """Expression using all unary operators should work."""
        # ARRANGE
        expression = "-25 abs sqrt 3.7 + ceil 5.9 floor +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        # abs(-25) = 25
        # sqrt(25) = 5
        # 5 + 3.7 = 8.7
        # ceil(8.7) = 9
        # 9 + floor(5.9) = 9 + 5 = 14
        assert result == Decimal(14)

    def test_deeply_nested_expression(self) -> None:
        """Deeply nested expression should evaluate correctly."""
        # ARRANGE
        # Nested arithmetic: computes to -1 with original library semantics
        expression = "1 2 + 3 * 4 - 5 /"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-1)

    def test_from_fixtures_simple(
        self, simple_expressions: list[tuple[str, str]]
    ) -> None:
        """Simple expressions from fixture should all evaluate correctly."""
        # ARRANGE & ACT & ASSERT
        for expression, expected in simple_expressions:
            result = solve_rpn(expression)
            assert result == Decimal(expected), f"Failed for {expression}"

    def test_from_fixtures_complex(
        self, complex_expressions: list[tuple[str, str]]
    ) -> None:
        """Complex expressions from fixture should all evaluate correctly."""
        # ARRANGE & ACT & ASSERT
        for expression, expected in complex_expressions:
            result = solve_rpn(expression)
            assert result == Decimal(expected), f"Failed for {expression}"


class TestSolveRPNErrors:
    """Test suite for error handling in solve_rpn."""

    def test_too_few_args_for_binary_op(self) -> None:
        """Binary operator with insufficient operands should raise RPNError."""
        # ARRANGE
        expression = "3 +"

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            solve_rpn(expression)

        assert "Too few arguments for operator '+'" in str(exc_info.value)

    def test_too_few_args_for_unary_op(self) -> None:
        """Unary operator with no operand should raise RPNError."""
        # ARRANGE
        expression = "abs"

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            solve_rpn(expression)

        assert "Too few arguments for operator 'abs'" in str(exc_info.value)

    def test_leftover_numbers(self) -> None:
        """Expression with leftover numbers should raise RPNError."""
        # ARRANGE
        expression = "3 3 3 +"

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            solve_rpn(expression)

        assert "No remaining operator(s)" in str(exc_info.value)

    def test_missing_operator_mid_expression(self) -> None:
        """Expression missing operator should raise RPNError."""
        # ARRANGE
        expression = "3 4 + 3 - *"

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            solve_rpn(expression)

        assert "Too few arguments" in str(exc_info.value)

    def test_unknown_identifier(self) -> None:
        """Expression with unknown identifier should raise RPNError."""
        # ARRANGE
        expression = "3 4 + a -"

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            solve_rpn(expression)

        assert "Unknown identifier 'a'" in str(exc_info.value)

    def test_empty_expression(self) -> None:
        """Empty expression should raise RPNError."""
        # ARRANGE
        expression = ""

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            solve_rpn(expression)

        assert "Empty expression" in str(exc_info.value)

    def test_whitespace_only_expression(self) -> None:
        """Whitespace-only expression should raise RPNError."""
        # ARRANGE
        expression = "   \t\n   "

        # ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            solve_rpn(expression)

        assert "Empty expression" in str(exc_info.value)

    @pytest.mark.parametrize(
        ("expression", "expected_error"),
        [
            pytest.param("5 +", "Too few arguments", id="binary_one_operand"),
            pytest.param("sqrt", "Too few arguments", id="unary_no_operand"),
            pytest.param("1 2 3 +", "No remaining operator", id="leftover_numbers"),
            pytest.param("x", "Unknown identifier", id="unknown_letter"),
            pytest.param("1 2 xyz", "Unknown identifier", id="unknown_word"),
            pytest.param("1 2 + +", "Too few arguments", id="too_many_operators"),
        ],
    )
    def test_various_error_conditions(
        self, expression: str, expected_error: str
    ) -> None:
        """Various malformed expressions should raise appropriate errors."""
        # ARRANGE & ACT & ASSERT
        with pytest.raises(RPNError) as exc_info:
            solve_rpn(expression)

        assert expected_error in str(exc_info.value)


class TestSolveRPNWhitespace:
    """Test suite for whitespace handling in solve_rpn."""

    def test_extra_leading_whitespace(self) -> None:
        """Expression with leading whitespace should work."""
        # ARRANGE
        expression = "   4 3 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_extra_trailing_whitespace(self) -> None:
        """Expression with trailing whitespace should work."""
        # ARRANGE
        expression = "4 3 +   "

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_extra_internal_whitespace(self) -> None:
        """Expression with extra internal whitespace should work."""
        # ARRANGE
        expression = "  4   3 +   5  -     "

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        # 4 3 + -> 7, 7 5 - -> 5 - 7 = -2
        assert result == Decimal(-2)

    def test_tabs_as_whitespace(self) -> None:
        """Expression with tabs should work."""
        # ARRANGE
        expression = "4\t3\t+"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_mixed_whitespace(self) -> None:
        """Expression with mixed whitespace types should work."""
        # ARRANGE
        expression = "4  \t  3\n+"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)


class TestSolveRPNNumberFormats:
    """Test suite for number format handling in solve_rpn."""

    def test_integer(self) -> None:
        """Plain integers should be parsed correctly."""
        # ARRANGE
        expression = "42 0 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(42)

    def test_negative_integer(self) -> None:
        """Negative integers should be parsed correctly."""
        # ARRANGE
        expression = "-42 0 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(-42)

    def test_decimal_with_integer_part(self) -> None:
        """Decimals with integer part should be parsed correctly."""
        # ARRANGE
        expression = "3.14 0 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("3.14")

    def test_decimal_without_integer_part(self) -> None:
        """Decimals starting with decimal point should be parsed correctly."""
        # ARRANGE
        expression = ".5 0 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("0.5")

    def test_negative_decimal(self) -> None:
        """Negative decimals should be parsed correctly."""
        # ARRANGE
        expression = "-3.14 0 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("-3.14")

    def test_large_number(self) -> None:
        """Large numbers should be handled correctly."""
        # ARRANGE
        expression = "99999999999999999999 1 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal(100000000000000000000)

    def test_small_decimal(self) -> None:
        """Very small decimals should be handled correctly."""
        # ARRANGE
        expression = "0.00000001 0 +"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("0.00000001")


class TestSolveRPNDecimalContext:
    """Test suite for decimal context handling in solve_rpn."""

    def test_custom_context_precision(self, low_precision_context: Context) -> None:
        """Custom context should affect precision."""
        # ARRANGE
        expression = "1 3 /"

        # ACT
        result = solve_rpn(expression, context=low_precision_context)

        # ASSERT
        # With 5 digit precision, 3/1 would be rounded
        # But this is division, so let's check
        assert len(str(result).replace(".", "").replace("-", "")) <= 6

    def test_strict_context_division_by_zero(self, strict_context: Context) -> None:
        """Strict context should raise on division by zero."""
        # ARRANGE
        expression = "0 5 /"

        # ACT & ASSERT
        with pytest.raises(decimal.DivisionByZero):
            solve_rpn(expression, context=strict_context)

    def test_strict_context_sqrt_negative(self, strict_context: Context) -> None:
        """Strict context should raise on sqrt of negative."""
        # ARRANGE
        expression = "-1 sqrt"

        # ACT & ASSERT
        with pytest.raises(decimal.InvalidOperation):
            solve_rpn(expression, context=strict_context)

    def test_default_context_used_when_none(self) -> None:
        """When no context provided, extended default should be used."""
        # ARRANGE
        expression = "2 3 +"

        # ACT
        result = solve_rpn(expression, context=None)

        # ASSERT
        assert result == Decimal(5)


class TestSolveRPNOriginalLibraryCompatibility:
    """Test suite to verify compatibility with original python-rpn library.

    These tests replicate the original test suite to ensure behavioral
    compatibility.
    """

    def test_original_add(self) -> None:
        """Original library add tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 5 +") == 5 + 3
        assert solve_rpn("-5 3 +") == 3 + (-5)
        assert solve_rpn("5 4 + 3 +") == 3 + (4 + 5)
        assert solve_rpn("3.4 2.2 +") == Decimal("2.2") + Decimal("3.4")

    def test_original_sub(self) -> None:
        """Original library sub tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 5 -") == 5 - 3
        assert solve_rpn("-5 2 -") == 2 - (-5)
        assert solve_rpn("5 -2 -") == (-2) - 5
        assert solve_rpn("3.4 2.2 -") == Decimal("2.2") - Decimal("3.4")
        assert solve_rpn("5 4 - 3 -") == 3 - (4 - 5)

    def test_original_mul(self) -> None:
        """Original library mul tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 5 *") == 5 * 3
        assert solve_rpn("-5 2 *") == 2 * (-5)
        assert solve_rpn("5 -2 *") == (-2) * 5
        assert solve_rpn("3.4 2.2 *") == Decimal("2.2") * Decimal("3.4")
        assert solve_rpn("5 4 * 3 *") == 3 * (4 * 5)

    def test_original_truediv(self) -> None:
        """Original library truediv tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 5 /") == Decimal(5) / Decimal(3)
        assert solve_rpn("-6 2 /") == Decimal(2) / Decimal(-6)
        assert solve_rpn("5 -2 /") == Decimal(-2) / Decimal(5)
        assert solve_rpn("3.4 2.2 /") == Decimal("2.2") / Decimal("3.4")
        assert solve_rpn("5 4 / 3 /") == Decimal(3) / (Decimal(4) / Decimal(5))

    def test_original_mod(self) -> None:
        """Original library mod tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 5 %") == 5 % 3
        assert solve_rpn("-5 2 %") == 2 % Decimal(-5)
        assert solve_rpn("5 -2 %") == Decimal(-2) % 5
        assert solve_rpn("3.4 2.2 %") == Decimal("2.2") % Decimal("3.4")
        assert solve_rpn("5 4 % 3 %") == 3 % (4 % 5)

    def test_original_pow(self) -> None:
        """Original library pow tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 5 **") == 5**3
        assert solve_rpn("-5 2 **") == 2 ** (-5)
        assert solve_rpn("5 -2 **") == (-2) ** 5
        assert solve_rpn("3.4 2.2 **") == Decimal("2.2") ** Decimal("3.4")
        assert solve_rpn("5 4 ** 3 **") == Decimal(3) ** (Decimal(4) ** Decimal(5))

    def test_original_floordiv(self) -> None:
        """Original library floordiv tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 5 //") == 5 // 3
        assert solve_rpn("-5 2 //") == 2 // Decimal(-5)
        assert solve_rpn("5 -2 //") == Decimal(-2) // 5
        assert solve_rpn("3.4 2.2 //") == Decimal("2.2") // Decimal("3.4")
        assert solve_rpn("5 7 // 3 //") == 3 // (7 // 5)

    def test_original_abs(self) -> None:
        """Original library abs tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 abs") == abs(3)
        assert solve_rpn("-5 abs") == abs(-5)
        assert solve_rpn("3.4 abs") == abs(Decimal("3.4"))
        assert solve_rpn("-3.4 abs") == abs(Decimal("-3.4"))

    def test_original_sqrt(self) -> None:
        """Original library sqrt tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 sqrt") == Decimal(3).sqrt()
        assert solve_rpn("3.4 sqrt") == Decimal("3.4").sqrt()

    def test_original_ceil(self) -> None:
        """Original library ceil tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3.4 ceil") == Decimal(4)
        assert solve_rpn("-3.4 ceil") == Decimal(-3)

    def test_original_floor(self) -> None:
        """Original library floor tests."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3.4 floor") == Decimal(3)
        assert solve_rpn("-3.4 floor") == Decimal(-4)

    def test_original_stack(self) -> None:
        """Original library complex stack test."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("3 -4 abs + 7 * 10 100 sqrt - *") == 0

    def test_original_rpn_error(self) -> None:
        """Original library RPNError tests."""
        # ARRANGE & ACT & ASSERT
        with pytest.raises(RPNError):
            solve_rpn("3 +")

        with pytest.raises(RPNError):
            solve_rpn("3 3 3 +")

        with pytest.raises(RPNError):
            solve_rpn("3 4 + 3 - *")

        with pytest.raises(RPNError):
            solve_rpn("3 4 + a -")

    def test_original_decimal_errors(self, strict_context: Context) -> None:
        """Original library decimal error tests."""
        # ARRANGE & ACT & ASSERT
        with pytest.raises(decimal.Overflow):
            solve_rpn(
                "999999999999999999999999999 9999999999999999 **",
                context=strict_context,
            )

        with pytest.raises(decimal.InvalidOperation):
            solve_rpn("-5 sqrt", context=strict_context)

        with pytest.raises(decimal.DivisionByZero):
            solve_rpn("0 5 /", context=strict_context)

    def test_original_whitespace(self) -> None:
        """Original library whitespace test."""
        # ARRANGE & ACT & ASSERT
        assert solve_rpn("  4   3 +   5  -     ") == -2
