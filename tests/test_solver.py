"""Tests for the RPN solver module."""

import decimal
from decimal import Decimal

import pytest

from rpn_experimental import RPNError, solve_rpn
from rpn_experimental.solver import solve_rpn_safe, validate_expression


class TestSolveRPNAddition:
    """Tests for addition operations in solve_rpn."""

    def test_simple_addition(self) -> None:
        """solve_rpn should correctly add two positive integers."""
        # Arrange
        expression = "3 5 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 5 + 3

    def test_negative_number_addition(self) -> None:
        """solve_rpn should correctly add with negative numbers."""
        # Arrange
        expression = "-5 3 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 3 + (-5)

    def test_chained_addition(self) -> None:
        """solve_rpn should correctly handle chained addition."""
        # Arrange
        expression = "5 4 + 3 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 3 + (4 + 5)

    def test_decimal_addition(self) -> None:
        """solve_rpn should correctly add decimal numbers."""
        # Arrange
        expression = "3.4 2.2 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal("2.2") + Decimal("3.4")


class TestSolveRPNSubtraction:
    """Tests for subtraction operations in solve_rpn."""

    def test_simple_subtraction(self) -> None:
        """solve_rpn should correctly subtract two positive integers."""
        # Arrange
        expression = "3 5 -"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 5 - 3

    def test_negative_number_subtraction(self) -> None:
        """solve_rpn should correctly subtract with negative numbers."""
        # Arrange
        expression = "-5 2 -"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 2 - (-5)

    def test_subtract_from_negative(self) -> None:
        """solve_rpn should correctly subtract from a negative number."""
        # Arrange
        expression = "5 -2 -"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == (-2) - 5

    def test_decimal_subtraction(self) -> None:
        """solve_rpn should correctly subtract decimal numbers."""
        # Arrange
        expression = "3.4 2.2 -"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal("2.2") - Decimal("3.4")

    def test_chained_subtraction(self) -> None:
        """solve_rpn should correctly handle chained subtraction."""
        # Arrange
        expression = "5 4 - 3 -"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 3 - (4 - 5)


class TestSolveRPNMultiplication:
    """Tests for multiplication operations in solve_rpn."""

    def test_simple_multiplication(self) -> None:
        """solve_rpn should correctly multiply two positive integers."""
        # Arrange
        expression = "3 5 *"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 5 * 3

    def test_negative_number_multiplication(self) -> None:
        """solve_rpn should correctly multiply with negative numbers."""
        # Arrange
        expression = "-5 2 *"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 2 * (-5)

    def test_multiply_by_negative(self) -> None:
        """solve_rpn should correctly multiply by a negative number."""
        # Arrange
        expression = "5 -2 *"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == (-2) * 5

    def test_decimal_multiplication(self) -> None:
        """solve_rpn should correctly multiply decimal numbers."""
        # Arrange
        expression = "3.4 2.2 *"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal("2.2") * Decimal("3.4")

    def test_chained_multiplication(self) -> None:
        """solve_rpn should correctly handle chained multiplication."""
        # Arrange
        expression = "5 4 * 3 *"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 3 * (4 * 5)


class TestSolveRPNDivision:
    """Tests for division operations in solve_rpn."""

    def test_simple_division(self) -> None:
        """solve_rpn should correctly divide two positive integers."""
        # Arrange
        expression = "3 5 /"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(5) / Decimal(3)

    def test_negative_divisor(self) -> None:
        """solve_rpn should correctly divide with negative divisor."""
        # Arrange
        expression = "-6 2 /"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(2) / Decimal(-6)

    def test_negative_dividend(self) -> None:
        """solve_rpn should correctly divide with negative dividend."""
        # Arrange
        expression = "5 -2 /"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(-2) / Decimal(5)

    def test_decimal_division(self) -> None:
        """solve_rpn should correctly divide decimal numbers."""
        # Arrange
        expression = "3.4 2.2 /"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal("2.2") / Decimal("3.4")

    def test_chained_division(self) -> None:
        """solve_rpn should correctly handle chained division."""
        # Arrange
        expression = "5 4 / 3 /"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(3) / (Decimal(4) / Decimal(5))


class TestSolveRPNModulo:
    """Tests for modulo operations in solve_rpn."""

    def test_simple_modulo(self) -> None:
        """solve_rpn should correctly compute modulo."""
        # Arrange
        expression = "3 5 %"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 5 % 3

    def test_negative_divisor_modulo(self) -> None:
        """solve_rpn should correctly compute modulo with negative divisor."""
        # Arrange
        expression = "-5 2 %"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 2 % Decimal(-5)

    def test_negative_dividend_modulo(self) -> None:
        """solve_rpn should correctly compute modulo with negative dividend."""
        # Arrange
        expression = "5 -2 %"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(-2) % 5

    def test_decimal_modulo(self) -> None:
        """solve_rpn should correctly compute modulo with decimals."""
        # Arrange
        expression = "3.4 2.2 %"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal("2.2") % Decimal("3.4")

    def test_chained_modulo(self) -> None:
        """solve_rpn should correctly handle chained modulo."""
        # Arrange
        expression = "5 4 % 3 %"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 3 % (4 % 5)


class TestSolveRPNPower:
    """Tests for exponentiation operations in solve_rpn."""

    def test_simple_power(self) -> None:
        """solve_rpn should correctly compute exponentiation."""
        # Arrange
        expression = "3 5 **"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 5**3

    def test_negative_exponent(self) -> None:
        """solve_rpn should correctly compute with negative exponent."""
        # Arrange
        expression = "-5 2 **"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 2 ** (-5)

    def test_negative_base(self) -> None:
        """solve_rpn should correctly compute with negative base."""
        # Arrange
        expression = "5 -2 **"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == (-2) ** 5

    def test_decimal_power(self) -> None:
        """solve_rpn should correctly compute exponentiation with decimals."""
        # Arrange
        expression = "3.4 2.2 **"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal("2.2") ** Decimal("3.4")

    def test_chained_power(self) -> None:
        """solve_rpn should correctly handle chained exponentiation."""
        # Arrange
        expression = "5 4 ** 3 **"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(3) ** (Decimal(4) ** Decimal(5))


class TestSolveRPNFloorDiv:
    """Tests for floor division operations in solve_rpn."""

    def test_simple_floordiv(self) -> None:
        """solve_rpn should correctly compute floor division."""
        # Arrange
        expression = "3 5 //"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 5 // 3

    def test_negative_divisor_floordiv(self) -> None:
        """solve_rpn should correctly compute floor division with negative divisor."""
        # Arrange
        expression = "-5 2 //"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 2 // Decimal(-5)

    def test_negative_dividend_floordiv(self) -> None:
        """solve_rpn should correctly compute floor division with negative dividend."""
        # Arrange
        expression = "5 -2 //"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(-2) // 5

    def test_decimal_floordiv(self) -> None:
        """solve_rpn should correctly compute floor division with decimals."""
        # Arrange
        expression = "3.4 2.2 //"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal("2.2") // Decimal("3.4")

    def test_chained_floordiv(self) -> None:
        """solve_rpn should correctly handle chained floor division."""
        # Arrange
        expression = "5 7 // 3 //"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 3 // (7 // 5)


class TestSolveRPNUnaryOperators:
    """Tests for unary operators in solve_rpn."""

    def test_abs_positive(self) -> None:
        """solve_rpn should return same value for abs of positive number."""
        # Arrange
        expression = "3 abs"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == abs(3)

    def test_abs_negative(self) -> None:
        """solve_rpn should return positive value for abs of negative number."""
        # Arrange
        expression = "-5 abs"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == abs(-5)

    def test_abs_decimal_positive(self) -> None:
        """solve_rpn should correctly compute abs of positive decimal."""
        # Arrange
        expression = "3.4 abs"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == abs(Decimal("3.4"))

    def test_abs_decimal_negative(self) -> None:
        """solve_rpn should correctly compute abs of negative decimal."""
        # Arrange
        expression = "-3.4 abs"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == abs(Decimal("-3.4"))

    def test_sqrt_integer(self) -> None:
        """solve_rpn should correctly compute square root of integer."""
        # Arrange
        expression = "3 sqrt"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(3).sqrt()

    def test_sqrt_decimal(self) -> None:
        """solve_rpn should correctly compute square root of decimal."""
        # Arrange
        expression = "3.4 sqrt"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal("3.4").sqrt()

    def test_ceil_positive(self) -> None:
        """solve_rpn should correctly compute ceiling of positive decimal."""
        # Arrange
        expression = "3.4 ceil"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(Decimal("3.4").__ceil__())

    def test_ceil_negative(self) -> None:
        """solve_rpn should correctly compute ceiling of negative decimal."""
        # Arrange
        expression = "-3.4 ceil"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(Decimal("-3.4").__ceil__())

    def test_floor_positive(self) -> None:
        """solve_rpn should correctly compute floor of positive decimal."""
        # Arrange
        expression = "3.4 floor"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(Decimal("3.4").__floor__())

    def test_floor_negative(self) -> None:
        """solve_rpn should correctly compute floor of negative decimal."""
        # Arrange
        expression = "-3.4 floor"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(Decimal("-3.4").__floor__())


class TestSolveRPNComplexExpressions:
    """Tests for complex RPN expressions."""

    def test_mixed_operators_expression(self) -> None:
        """solve_rpn should correctly evaluate complex mixed expressions."""
        # Arrange
        expression = "3 -4 abs + 7 * 10 100 sqrt - *"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 0

    def test_readme_example(self) -> None:
        """solve_rpn should correctly evaluate the readme example."""
        # Arrange
        expression = "3.4 -3 abs + 100 sqrt -"

        # Act
        result = solve_rpn(expression)

        # Assert
        # Stack trace:
        # 3.4 → [3.4]
        # -3 → [3.4, -3]
        # abs → [3.4, 3]
        # + → [6.4]  (pop 3, pop 3.4, compute 3+3.4=6.4)
        # 100 → [6.4, 100]
        # sqrt → [6.4, 10]
        # - → [3.6]  (pop 10, pop 6.4, compute 10-6.4=3.6)
        assert result == Decimal("3.6")

    def test_multiple_unary_operators(self) -> None:
        """solve_rpn should correctly handle multiple unary operators in sequence."""
        # Arrange
        expression = "-5 abs sqrt"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(5).sqrt()


class TestSolveRPNErrors:
    """Tests for error handling in solve_rpn."""

    def test_too_few_arguments_for_binary_operator(self) -> None:
        """solve_rpn should raise RPNError for too few arguments for binary op."""
        # Arrange
        expression = "3 +"

        # Act & Assert
        with pytest.raises(RPNError, match="Too few arguments for operator"):
            solve_rpn(expression)

    def test_too_many_operands(self) -> None:
        """solve_rpn should raise RPNError when operands are left on stack."""
        # Arrange
        expression = "3 3 3 +"

        # Act & Assert
        with pytest.raises(RPNError, match="No remaining operator"):
            solve_rpn(expression)

    def test_missing_operator_after_calculation(self) -> None:
        """solve_rpn should raise RPNError when operators are missing."""
        # Arrange
        expression = "3 4 + 3 - *"

        # Act & Assert
        with pytest.raises(RPNError, match="Too few arguments for operator"):
            solve_rpn(expression)

    def test_unknown_identifier(self) -> None:
        """solve_rpn should raise RPNError for unknown identifiers."""
        # Arrange
        expression = "3 4 + a -"

        # Act & Assert
        with pytest.raises(RPNError, match="Unknown identifier 'a'"):
            solve_rpn(expression)

    def test_empty_expression(self) -> None:
        """solve_rpn should raise RPNError for empty expression."""
        # Arrange
        expression = ""

        # Act & Assert
        with pytest.raises(RPNError, match="Empty expression"):
            solve_rpn(expression)

    def test_whitespace_only_expression(self) -> None:
        """solve_rpn should raise RPNError for whitespace-only expression."""
        # Arrange
        expression = "   "

        # Act & Assert
        with pytest.raises(RPNError, match="Empty expression"):
            solve_rpn(expression)

    def test_too_few_arguments_for_unary_operator(self) -> None:
        """solve_rpn should raise RPNError for unary op with empty stack."""
        # Arrange
        expression = "abs"

        # Act & Assert
        with pytest.raises(RPNError, match="Too few arguments for operator"):
            solve_rpn(expression)


class TestSolveRPNDecimalExceptions:
    """Tests for decimal-related exceptions in solve_rpn."""

    def test_overflow(self) -> None:
        """solve_rpn should raise Overflow for extremely large results."""
        # Arrange
        expression = "999999999999999999999999999 9999999999999999 **"

        # Act & Assert
        with pytest.raises(decimal.Overflow):
            solve_rpn(expression)

    def test_invalid_operation_sqrt_negative(self) -> None:
        """solve_rpn should raise InvalidOperation for sqrt of negative."""
        # Arrange
        expression = "-5 sqrt"

        # Act & Assert
        with pytest.raises(decimal.InvalidOperation):
            solve_rpn(expression)

    def test_division_by_zero(self) -> None:
        """solve_rpn should raise DivisionByZero for division by zero."""
        # Arrange
        expression = "0 5 /"

        # Act & Assert
        with pytest.raises(decimal.DivisionByZero):
            solve_rpn(expression)

    def test_floor_division_by_zero(self) -> None:
        """solve_rpn should raise DivisionByZero for floor division by zero."""
        # Arrange
        expression = "0 5 //"

        # Act & Assert
        with pytest.raises(decimal.DivisionByZero):
            solve_rpn(expression)


class TestSolveRPNWhitespace:
    """Tests for whitespace handling in solve_rpn."""

    def test_extra_leading_whitespace(self) -> None:
        """solve_rpn should handle extra leading whitespace."""
        # Arrange
        expression = "  4 3 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 7

    def test_extra_trailing_whitespace(self) -> None:
        """solve_rpn should handle extra trailing whitespace."""
        # Arrange
        expression = "4 3 +   "

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 7

    def test_extra_internal_whitespace(self) -> None:
        """solve_rpn should handle extra internal whitespace."""
        # Arrange
        expression = "4   3 +   5  -"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == -2

    def test_all_extra_whitespace(self) -> None:
        """solve_rpn should handle extra whitespace everywhere."""
        # Arrange
        expression = "  4   3 +   5  -     "

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == -2


class TestSolveRPNContext:
    """Tests for decimal context handling in solve_rpn."""

    def test_custom_context_precision(self) -> None:
        """solve_rpn should respect custom context precision."""
        # Arrange
        context = decimal.Context(prec=3)
        expression = "3 1 /"  # computes 1 / 3

        # Act
        result = solve_rpn(expression, context=context)

        # Assert
        # With precision 3, 1/3 should be 0.333
        assert str(result) == "0.333"

    def test_default_context(self) -> None:
        """solve_rpn should use default context when none provided."""
        # Arrange
        expression = "3 1 /"  # computes 1 / 3

        # Act
        result = solve_rpn(expression)

        # Assert
        # Default precision is 28
        assert len(str(result).replace(".", "")) >= 10


class TestSolveRPNNumberFormats:
    """Tests for various number format handling in solve_rpn."""

    def test_integer_format(self) -> None:
        """solve_rpn should handle plain integers."""
        # Arrange
        expression = "42 8 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == 50

    def test_decimal_with_leading_zero(self) -> None:
        """solve_rpn should handle decimals with leading zero."""
        # Arrange
        expression = "0.5 0.5 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(1)

    def test_decimal_without_leading_zero(self) -> None:
        """solve_rpn should handle decimals without leading zero."""
        # Arrange
        expression = ".5 .5 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(1)

    def test_negative_decimal(self) -> None:
        """solve_rpn should handle negative decimals."""
        # Arrange
        expression = "-0.5 -0.5 +"

        # Act
        result = solve_rpn(expression)

        # Assert
        assert result == Decimal(-1)


class TestSolveRPNSafe:
    """Tests for the solve_rpn_safe function."""

    def test_returns_decimal_on_success(self) -> None:
        """solve_rpn_safe should return Decimal on success."""
        # Arrange
        expression = "3 5 +"

        # Act
        result = solve_rpn_safe(expression)

        # Assert
        assert isinstance(result, Decimal)
        assert result == Decimal(8)

    def test_returns_rpnerror_on_rpn_error(self) -> None:
        """solve_rpn_safe should return RPNError instead of raising."""
        # Arrange
        expression = "3 +"

        # Act
        result = solve_rpn_safe(expression)

        # Assert
        assert isinstance(result, RPNError)
        assert "Too few arguments" in str(result)

    def test_returns_decimal_exception_on_decimal_error(self) -> None:
        """solve_rpn_safe should return DecimalException instead of raising."""
        # Arrange
        expression = "-5 sqrt"

        # Act
        result = solve_rpn_safe(expression)

        # Assert
        assert isinstance(result, decimal.DecimalException)


class TestValidateExpression:
    """Tests for the validate_expression function."""

    def test_valid_expression_returns_true(self) -> None:
        """validate_expression should return (True, None) for valid expression."""
        # Arrange
        expression = "3 5 +"

        # Act
        is_valid, error = validate_expression(expression)

        # Assert
        assert is_valid is True
        assert error is None

    def test_too_few_arguments_returns_error(self) -> None:
        """validate_expression should return error for too few arguments."""
        # Arrange
        expression = "3 +"

        # Act
        is_valid, error = validate_expression(expression)

        # Assert
        assert is_valid is False
        assert error is not None
        assert "Too few arguments" in error

    def test_unknown_identifier_returns_error(self) -> None:
        """validate_expression should return error for unknown identifier."""
        # Arrange
        expression = "3 a +"

        # Act
        is_valid, error = validate_expression(expression)

        # Assert
        assert is_valid is False
        assert error is not None
        assert "Unknown identifier" in error

    def test_too_many_operands_returns_error(self) -> None:
        """validate_expression should return error for too many operands."""
        # Arrange
        expression = "3 5 6"

        # Act
        is_valid, error = validate_expression(expression)

        # Assert
        assert is_valid is False
        assert error is not None
        assert "Too many operands" in error

    def test_empty_expression_returns_error(self) -> None:
        """validate_expression should return error for empty expression."""
        # Arrange
        expression = ""

        # Act
        is_valid, error = validate_expression(expression)

        # Assert
        assert is_valid is False
        assert error is not None
        assert "Empty expression" in error

    def test_complex_valid_expression(self) -> None:
        """validate_expression should validate complex valid expressions."""
        # Arrange
        expression = "3 4 + 5 * 2 -"

        # Act
        is_valid, error = validate_expression(expression)

        # Assert
        assert is_valid is True
        assert error is None

    def test_unary_operator_validation(self) -> None:
        """validate_expression should correctly validate unary operators."""
        # Arrange
        expression = "5 abs sqrt"

        # Act
        is_valid, error = validate_expression(expression)

        # Assert
        assert is_valid is True
        assert error is None

    def test_unary_operator_without_operand(self) -> None:
        """validate_expression should catch unary operator without operand."""
        # Arrange
        expression = "abs"

        # Act
        is_valid, error = validate_expression(expression)

        # Assert
        assert is_valid is False
        assert error is not None
        assert "Too few arguments" in error
