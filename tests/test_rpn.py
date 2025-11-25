"""Test suite for the RPN calculator module."""

from __future__ import annotations

from decimal import Context, Decimal

import pytest

from rpn_calc.rpn import RPNError, solve_rpn


class TestSolveRpn:
    """Test class for the solve_rpn function."""

    def test_single_number(self) -> None:
        """Test that a single number is returned as is."""
        # ARRANGE
        equation = "42"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(42)

    def test_simple_addition(self) -> None:
        """Test basic addition of two numbers."""
        # ARRANGE
        equation = "2 3 +"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(5)

    def test_simple_subtraction(self) -> None:
        """Test basic subtraction of two numbers."""
        # ARRANGE
        equation = "5 3 -"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(2)

    def test_simple_multiplication(self) -> None:
        """Test basic multiplication of two numbers."""
        # ARRANGE
        equation = "4 5 *"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(20)

    def test_simple_division(self) -> None:
        """Test basic division of two numbers."""
        # ARRANGE
        equation = "20 4 /"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(5)

    def test_modulo_operation(self) -> None:
        """Test modulo operation."""
        # ARRANGE
        equation = "10 3 %"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(1)

    def test_power_operation(self) -> None:
        """Test exponentiation operation."""
        # ARRANGE
        equation = "2 8 **"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(256)

    def test_floor_division(self) -> None:
        """Test floor division operation."""
        # ARRANGE
        equation = "10 3 //"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(3)

    def test_abs_unary_operator_positive(self) -> None:
        """Test absolute value of positive number."""
        # ARRANGE
        equation = "5 abs"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(5)

    def test_abs_unary_operator_negative(self) -> None:
        """Test absolute value of negative number."""
        # ARRANGE
        equation = "-5 abs"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(5)

    def test_sqrt_unary_operator(self) -> None:
        """Test square root operation."""
        # ARRANGE
        equation = "16 sqrt"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(4)

    def test_ceil_unary_operator(self) -> None:
        """Test ceiling operation."""
        # ARRANGE
        equation = "3.2 ceil"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(4)

    def test_floor_unary_operator(self) -> None:
        """Test floor operation."""
        # ARRANGE
        equation = "3.8 floor"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(3)

    def test_complex_expression(self) -> None:
        """Test a complex expression with multiple operations."""
        # ARRANGE
        equation = "15 7 1 1 + - / 3 * 2 1 1 + + -"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(5)

    def test_negative_numbers(self) -> None:
        """Test operations with negative numbers."""
        # ARRANGE
        equation = "-5 -3 +"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(-8)

    def test_decimal_numbers(self) -> None:
        """Test operations with decimal numbers."""
        # ARRANGE
        equation = "1.5 2.5 +"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal("4.0")

    def test_leading_decimal_point(self) -> None:
        """Test numbers with leading decimal point."""
        # ARRANGE
        equation = ".5 .5 +"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal("1.0")

    def test_multiple_whitespace(self) -> None:
        """Test that multiple whitespace characters are handled correctly."""
        # ARRANGE
        equation = "2    3     +"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(5)

    def test_leading_trailing_whitespace(self) -> None:
        """Test that leading and trailing whitespace is handled correctly."""
        # ARRANGE
        equation = "   2 3 +   "

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(5)

    def test_custom_context(self) -> None:
        """Test using a custom decimal context."""
        # ARRANGE
        equation = "1 3 /"
        context = Context(prec=2)

        # ACT
        result = solve_rpn(equation, context=context)

        # ASSERT
        assert result == Decimal("0.33")

    def test_subtraction_order_matters(self) -> None:
        """Test that subtraction applies operands in correct order (10 - 3 = 7)."""
        # ARRANGE
        equation = "10 3 -"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(7)

    def test_division_order_matters(self) -> None:
        """Test that division applies operands in correct order (10 / 2 = 5)."""
        # ARRANGE
        equation = "10 2 /"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(5)

    def test_error_too_few_arguments_binary(self) -> None:
        """Test that error is raised when too few arguments for binary operator."""
        # ARRANGE
        equation = "5 +"

        # ACT & ASSERT
        with pytest.raises(RPNError, match="Too few arguments for operator '\\+'"):
            solve_rpn(equation)

    def test_error_too_few_arguments_unary(self) -> None:
        """Test that error is raised when too few arguments for unary operator."""
        # ARRANGE
        equation = "sqrt"

        # ACT & ASSERT
        with pytest.raises(RPNError, match="Too few arguments for operator 'sqrt'"):
            solve_rpn(equation)

    def test_error_unknown_identifier(self) -> None:
        """Test that error is raised for unknown operators."""
        # ARRANGE
        equation = "5 3 unknown"

        # ACT & ASSERT
        with pytest.raises(RPNError, match="Unknown identifier 'unknown'"):
            solve_rpn(equation)

    def test_error_too_many_operands(self) -> None:
        """Test that error is raised when operands remain after evaluation."""
        # ARRANGE
        equation = "5 3 2 +"

        # ACT & ASSERT
        with pytest.raises(RPNError, match="No remaining operator\\(s\\) for numbers"):
            solve_rpn(equation)

    def test_error_division_by_zero(self) -> None:
        """Test that division by zero raises appropriate error."""
        # ARRANGE
        equation = "5 0 /"

        # ACT & ASSERT
        with pytest.raises(RPNError, match="Division by zero"):
            solve_rpn(equation)

    def test_error_invalid_operation(self) -> None:
        """Test that invalid operations raise appropriate error."""
        # ARRANGE
        equation = "-1 sqrt"

        # ACT & ASSERT
        with pytest.raises(RPNError, match="Invalid operation"):
            solve_rpn(equation)

    def test_empty_expression(self) -> None:
        """Test that empty expression raises appropriate error."""
        # ARRANGE
        equation = ""

        # ACT & ASSERT
        with pytest.raises(RPNError, match="Empty expression"):
            solve_rpn(equation)

    def test_only_whitespace(self) -> None:
        """Test that whitespace-only expression raises appropriate error."""
        # ARRANGE
        equation = "   "

        # ACT & ASSERT
        with pytest.raises(RPNError, match="Empty expression"):
            solve_rpn(equation)


class TestRPNError:
    """Test class for the RPNError exception."""

    def test_rpn_error_message(self) -> None:
        """Test that RPNError stores and returns the correct message."""
        # ARRANGE
        message = "Test error message"

        # ACT
        error = RPNError(message)

        # ASSERT
        assert str(error) == message
        assert error.message == message

    def test_rpn_error_inherits_exception(self) -> None:
        """Test that RPNError properly inherits from Exception."""
        # ARRANGE
        error = RPNError("Test")

        # ACT & ASSERT
        assert isinstance(error, Exception)
