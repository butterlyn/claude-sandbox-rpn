"""Tests for rpn_calc.operators module.

This module contains unit tests for the operator enums, operator
mappings, and operator helper functions.
"""

from __future__ import annotations

from decimal import Decimal

import pytest

from rpn_calc.operators import (
    BINARY_OPS,
    UNARY_OPS,
    BinaryOperator,
    UnaryOperator,
    get_all_operators,
)


class TestBinaryOperator:
    """Test suite for the BinaryOperator string enum."""

    def test_add_value(self) -> None:
        """BinaryOperator.ADD should have value '+'."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.ADD == "+"
        assert BinaryOperator.ADD.value == "+"

    def test_sub_value(self) -> None:
        """BinaryOperator.SUB should have value '-'."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.SUB == "-"
        assert BinaryOperator.SUB.value == "-"

    def test_mul_value(self) -> None:
        """BinaryOperator.MUL should have value '*'."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.MUL == "*"
        assert BinaryOperator.MUL.value == "*"

    def test_div_value(self) -> None:
        """BinaryOperator.DIV should have value '/'."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.DIV == "/"
        assert BinaryOperator.DIV.value == "/"

    def test_mod_value(self) -> None:
        """BinaryOperator.MOD should have value '%'."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.MOD == "%"
        assert BinaryOperator.MOD.value == "%"

    def test_pow_value(self) -> None:
        """BinaryOperator.POW should have value '**'."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.POW == "**"
        assert BinaryOperator.POW.value == "**"

    def test_floordiv_value(self) -> None:
        """BinaryOperator.FLOORDIV should have value '//'."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.FLOORDIV == "//"
        assert BinaryOperator.FLOORDIV.value == "//"

    def test_is_str_enum(self) -> None:
        """BinaryOperator should be usable as a string directly."""
        # ARRANGE
        op = BinaryOperator.ADD

        # ACT & ASSERT
        assert isinstance(op, str)
        assert op + "test" == "+test"

    def test_all_operators_unique(self) -> None:
        """All BinaryOperator values should be unique."""
        # ARRANGE
        values = [op.value for op in BinaryOperator]

        # ACT & ASSERT
        assert len(values) == len(set(values))

    def test_operator_count(self) -> None:
        """BinaryOperator should have exactly 7 operators."""
        # ARRANGE & ACT & ASSERT
        assert len(BinaryOperator) == 7


class TestUnaryOperator:
    """Test suite for the UnaryOperator string enum."""

    def test_abs_value(self) -> None:
        """UnaryOperator.ABS should have value 'abs'."""
        # ARRANGE & ACT & ASSERT
        assert UnaryOperator.ABS == "abs"
        assert UnaryOperator.ABS.value == "abs"

    def test_sqrt_value(self) -> None:
        """UnaryOperator.SQRT should have value 'sqrt'."""
        # ARRANGE & ACT & ASSERT
        assert UnaryOperator.SQRT == "sqrt"
        assert UnaryOperator.SQRT.value == "sqrt"

    def test_ceil_value(self) -> None:
        """UnaryOperator.CEIL should have value 'ceil'."""
        # ARRANGE & ACT & ASSERT
        assert UnaryOperator.CEIL == "ceil"
        assert UnaryOperator.CEIL.value == "ceil"

    def test_floor_value(self) -> None:
        """UnaryOperator.FLOOR should have value 'floor'."""
        # ARRANGE & ACT & ASSERT
        assert UnaryOperator.FLOOR == "floor"
        assert UnaryOperator.FLOOR.value == "floor"

    def test_is_str_enum(self) -> None:
        """UnaryOperator should be usable as a string directly."""
        # ARRANGE
        op = UnaryOperator.SQRT

        # ACT & ASSERT
        assert isinstance(op, str)
        assert op.upper() == "SQRT"

    def test_all_operators_unique(self) -> None:
        """All UnaryOperator values should be unique."""
        # ARRANGE
        values = [op.value for op in UnaryOperator]

        # ACT & ASSERT
        assert len(values) == len(set(values))

    def test_operator_count(self) -> None:
        """UnaryOperator should have exactly 4 operators."""
        # ARRANGE & ACT & ASSERT
        assert len(UnaryOperator) == 4


class TestBinaryOpsMapping:
    """Test suite for the BINARY_OPS mapping."""

    def test_contains_all_binary_operators(self) -> None:
        """BINARY_OPS should contain all BinaryOperator values."""
        # ARRANGE & ACT & ASSERT
        for op in BinaryOperator:
            assert op in BINARY_OPS

    def test_add_function(self) -> None:
        """BINARY_OPS['+'] should correctly add two Decimals."""
        # ARRANGE
        a = Decimal(3)
        b = Decimal(5)

        # ACT
        result = BINARY_OPS["+"](a, b)

        # ASSERT
        assert result == Decimal(8)

    def test_sub_function(self) -> None:
        """BINARY_OPS['-'] should correctly subtract two Decimals."""
        # ARRANGE
        a = Decimal(10)
        b = Decimal(3)

        # ACT
        result = BINARY_OPS["-"](a, b)

        # ASSERT
        assert result == Decimal(7)

    def test_mul_function(self) -> None:
        """BINARY_OPS['*'] should correctly multiply two Decimals."""
        # ARRANGE
        a = Decimal(4)
        b = Decimal(5)

        # ACT
        result = BINARY_OPS["*"](a, b)

        # ASSERT
        assert result == Decimal(20)

    def test_div_function(self) -> None:
        """BINARY_OPS['/'] should correctly divide two Decimals."""
        # ARRANGE
        a = Decimal(20)
        b = Decimal(4)

        # ACT
        result = BINARY_OPS["/"](a, b)

        # ASSERT
        assert result == Decimal(5)

    def test_mod_function(self) -> None:
        """BINARY_OPS['%'] should correctly compute modulo."""
        # ARRANGE
        a = Decimal(17)
        b = Decimal(5)

        # ACT
        result = BINARY_OPS["%"](a, b)

        # ASSERT
        assert result == Decimal(2)

    def test_pow_function(self) -> None:
        """BINARY_OPS['**'] should correctly compute power."""
        # ARRANGE
        a = Decimal(2)
        b = Decimal(3)

        # ACT
        result = BINARY_OPS["**"](a, b)

        # ASSERT
        assert result == Decimal(8)

    def test_floordiv_function(self) -> None:
        """BINARY_OPS['//'] should correctly compute floor division."""
        # ARRANGE
        a = Decimal(17)
        b = Decimal(5)

        # ACT
        result = BINARY_OPS["//"](a, b)

        # ASSERT
        assert result == Decimal(3)

    @pytest.mark.parametrize(
        ("op", "a", "b", "expected"),
        [
            pytest.param("+", "0", "0", "0", id="add_zeros"),
            pytest.param("+", "-5", "3", "-2", id="add_negative"),
            pytest.param("-", "5", "5", "0", id="sub_equal"),
            pytest.param("*", "0", "100", "0", id="mul_zero"),
            pytest.param("*", "-2", "-3", "6", id="mul_negatives"),
            pytest.param("/", "1", "4", "0.25", id="div_fraction"),
            pytest.param("%", "10", "3", "1", id="mod_positive"),
            pytest.param("**", "10", "0", "1", id="pow_zero_exponent"),
            pytest.param("//", "10", "3", "3", id="floordiv_positive"),
            pytest.param("//", "-7", "3", "-2", id="floordiv_negative"),
        ],
    )
    def test_binary_ops_various_inputs(
        self, op: str, a: str, b: str, expected: str
    ) -> None:
        """BINARY_OPS functions should handle various input combinations."""
        # ARRANGE
        dec_a = Decimal(a)
        dec_b = Decimal(b)

        # ACT
        result = BINARY_OPS[op](dec_a, dec_b)

        # ASSERT
        assert result == Decimal(expected)


class TestUnaryOpsMapping:
    """Test suite for the UNARY_OPS mapping."""

    def test_contains_all_unary_operators(self) -> None:
        """UNARY_OPS should contain all UnaryOperator values."""
        # ARRANGE & ACT & ASSERT
        for op in UnaryOperator:
            assert op in UNARY_OPS

    def test_abs_function_positive(self) -> None:
        """UNARY_OPS['abs'] should return the same value for positive input."""
        # ARRANGE
        value = Decimal(5)

        # ACT
        result = UNARY_OPS["abs"](value)

        # ASSERT
        assert result == Decimal(5)

    def test_abs_function_negative(self) -> None:
        """UNARY_OPS['abs'] should return absolute value for negative input."""
        # ARRANGE
        value = Decimal(-5)

        # ACT
        result = UNARY_OPS["abs"](value)

        # ASSERT
        assert result == Decimal(5)

    def test_sqrt_function(self) -> None:
        """UNARY_OPS['sqrt'] should correctly compute square root."""
        # ARRANGE
        value = Decimal(16)

        # ACT
        result = UNARY_OPS["sqrt"](value)

        # ASSERT
        assert result == Decimal(4)

    def test_ceil_function(self) -> None:
        """UNARY_OPS['ceil'] should correctly round up."""
        # ARRANGE
        value = Decimal("3.2")

        # ACT
        result = UNARY_OPS["ceil"](value)

        # ASSERT
        assert result == Decimal(4)

    def test_floor_function(self) -> None:
        """UNARY_OPS['floor'] should correctly round down."""
        # ARRANGE
        value = Decimal("3.8")

        # ACT
        result = UNARY_OPS["floor"](value)

        # ASSERT
        assert result == Decimal(3)

    @pytest.mark.parametrize(
        ("op", "value", "expected"),
        [
            pytest.param("abs", "0", "0", id="abs_zero"),
            pytest.param("abs", "-0", "0", id="abs_negative_zero"),
            pytest.param("abs", "3.14", "3.14", id="abs_decimal_positive"),
            pytest.param("abs", "-3.14", "3.14", id="abs_decimal_negative"),
            pytest.param("sqrt", "0", "0", id="sqrt_zero"),
            pytest.param("sqrt", "1", "1", id="sqrt_one"),
            pytest.param("sqrt", "4", "2", id="sqrt_perfect_square"),
            pytest.param("sqrt", "9", "3", id="sqrt_nine"),
            pytest.param("ceil", "3.0", "3", id="ceil_whole"),
            pytest.param("ceil", "3.001", "4", id="ceil_small_fraction"),
            pytest.param("ceil", "-3.5", "-3", id="ceil_negative"),
            pytest.param("floor", "3.0", "3", id="floor_whole"),
            pytest.param("floor", "3.999", "3", id="floor_large_fraction"),
            pytest.param("floor", "-3.5", "-4", id="floor_negative"),
        ],
    )
    def test_unary_ops_various_inputs(self, op: str, value: str, expected: str) -> None:
        """UNARY_OPS functions should handle various input combinations."""
        # ARRANGE
        dec_value = Decimal(value)

        # ACT
        result = UNARY_OPS[op](dec_value)

        # ASSERT
        assert result == Decimal(expected)


class TestGetAllOperators:
    """Test suite for the get_all_operators function."""

    def test_returns_frozenset(self) -> None:
        """get_all_operators should return a frozenset."""
        # ARRANGE & ACT
        result = get_all_operators()

        # ASSERT
        assert isinstance(result, frozenset)

    def test_contains_all_binary_operators(self) -> None:
        """get_all_operators should include all binary operator symbols."""
        # ARRANGE
        result = get_all_operators()

        # ACT & ASSERT
        for op in BinaryOperator:
            assert op in result

    def test_contains_all_unary_operators(self) -> None:
        """get_all_operators should include all unary operator symbols."""
        # ARRANGE
        result = get_all_operators()

        # ACT & ASSERT
        for op in UnaryOperator:
            assert op in result

    def test_total_operator_count(self) -> None:
        """get_all_operators should return correct total count."""
        # ARRANGE
        expected_count = len(BinaryOperator) + len(UnaryOperator)

        # ACT
        result = get_all_operators()

        # ASSERT
        assert len(result) == expected_count

    def test_is_immutable(self) -> None:
        """get_all_operators result should be immutable (frozenset)."""
        # ARRANGE
        result = get_all_operators()

        # ACT & ASSERT
        with pytest.raises(AttributeError):
            result.add("new_op")  # type: ignore[attr-defined]
