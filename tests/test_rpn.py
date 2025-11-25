"""Unit tests for the ``modern_rpn.rpn`` module."""

from __future__ import annotations

import decimal
from decimal import Context, Decimal
from typing import Final

import pytest

from modern_rpn.rpn import BinaryOperator, RPNError, UnaryOperator, solve_rpn

HIGH_PRECISION_DIGITS: Final[int] = 40


@pytest.fixture(name="high_precision_context")
def fixture_high_precision_context() -> Context:
    """Provide a context with expanded precision for deterministic rounding."""
    context = Context(prec=42)
    context.Emax = decimal.MAX_EMAX
    context.Emin = decimal.MIN_EMIN
    return context


class TestBinaryOperator:
    """Tests for :class:`modern_rpn.rpn.BinaryOperator`."""

    @pytest.mark.parametrize(
        ("operator", "left", "right", "expected"),
        [
            (BinaryOperator.ADD, Decimal(1), Decimal(2), Decimal(3)),
            (BinaryOperator.SUBTRACT, Decimal(3), Decimal(5), Decimal(-2)),
            (BinaryOperator.MULTIPLY, Decimal(3), Decimal(5), Decimal(15)),
            (BinaryOperator.TRUE_DIVIDE, Decimal(7), Decimal(2), Decimal("3.5")),
            (BinaryOperator.MODULO, Decimal(7), Decimal(3), Decimal(1)),
            (BinaryOperator.POWER, Decimal(2), Decimal(3), Decimal(8)),
            (BinaryOperator.FLOOR_DIVIDE, Decimal(7), Decimal(2), Decimal(3)),
        ],
    )
    def test_apply_executes_expected_operation(
        self,
        operator: BinaryOperator,
        left: Decimal,
        right: Decimal,
        expected: Decimal,
    ) -> None:
        """Binary operators should delegate to the correct arithmetic logic."""
        # ARRANGE
        left_operand = left
        right_operand = right

        # ACT
        result = operator.apply(left_operand, right_operand)

        # ASSERT
        assert result == expected

    def test_string_representation_matches_symbol(self) -> None:
        """Calling ``str`` on an operator should yield its token."""
        # ARRANGE
        operator = BinaryOperator.ADD

        # ACT
        symbol = str(operator)

        # ASSERT
        assert symbol == operator.value


class TestUnaryOperator:
    """Tests for :class:`modern_rpn.rpn.UnaryOperator`."""

    @pytest.mark.parametrize(
        ("operator", "operand", "expected"),
        [
            (UnaryOperator.ABSOLUTE, Decimal(-5), Decimal(5)),
            (UnaryOperator.SQUARE_ROOT, Decimal(49), Decimal(7)),
            (UnaryOperator.CEILING, Decimal("3.2"), Decimal(4)),
            (UnaryOperator.FLOOR, Decimal("3.8"), Decimal(3)),
        ],
    )
    def test_apply_executes_expected_operation(
        self,
        operator: UnaryOperator,
        operand: Decimal,
        expected: Decimal,
    ) -> None:
        """Unary operators should delegate to the correct arithmetic logic."""
        # ARRANGE
        value = operand

        # ACT
        result = operator.apply(value)

        # ASSERT
        assert result == expected


class TestRPNError:
    """Tests for :class:`modern_rpn.rpn.RPNError`."""

    def test_message_round_trips(self) -> None:
        """The stored message should be accessible via ``str``."""
        # ARRANGE
        error = RPNError("bad expression")

        # ACT
        result = str(error)

        # ASSERT
        assert result == "bad expression"


class TestSolveRPN:
    """Tests for :func:`modern_rpn.rpn.solve_rpn`."""

    @pytest.mark.parametrize(
        ("expression", "expected"),
        [
            ("3 4 + 2 *", Decimal(14)),
            ("10 3 - 2 /", Decimal("3.5")),
            ("5 1 2 + 4 * + 3 -", Decimal(14)),
            ("9 4 /", Decimal("2.25")),
        ],
    )
    def test_solves_binary_expressions(
        self,
        expression: str,
        expected: Decimal,
    ) -> None:
        """Expressions containing only binary operators should evaluate correctly."""
        # ARRANGE
        input_expression = expression

        # ACT
        result = solve_rpn(input_expression)

        # ASSERT
        assert result == expected

    def test_solves_unary_expression(self) -> None:
        """Expressions containing unary operators should evaluate correctly."""
        # ARRANGE
        expression = "9 sqrt 2 /"

        # ACT
        result = solve_rpn(expression)

        # ASSERT
        assert result == Decimal("1.5")

    def test_rejects_unknown_tokens(self) -> None:
        """Unknown identifiers should raise ``RPNError``."""
        # ARRANGE
        expression = "3 a +"

        # ACT
        with pytest.raises(RPNError, match="Unknown identifier 'a'") as exc_info:
            solve_rpn(expression)

        # ASSERT
        assert "Unknown identifier" in str(exc_info.value)

    def test_rejects_too_few_arguments(self) -> None:
        """Operators should validate operand count."""
        # ARRANGE
        expression = "3 +"

        # ACT
        with pytest.raises(RPNError, match="Too few arguments") as exc_info:
            solve_rpn(expression)

        # ASSERT
        assert "Too few arguments" in str(exc_info.value)

    def test_rejects_unary_without_operands(self) -> None:
        """Unary operators should also enforce operand presence."""
        # ARRANGE
        expression = "abs"

        # ACT
        with pytest.raises(RPNError, match="Too few arguments") as exc_info:
            solve_rpn(expression)

        # ASSERT
        assert "Too few arguments" in str(exc_info.value)

    def test_rejects_empty_input(self) -> None:
        """Blank expressions should raise ``RPNError``."""
        # ARRANGE
        expression = "   "

        # ACT
        with pytest.raises(RPNError, match="at least one token") as exc_info:
            solve_rpn(expression)

        # ASSERT
        assert "at least one token" in str(exc_info.value)

    def test_propagates_decimal_errors(self) -> None:
        """Underlying decimal errors (e.g., division by zero) should bubble up."""
        # ARRANGE
        expression = "5 0 /"

        # ACT
        with pytest.raises(decimal.DivisionByZero) as exc_info:
            solve_rpn(expression)

        # ASSERT
        assert isinstance(exc_info.value, decimal.DivisionByZero)

    def test_reports_unresolved_stack(self) -> None:
        """Remaining stack values should be reported as an ``RPNError``."""
        # ARRANGE
        expression = "3 4"

        # ACT
        with pytest.raises(RPNError, match="No remaining operator") as exc_info:
            solve_rpn(expression)

        # ASSERT
        assert "No remaining operator" in str(exc_info.value)

    def test_honors_custom_context(self, high_precision_context: Context) -> None:
        """Supplying a context should override the default precision."""
        # ARRANGE
        expression = "1 3 /"

        # ACT
        result = solve_rpn(expression, context=high_precision_context)

        # ASSERT
        fractional_component = format(result, "f").split(".")[1]
        assert len(fractional_component) >= HIGH_PRECISION_DIGITS
