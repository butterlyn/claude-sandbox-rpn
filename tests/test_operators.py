"""
Tests for the operators module.
"""
import pytest

from modern_rpn.exceptions import RPNZeroDivisionError
from modern_rpn.operators import Operator, evaluate_operator


class TestOperators:
    """Tests for the Operator enum and evaluate_operator function."""

    @pytest.mark.parametrize(("value", "expected"), [
        ("+", Operator.ADD),
        ("-", Operator.SUBTRACT),
        ("*", Operator.MULTIPLY),
        ("/", Operator.DIVIDE),
        ("^", Operator.POWER),
        ("%", Operator.MODULO),
        ("//", Operator.FLOOR_DIV),
    ])
    def test_operator_enum(self, value: str, expected: Operator) -> None:
        """
        Test that string values map to the correct Operator enum.

        Parameters
        ----------
        value : str
            The string representation of the operator.
        expected : Operator
            The expected Operator enum member.
        """
        # ARRANGE
        # ACT
        result = Operator(value)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(("op", "a", "b", "expected"), [
        (Operator.ADD, 1, 2, 3),
        (Operator.ADD, -1, 1, 0),
        (Operator.SUBTRACT, 5, 3, 2),
        (Operator.MULTIPLY, 2, 3, 6),
        (Operator.DIVIDE, 6, 2, 3),
        (Operator.DIVIDE, 5, 2, 2.5),
        (Operator.POWER, 2, 3, 8),
        (Operator.MODULO, 5, 2, 1),
        (Operator.FLOOR_DIV, 5, 2, 2),
    ])
    def test_evaluate_operator_valid(
        self, op: Operator, a: float, b: float, expected: float
    ) -> None:
        """
        Test evaluating valid operations.

        Parameters
        ----------
        op : Operator
            The operator to evaluate.
        a : float
            The first operand.
        b : float
            The second operand.
        expected : float
            The expected result.
        """
        # ARRANGE
        # ACT
        result = evaluate_operator(op, a, b)

        # ASSERT
        assert result == pytest.approx(expected)

    def test_evaluate_division_by_zero(self) -> None:
        """Test that division by zero raises RPNZeroDivisionError."""
        # ARRANGE
        op = Operator.DIVIDE
        a = 5.0
        b = 0.0

        # ACT & ASSERT
        with pytest.raises(RPNZeroDivisionError):
            evaluate_operator(op, a, b)

    def test_evaluate_floor_div_by_zero(self) -> None:
        """Test that floor division by zero raises RPNZeroDivisionError."""
        # ARRANGE
        op = Operator.FLOOR_DIV
        a = 5.0
        b = 0.0

        # ACT & ASSERT
        with pytest.raises(RPNZeroDivisionError):
            evaluate_operator(op, a, b)

    def test_evaluate_modulo_by_zero(self) -> None:
        """Test that modulo by zero raises RPNZeroDivisionError."""
        # ARRANGE
        op = Operator.MODULO
        a = 5.0
        b = 0.0

        # ACT & ASSERT
        with pytest.raises(RPNZeroDivisionError):
            evaluate_operator(op, a, b)
