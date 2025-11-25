# Copyright (c) 2025 Nicholas Butterly
"""Tests for `rpn._core`."""

from __future__ import annotations

import decimal
import importlib
from decimal import Context, Decimal
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from collections.abc import Callable

core = importlib.import_module("rpn._core")
BinaryOperatorSymbol = core.BinaryOperatorSymbol
RPNError = core.RPNError
UnaryOperatorSymbol = core.UnaryOperatorSymbol
binary_ops = core.binary_ops
solve_rpn = core.solve_rpn
unary_ops = core.unary_ops


@pytest.fixture(name="high_precision_context")
def fixture_high_precision_context() -> Context:
    """Provide a decimal context with intentionally low precision to surface rounding.

    Returns
    -------
    Context
        A context limited to two digits of precision.

    """
    return Context(prec=2, traps=decimal.getcontext().traps.copy())


@pytest.fixture(name="expression_joiner")
def fixture_expression_joiner() -> Callable[..., str]:
    """Return a helper that joins tokens into a canonical equation string.

    Returns
    -------
    Callable[..., str]
        A function that concatenates tokens with single spaces.

    """

    def _join(*tokens: str) -> str:
        return " ".join(tokens)

    return _join


class TestSolveRpn:
    """Unit tests covering the `solve_rpn` function."""

    @pytest.mark.parametrize(
        ("equation", "expected"),
        [
            pytest.param("3 5 +", Decimal(8), id="addition"),
            pytest.param("5 3 -", Decimal(2), id="subtraction"),
            pytest.param("5 3 *", Decimal(15), id="multiplication"),
            pytest.param("10 2 /", Decimal(5), id="true_division"),
            pytest.param("10 3 //", Decimal(3), id="floor_division"),
            pytest.param("10 3 %", Decimal(1), id="modulo"),
            pytest.param("2 8 **", Decimal(256), id="power"),
        ],
    )
    def test_binary_operations(self, equation: str, expected: Decimal) -> None:
        """Binary operators honor canonical operand order."""
        # ARRANGE

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("equation", "expected"),
        [
            pytest.param("5 abs", Decimal(5), id="absolute-positive"),
            pytest.param("-5 abs", Decimal(5), id="absolute-negative"),
            pytest.param("9 sqrt", Decimal(3), id="sqrt"),
            pytest.param("3.1 ceil", Decimal(4), id="ceil"),
            pytest.param("3.9 floor", Decimal(3), id="floor"),
        ],
    )
    def test_unary_operations(self, equation: str, expected: Decimal) -> None:
        """Unary operators transform the top of the stack."""
        # ARRANGE

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == expected

    def test_expression_can_mix_operations(self) -> None:
        """Expressions that mix operator arities resolve to a single value."""
        # ARRANGE
        equation = "3 -4 abs + 7 * 100 10 sqrt - *"

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal("4745.048394651749412732054217")

    def test_whitespace_is_ignored(self, expression_joiner: Callable[..., str]) -> None:
        """Irregular whitespace is tolerated."""
        # ARRANGE
        equation = f"   {expression_joiner('3', '5', '+')}    "

        # ACT
        result = solve_rpn(equation)

        # ASSERT
        assert result == Decimal(8)

    def test_empty_expression_raises(self) -> None:
        """An empty expression is invalid."""
        # ARRANGE

        # ACT / ASSERT
        with pytest.raises(RPNError):
            solve_rpn("")

    def test_invalid_token_raises(self) -> None:
        """Unknown tokens are rejected."""
        # ARRANGE

        # ACT / ASSERT
        with pytest.raises(RPNError):
            solve_rpn("3 a +")

    def test_excess_operands_raise(self) -> None:
        """Expressions with too many operands raise."""
        # ARRANGE

        # ACT / ASSERT
        with pytest.raises(RPNError):
            solve_rpn("3 3 3 +")

    def test_binary_operator_arity_is_enforced(self) -> None:
        """Binary operators require two operands."""
        # ARRANGE

        # ACT / ASSERT
        with pytest.raises(RPNError):
            solve_rpn("3 +")

    def test_unary_operator_arity_is_enforced(self) -> None:
        """Unary operators require a single operand."""
        # ARRANGE

        # ACT / ASSERT
        with pytest.raises(RPNError):
            solve_rpn("abs")

    def test_decimal_errors_propagate(self) -> None:
        """Decimal-specific errors bubble up for edge cases."""
        # ARRANGE

        # ACT / ASSERT
        with pytest.raises(decimal.InvalidOperation):
            solve_rpn("-5 sqrt")

        with pytest.raises(decimal.DivisionByZero):
            solve_rpn("5 0 /")

    def test_custom_context_is_respected(
        self,
        high_precision_context: Context,
    ) -> None:
        """A supplied decimal context controls rounding behavior."""
        # ARRANGE

        # ACT
        result = solve_rpn("10 3 /", context=high_precision_context)

        # ASSERT
        assert result == Decimal("3.3")


class TestRpnError:
    """Tests for the `RPNError` exception."""

    def test_string_representation(self) -> None:
        """The error message is echoed when coerced to str."""
        # ARRANGE
        message = "boom"
        error = RPNError(message)

        # ACT
        rendered = str(error)

        # ASSERT
        assert rendered == message


class TestBinaryOperatorSymbol:
    """Tests for the `BinaryOperatorSymbol` enum."""

    def test_expected_members_exist(self) -> None:
        """All binary operators are present."""
        # ARRANGE
        expected = {
            "+",
            "-",
            "*",
            "/",
            "%",
            "**",
            "//",
        }

        # ACT
        members = {symbol.value for symbol in BinaryOperatorSymbol}

        # ASSERT
        assert members == expected


class TestUnaryOperatorSymbol:
    """Tests for the `UnaryOperatorSymbol` enum."""

    def test_expected_members_exist(self) -> None:
        """All unary operators are present."""
        # ARRANGE
        expected = {"abs", "sqrt", "ceil", "floor"}

        # ACT
        members = {symbol.value for symbol in UnaryOperatorSymbol}

        # ASSERT
        assert members == expected


class TestBinaryOpsMapping:
    """Tests for the `binary_ops` mapping."""

    def test_keys_match_enum_values(self) -> None:
        """Exposed binary ops mirror the enum."""
        # ARRANGE

        # ACT
        keys = set(binary_ops.keys())
        enum_values = {symbol.value for symbol in BinaryOperatorSymbol}

        # ASSERT
        assert keys == enum_values


class TestUnaryOpsMapping:
    """Tests for the `unary_ops` mapping."""

    def test_keys_match_enum_values(self) -> None:
        """Exposed unary ops mirror the enum."""
        # ARRANGE

        # ACT
        keys = set(unary_ops.keys())
        enum_values = {symbol.value for symbol in UnaryOperatorSymbol}

        # ASSERT
        assert keys == enum_values
