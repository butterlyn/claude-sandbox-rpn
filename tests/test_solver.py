"""
Tests for the solver module.
"""
import pytest

from modern_rpn.exceptions import MalformedExpressionError, RPNZeroDivisionError
from modern_rpn.solver import solve


class TestSolver:
    """Tests for the solve function."""

    @pytest.mark.parametrize(("expression", "expected"), [
        ("1 2 +", 3.0),
        ("5 3 -", 2.0),
        ("2 3 *", 6.0),
        ("6 2 /", 3.0),
        ("2 3 ^", 8.0),
        ("3 4 + 2 *", 14.0),
        ("5 1 2 + 4 * + 3 -", 14.0),
        ("10.5 2.5 +", 13.0),
        ("-5 3 +", -2.0),
        ("1.5", 1.5),
    ])
    def test_solve_valid_expressions(self, expression: str, expected: float) -> None:
        """
        Test solving valid RPN expressions.

        Parameters
        ----------
        expression : str
            The RPN expression to solve.
        expected : float
            The expected result.
        """
        # ARRANGE
        # ACT
        result = solve(expression)

        # ASSERT
        assert result == pytest.approx(expected)

    def test_solve_empty_string(self) -> None:
        """Test that empty string raises MalformedExpressionError."""
        # ARRANGE
        expression = ""

        # ACT & ASSERT
        with pytest.raises(MalformedExpressionError):
            solve(expression)

    def test_solve_whitespace_string(self) -> None:
        """Test that whitespace string raises MalformedExpressionError."""
        # ARRANGE
        expression = "   "

        # ACT & ASSERT
        with pytest.raises(MalformedExpressionError):
            solve(expression)

    def test_solve_invalid_token(self) -> None:
        """Test that invalid token raises MalformedExpressionError."""
        # ARRANGE
        expression = "1 2 foo"

        # ACT & ASSERT
        with pytest.raises(MalformedExpressionError):
            solve(expression)

    def test_solve_not_enough_operands(self) -> None:
        """Test not enough operands for operator."""
        # ARRANGE
        expression = "1 +"

        # ACT & ASSERT
        with pytest.raises(MalformedExpressionError):
            solve(expression)

    def test_solve_not_enough_operands_empty_stack(self) -> None:
        """Test operator on empty stack."""
        # ARRANGE
        expression = "+"

        # ACT & ASSERT
        with pytest.raises(MalformedExpressionError):
            solve(expression)

    def test_solve_too_many_operands(self) -> None:
        """Test expression leaving multiple values on stack."""
        # ARRANGE
        expression = "1 2 3 +"

        # ACT & ASSERT
        with pytest.raises(MalformedExpressionError):
            solve(expression)

    def test_solve_division_by_zero(self) -> None:
        """Test division by zero propagation."""
        # ARRANGE
        expression = "1 0 /"

        # ACT & ASSERT
        with pytest.raises(RPNZeroDivisionError):
            solve(expression)
