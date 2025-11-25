"""Tests for rpn_calc.operators module.

This module contains comprehensive tests for operator definitions,
enums, and operator helper functions.
"""

from __future__ import annotations

from decimal import Decimal, InvalidOperation

import pytest

from rpn_calc.operators import (
    BINARY_OPERATORS,
    UNARY_OPERATORS,
    BinaryOperator,
    UnaryOperator,
    get_binary_operator,
    get_unary_operator,
    is_binary_operator,
    is_operator,
    is_unary_operator,
)


class TestBinaryOperatorEnum:
    """Test suite for the BinaryOperator string enum."""

    def test_add_value(self) -> None:
        """Test that ADD has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.ADD == "+"
        assert BinaryOperator.ADD.value == "+"

    def test_subtract_value(self) -> None:
        """Test that SUBTRACT has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.SUBTRACT == "-"

    def test_multiply_value(self) -> None:
        """Test that MULTIPLY has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.MULTIPLY == "*"

    def test_divide_value(self) -> None:
        """Test that DIVIDE has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.DIVIDE == "/"

    def test_modulo_value(self) -> None:
        """Test that MODULO has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.MODULO == "%"

    def test_floor_divide_value(self) -> None:
        """Test that FLOOR_DIVIDE has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.FLOOR_DIVIDE == "//"

    def test_power_value(self) -> None:
        """Test that POWER has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert BinaryOperator.POWER == "**"

    def test_all_members_count(self) -> None:
        """Test that there are exactly 7 binary operators."""
        # ARRANGE & ACT & ASSERT
        assert len(BinaryOperator) == 7

    def test_is_string_subclass(self) -> None:
        """Test that BinaryOperator values behave as strings."""
        # ARRANGE
        add_op = BinaryOperator.ADD

        # ACT & ASSERT
        assert isinstance(add_op, str)
        assert add_op + "test" == "+test"


class TestUnaryOperatorEnum:
    """Test suite for the UnaryOperator string enum."""

    def test_abs_value(self) -> None:
        """Test that ABS has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert UnaryOperator.ABS == "abs"
        assert UnaryOperator.ABS.value == "abs"

    def test_sqrt_value(self) -> None:
        """Test that SQRT has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert UnaryOperator.SQRT == "sqrt"

    def test_ceil_value(self) -> None:
        """Test that CEIL has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert UnaryOperator.CEIL == "ceil"

    def test_floor_value(self) -> None:
        """Test that FLOOR has the correct symbol value."""
        # ARRANGE & ACT & ASSERT
        assert UnaryOperator.FLOOR == "floor"

    def test_all_members_count(self) -> None:
        """Test that there are exactly 4 unary operators."""
        # ARRANGE & ACT & ASSERT
        assert len(UnaryOperator) == 4

    def test_is_string_subclass(self) -> None:
        """Test that UnaryOperator values behave as strings."""
        # ARRANGE
        abs_op = UnaryOperator.ABS

        # ACT & ASSERT
        assert isinstance(abs_op, str)
        assert abs_op.upper() == "ABS"


class TestBinaryOperatorFunctions:
    """Test suite for binary operator implementations."""

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal(3), Decimal(4), Decimal(7)),
            (Decimal(-3), Decimal(4), Decimal(1)),
            (Decimal(0), Decimal(0), Decimal(0)),
            (Decimal("1.5"), Decimal("2.5"), Decimal("4.0")),
            (Decimal("-1.5"), Decimal("-2.5"), Decimal("-4.0")),
        ],
        ids=["positive", "mixed_signs", "zeros", "decimals", "negative_decimals"],
    )
    def test_addition(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test addition operator with various inputs."""
        # ARRANGE
        add_func = BINARY_OPERATORS[BinaryOperator.ADD]

        # ACT
        result = add_func(a, b)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal(10), Decimal(3), Decimal(7)),
            (Decimal(3), Decimal(10), Decimal(-7)),
            (Decimal(-5), Decimal(-3), Decimal(-2)),
            (Decimal(0), Decimal(5), Decimal(-5)),
            (Decimal("5.5"), Decimal("2.2"), Decimal("3.3")),
        ],
        ids=["positive", "negative_result", "both_negative", "from_zero", "decimals"],
    )
    def test_subtraction(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test subtraction operator with various inputs."""
        # ARRANGE
        sub_func = BINARY_OPERATORS[BinaryOperator.SUBTRACT]

        # ACT
        result = sub_func(a, b)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal(3), Decimal(4), Decimal(12)),
            (Decimal(-3), Decimal(4), Decimal(-12)),
            (Decimal(-3), Decimal(-4), Decimal(12)),
            (Decimal(0), Decimal(100), Decimal(0)),
            (Decimal("1.5"), Decimal(2), Decimal("3.0")),
        ],
        ids=["positive", "one_negative", "both_negative", "zero", "decimal"],
    )
    def test_multiplication(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test multiplication operator with various inputs."""
        # ARRANGE
        mul_func = BINARY_OPERATORS[BinaryOperator.MULTIPLY]

        # ACT
        result = mul_func(a, b)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal(10), Decimal(2), Decimal(5)),
            (Decimal(7), Decimal(2), Decimal("3.5")),
            (Decimal(-10), Decimal(2), Decimal(-5)),
            (Decimal(1), Decimal(3), Decimal(1) / Decimal(3)),
        ],
        ids=["exact_division", "decimal_result", "negative", "repeating_decimal"],
    )
    def test_division(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test true division operator with various inputs."""
        # ARRANGE
        div_func = BINARY_OPERATORS[BinaryOperator.DIVIDE]

        # ACT
        result = div_func(a, b)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal(10), Decimal(3), Decimal(1)),
            (Decimal(17), Decimal(5), Decimal(2)),
            (Decimal(-10), Decimal(3), Decimal(-1)),
            (Decimal(0), Decimal(5), Decimal(0)),
        ],
        ids=["basic", "larger_numbers", "negative", "zero_dividend"],
    )
    def test_modulo(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test modulo operator with various inputs."""
        # ARRANGE
        mod_func = BINARY_OPERATORS[BinaryOperator.MODULO]

        # ACT
        result = mod_func(a, b)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal(10), Decimal(3), Decimal(3)),
            (Decimal(7), Decimal(2), Decimal(3)),
            (Decimal(-10), Decimal(3), Decimal(-3)),  # Decimal // truncates toward zero
            (Decimal(0), Decimal(5), Decimal(0)),
        ],
        ids=["basic", "half", "negative_truncates_zero", "zero"],
    )
    def test_floor_division(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test floor division operator with various inputs."""
        # ARRANGE
        floordiv_func = BINARY_OPERATORS[BinaryOperator.FLOOR_DIVIDE]

        # ACT
        result = floordiv_func(a, b)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal(2), Decimal(3), Decimal(8)),
            (Decimal(10), Decimal(0), Decimal(1)),
            (Decimal(2), Decimal(-1), Decimal("0.5")),
            (Decimal(4), Decimal("0.5"), Decimal(2)),
        ],
        ids=["basic", "zero_power", "negative_power", "fractional_power"],
    )
    def test_power(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test exponentiation operator with various inputs."""
        # ARRANGE
        pow_func = BINARY_OPERATORS[BinaryOperator.POWER]

        # ACT
        result = pow_func(a, b)

        # ASSERT
        assert result == expected


class TestUnaryOperatorFunctions:
    """Test suite for unary operator implementations."""

    @pytest.mark.parametrize(
        ("x", "expected"),
        [
            (Decimal(5), Decimal(5)),
            (Decimal(-5), Decimal(5)),
            (Decimal(0), Decimal(0)),
            (Decimal("-3.14"), Decimal("3.14")),
        ],
        ids=["positive", "negative", "zero", "negative_decimal"],
    )
    def test_abs(self, x: Decimal, expected: Decimal) -> None:
        """Test absolute value operator with various inputs."""
        # ARRANGE
        abs_func = UNARY_OPERATORS[UnaryOperator.ABS]

        # ACT
        result = abs_func(x)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("x", "expected"),
        [
            (Decimal(4), Decimal(2)),
            (Decimal(16), Decimal(4)),
            (Decimal(100), Decimal(10)),
            (Decimal(0), Decimal(0)),
            (Decimal(2), Decimal(2).sqrt()),
        ],
        ids=["four", "sixteen", "hundred", "zero", "irrational"],
    )
    def test_sqrt(self, x: Decimal, expected: Decimal) -> None:
        """Test square root operator with various inputs."""
        # ARRANGE
        sqrt_func = UNARY_OPERATORS[UnaryOperator.SQRT]

        # ACT
        result = sqrt_func(x)

        # ASSERT
        assert result == expected

    def test_sqrt_negative_raises(self) -> None:
        """Test that square root of negative number raises InvalidOperation."""
        # ARRANGE
        sqrt_func = UNARY_OPERATORS[UnaryOperator.SQRT]
        negative = Decimal(-4)

        # ACT & ASSERT
        with pytest.raises(InvalidOperation):
            sqrt_func(negative)

    @pytest.mark.parametrize(
        ("x", "expected"),
        [
            (Decimal("3.2"), Decimal(4)),
            (Decimal("3.8"), Decimal(4)),
            (Decimal("-3.2"), Decimal(-3)),
            (Decimal("-3.8"), Decimal(-3)),
            (Decimal(5), Decimal(5)),
            (Decimal(0), Decimal(0)),
        ],
        ids=[
            "positive_low",
            "positive_high",
            "negative_low",
            "negative_high",
            "integer",
            "zero",
        ],
    )
    def test_ceil(self, x: Decimal, expected: Decimal) -> None:
        """Test ceiling operator with various inputs."""
        # ARRANGE
        ceil_func = UNARY_OPERATORS[UnaryOperator.CEIL]

        # ACT
        result = ceil_func(x)

        # ASSERT
        assert result == expected

    @pytest.mark.parametrize(
        ("x", "expected"),
        [
            (Decimal("3.2"), Decimal(3)),
            (Decimal("3.8"), Decimal(3)),
            (Decimal("-3.2"), Decimal(-4)),
            (Decimal("-3.8"), Decimal(-4)),
            (Decimal(5), Decimal(5)),
            (Decimal(0), Decimal(0)),
        ],
        ids=[
            "positive_low",
            "positive_high",
            "negative_low",
            "negative_high",
            "integer",
            "zero",
        ],
    )
    def test_floor(self, x: Decimal, expected: Decimal) -> None:
        """Test floor operator with various inputs."""
        # ARRANGE
        floor_func = UNARY_OPERATORS[UnaryOperator.FLOOR]

        # ACT
        result = floor_func(x)

        # ASSERT
        assert result == expected


class TestGetBinaryOperator:
    """Test suite for the get_binary_operator helper function."""

    @pytest.mark.parametrize(
        "symbol",
        ["+", "-", "*", "/", "%", "//", "**"],
        ids=["add", "subtract", "multiply", "divide", "modulo", "floordiv", "power"],
    )
    def test_returns_function_for_valid_symbols(self, symbol: str) -> None:
        """Test that valid symbols return a callable function."""
        # ARRANGE & ACT
        func = get_binary_operator(symbol)

        # ASSERT
        assert func is not None
        assert callable(func)

    @pytest.mark.parametrize(
        "symbol",
        ["abs", "sqrt", "ceil", "floor", "unknown", "", "+++"],
        ids=[
            "unary_abs",
            "unary_sqrt",
            "unary_ceil",
            "unary_floor",
            "unknown",
            "empty",
            "invalid",
        ],
    )
    def test_returns_none_for_invalid_symbols(self, symbol: str) -> None:
        """Test that invalid symbols return None."""
        # ARRANGE & ACT
        func = get_binary_operator(symbol)

        # ASSERT
        assert func is None

    def test_returned_function_works_correctly(self) -> None:
        """Test that returned function performs correct operation."""
        # ARRANGE
        add_func = get_binary_operator("+")

        # ACT
        assert add_func is not None
        result = add_func(Decimal(3), Decimal(4))

        # ASSERT
        assert result == Decimal(7)


class TestGetUnaryOperator:
    """Test suite for the get_unary_operator helper function."""

    @pytest.mark.parametrize(
        "symbol",
        ["abs", "sqrt", "ceil", "floor"],
        ids=["abs", "sqrt", "ceil", "floor"],
    )
    def test_returns_function_for_valid_symbols(self, symbol: str) -> None:
        """Test that valid symbols return a callable function."""
        # ARRANGE & ACT
        func = get_unary_operator(symbol)

        # ASSERT
        assert func is not None
        assert callable(func)

    @pytest.mark.parametrize(
        "symbol",
        ["+", "-", "*", "/", "unknown", "", "ABS", "SQRT"],
        ids=[
            "binary_add",
            "binary_sub",
            "binary_mul",
            "binary_div",
            "unknown",
            "empty",
            "uppercase_abs",
            "uppercase_sqrt",
        ],
    )
    def test_returns_none_for_invalid_symbols(self, symbol: str) -> None:
        """Test that invalid symbols return None."""
        # ARRANGE & ACT
        func = get_unary_operator(symbol)

        # ASSERT
        assert func is None

    def test_returned_function_works_correctly(self) -> None:
        """Test that returned function performs correct operation."""
        # ARRANGE
        abs_func = get_unary_operator("abs")

        # ACT
        assert abs_func is not None
        result = abs_func(Decimal(-5))

        # ASSERT
        assert result == Decimal(5)


class TestIsBinaryOperator:
    """Test suite for the is_binary_operator helper function."""

    @pytest.mark.parametrize(
        "symbol",
        ["+", "-", "*", "/", "%", "//", "**"],
        ids=["add", "subtract", "multiply", "divide", "modulo", "floordiv", "power"],
    )
    def test_returns_true_for_valid_symbols(self, symbol: str) -> None:
        """Test that valid binary operator symbols return True."""
        # ARRANGE & ACT
        result = is_binary_operator(symbol)

        # ASSERT
        assert result is True

    @pytest.mark.parametrize(
        "symbol",
        ["abs", "sqrt", "ceil", "floor", "unknown", "", "1", "++"],
        ids=["abs", "sqrt", "ceil", "floor", "unknown", "empty", "number", "invalid"],
    )
    def test_returns_false_for_invalid_symbols(self, symbol: str) -> None:
        """Test that invalid symbols return False."""
        # ARRANGE & ACT
        result = is_binary_operator(symbol)

        # ASSERT
        assert result is False


class TestIsUnaryOperator:
    """Test suite for the is_unary_operator helper function."""

    @pytest.mark.parametrize(
        "symbol",
        ["abs", "sqrt", "ceil", "floor"],
        ids=["abs", "sqrt", "ceil", "floor"],
    )
    def test_returns_true_for_valid_symbols(self, symbol: str) -> None:
        """Test that valid unary operator symbols return True."""
        # ARRANGE & ACT
        result = is_unary_operator(symbol)

        # ASSERT
        assert result is True

    @pytest.mark.parametrize(
        "symbol",
        ["+", "-", "*", "/", "unknown", "", "ABS", "Sqrt"],
        ids=[
            "add",
            "subtract",
            "multiply",
            "divide",
            "unknown",
            "empty",
            "uppercase",
            "titlecase",
        ],
    )
    def test_returns_false_for_invalid_symbols(self, symbol: str) -> None:
        """Test that invalid symbols return False."""
        # ARRANGE & ACT
        result = is_unary_operator(symbol)

        # ASSERT
        assert result is False


class TestIsOperator:
    """Test suite for the is_operator helper function."""

    @pytest.mark.parametrize(
        "symbol",
        ["+", "-", "*", "/", "%", "//", "**", "abs", "sqrt", "ceil", "floor"],
        ids=[
            "add",
            "subtract",
            "multiply",
            "divide",
            "modulo",
            "floordiv",
            "power",
            "abs",
            "sqrt",
            "ceil",
            "floor",
        ],
    )
    def test_returns_true_for_all_valid_operators(self, symbol: str) -> None:
        """Test that all valid operators return True."""
        # ARRANGE & ACT
        result = is_operator(symbol)

        # ASSERT
        assert result is True

    @pytest.mark.parametrize(
        "symbol",
        ["unknown", "", "1", "++", "ABS", "SQRT", "sin", "cos", "tan"],
        ids=[
            "unknown",
            "empty",
            "number",
            "double_plus",
            "uppercase_abs",
            "uppercase_sqrt",
            "sin",
            "cos",
            "tan",
        ],
    )
    def test_returns_false_for_invalid_symbols(self, symbol: str) -> None:
        """Test that invalid symbols return False."""
        # ARRANGE & ACT
        result = is_operator(symbol)

        # ASSERT
        assert result is False


class TestOperatorMappings:
    """Test suite for BINARY_OPERATORS and UNARY_OPERATORS mappings."""

    def test_binary_operators_contains_all_enum_values(self) -> None:
        """Test that BINARY_OPERATORS contains all BinaryOperator values."""
        # ARRANGE & ACT & ASSERT
        for op in BinaryOperator:
            assert op in BINARY_OPERATORS
            assert BINARY_OPERATORS[op] is not None

    def test_unary_operators_contains_all_enum_values(self) -> None:
        """Test that UNARY_OPERATORS contains all UnaryOperator values."""
        # ARRANGE & ACT & ASSERT
        for op in UnaryOperator:
            assert op in UNARY_OPERATORS
            assert UNARY_OPERATORS[op] is not None

    def test_binary_operators_count_matches_enum(self) -> None:
        """Test that BINARY_OPERATORS has same count as BinaryOperator enum."""
        # ARRANGE & ACT & ASSERT
        assert len(BINARY_OPERATORS) == len(BinaryOperator)

    def test_unary_operators_count_matches_enum(self) -> None:
        """Test that UNARY_OPERATORS has same count as UnaryOperator enum."""
        # ARRANGE & ACT & ASSERT
        assert len(UNARY_OPERATORS) == len(UnaryOperator)
