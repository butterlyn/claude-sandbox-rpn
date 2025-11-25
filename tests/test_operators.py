"""Tests for the operators module."""

from decimal import Decimal

import pytest

from rpn.operators import (
    BINARY_OPS,
    UNARY_OPS,
    BinaryOperator,
    UnaryOperator,
    get_binary_operator,
    get_unary_operator,
    is_binary_operator,
    is_unary_operator,
)


class TestOperatorEnums:
    """Test the operator enum definitions."""

    def test_binary_operator_values(self) -> None:
        """Test that BinaryOperator enum has correct values."""
        assert BinaryOperator.ADD.value == "+"
        assert BinaryOperator.SUB.value == "-"
        assert BinaryOperator.MUL.value == "*"
        assert BinaryOperator.DIV.value == "/"
        assert BinaryOperator.MOD.value == "%"
        assert BinaryOperator.FLOORDIV.value == "//"
        assert BinaryOperator.POW.value == "**"

    def test_unary_operator_values(self) -> None:
        """Test that UnaryOperator enum has correct values."""
        assert UnaryOperator.ABS.value == "abs"
        assert UnaryOperator.SQRT.value == "sqrt"
        assert UnaryOperator.CEIL.value == "ceil"
        assert UnaryOperator.FLOOR.value == "floor"

    def test_binary_operator_count(self) -> None:
        """Test that we have exactly 7 binary operators."""
        assert len(BinaryOperator) == 7

    def test_unary_operator_count(self) -> None:
        """Test that we have exactly 4 unary operators."""
        assert len(UnaryOperator) == 4


class TestBinaryOperatorFunctions:
    """Test the binary operator functions."""

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal("3"), Decimal("4"), Decimal("7")),
            (Decimal("-1"), Decimal("1"), Decimal("0")),
            (Decimal("0"), Decimal("0"), Decimal("0")),
        ],
    )
    def test_add(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test addition function."""
        add_func = BINARY_OPS["+"]
        assert add_func(a, b) == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal("10"), Decimal("3"), Decimal("7")),
            (Decimal("3"), Decimal("10"), Decimal("-7")),
            (Decimal("5"), Decimal("5"), Decimal("0")),
        ],
    )
    def test_sub(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test subtraction function."""
        sub_func = BINARY_OPS["-"]
        assert sub_func(a, b) == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal("3"), Decimal("4"), Decimal("12")),
            (Decimal("-3"), Decimal("4"), Decimal("-12")),
            (Decimal("0"), Decimal("100"), Decimal("0")),
        ],
    )
    def test_mul(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test multiplication function."""
        mul_func = BINARY_OPS["*"]
        assert mul_func(a, b) == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal("10"), Decimal("2"), Decimal("5")),
            (Decimal("7"), Decimal("2"), Decimal("3.5")),
        ],
    )
    def test_truediv(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test true division function."""
        div_func = BINARY_OPS["/"]
        assert div_func(a, b) == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal("7"), Decimal("3"), Decimal("2")),
            (Decimal("-7"), Decimal("3"), Decimal("-2")),  # Decimal truncates
        ],
    )
    def test_floordiv(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test floor division function."""
        floordiv_func = BINARY_OPS["//"]
        assert floordiv_func(a, b) == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal("7"), Decimal("3"), Decimal("1")),
            (Decimal("10"), Decimal("5"), Decimal("0")),
        ],
    )
    def test_mod(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test modulo function."""
        mod_func = BINARY_OPS["%"]
        assert mod_func(a, b) == expected

    @pytest.mark.parametrize(
        ("a", "b", "expected"),
        [
            (Decimal("2"), Decimal("3"), Decimal("8")),
            (Decimal("10"), Decimal("0"), Decimal("1")),
        ],
    )
    def test_pow(self, a: Decimal, b: Decimal, expected: Decimal) -> None:
        """Test power function."""
        pow_func = BINARY_OPS["**"]
        assert pow_func(a, b) == expected


class TestUnaryOperatorFunctions:
    """Test the unary operator functions."""

    @pytest.mark.parametrize(
        ("value", "expected"),
        [
            (Decimal("-5"), Decimal("5")),
            (Decimal("5"), Decimal("5")),
            (Decimal("0"), Decimal("0")),
        ],
    )
    def test_abs(self, value: Decimal, expected: Decimal) -> None:
        """Test absolute value function."""
        abs_func = UNARY_OPS["abs"]
        assert abs_func(value) == expected

    @pytest.mark.parametrize(
        ("value", "expected"),
        [
            (Decimal("4"), Decimal("2")),
            (Decimal("100"), Decimal("10")),
            (Decimal("0"), Decimal("0")),
        ],
    )
    def test_sqrt(self, value: Decimal, expected: Decimal) -> None:
        """Test square root function."""
        sqrt_func = UNARY_OPS["sqrt"]
        assert sqrt_func(value) == expected

    @pytest.mark.parametrize(
        ("value", "expected"),
        [
            (Decimal("3.2"), Decimal("4")),
            (Decimal("3"), Decimal("3")),
            (Decimal("-3.2"), Decimal("-3")),
        ],
    )
    def test_ceil(self, value: Decimal, expected: Decimal) -> None:
        """Test ceiling function."""
        ceil_func = UNARY_OPS["ceil"]
        assert ceil_func(value) == expected

    @pytest.mark.parametrize(
        ("value", "expected"),
        [
            (Decimal("3.9"), Decimal("3")),
            (Decimal("3"), Decimal("3")),
            (Decimal("-3.2"), Decimal("-4")),
        ],
    )
    def test_floor(self, value: Decimal, expected: Decimal) -> None:
        """Test floor function."""
        floor_func = UNARY_OPS["floor"]
        assert floor_func(value) == expected


class TestOperatorLookup:
    """Test operator lookup functions."""

    @pytest.mark.parametrize(
        "symbol",
        ["+", "-", "*", "/", "%", "//", "**"],
    )
    def test_get_binary_operator_found(self, symbol: str) -> None:
        """Test that valid binary operators are found."""
        func = get_binary_operator(symbol)
        assert func is not None
        assert callable(func)

    @pytest.mark.parametrize(
        "symbol",
        ["abs", "sqrt", "ceil", "floor"],
    )
    def test_get_unary_operator_found(self, symbol: str) -> None:
        """Test that valid unary operators are found."""
        func = get_unary_operator(symbol)
        assert func is not None
        assert callable(func)

    @pytest.mark.parametrize(
        "symbol",
        ["unknown", "sin", "cos", ""],
    )
    def test_get_binary_operator_not_found(self, symbol: str) -> None:
        """Test that invalid binary operators return None."""
        assert get_binary_operator(symbol) is None

    @pytest.mark.parametrize(
        "symbol",
        ["unknown", "+", "-", ""],
    )
    def test_get_unary_operator_not_found(self, symbol: str) -> None:
        """Test that invalid unary operators return None."""
        assert get_unary_operator(symbol) is None


class TestOperatorChecks:
    """Test operator type check functions."""

    @pytest.mark.parametrize(
        "symbol",
        ["+", "-", "*", "/", "%", "//", "**"],
    )
    def test_is_binary_operator_true(self, symbol: str) -> None:
        """Test that valid binary operators return True."""
        assert is_binary_operator(symbol) is True

    @pytest.mark.parametrize(
        "symbol",
        ["abs", "sqrt", "ceil", "floor"],
    )
    def test_is_unary_operator_true(self, symbol: str) -> None:
        """Test that valid unary operators return True."""
        assert is_unary_operator(symbol) is True

    @pytest.mark.parametrize(
        "symbol",
        ["abs", "sqrt", "unknown", ""],
    )
    def test_is_binary_operator_false(self, symbol: str) -> None:
        """Test that invalid binary operators return False."""
        assert is_binary_operator(symbol) is False

    @pytest.mark.parametrize(
        "symbol",
        ["+", "-", "unknown", ""],
    )
    def test_is_unary_operator_false(self, symbol: str) -> None:
        """Test that invalid unary operators return False."""
        assert is_unary_operator(symbol) is False
