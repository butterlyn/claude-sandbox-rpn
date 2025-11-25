"""Tests for the operator enums and functions."""

from decimal import Decimal

import pytest

from rpn_experimental import BinaryOperator, UnaryOperator
from rpn_experimental.operators import get_binary_operators, get_unary_operators


class TestBinaryOperator:
    """Tests for the BinaryOperator enum."""

    def test_add_value(self) -> None:
        """BinaryOperator.ADD should have value '+'."""
        # Act & Assert
        assert BinaryOperator.ADD.value == "+"
        assert BinaryOperator.ADD == "+"

    def test_sub_value(self) -> None:
        """BinaryOperator.SUB should have value '-'."""
        # Act & Assert
        assert BinaryOperator.SUB.value == "-"
        assert BinaryOperator.SUB == "-"

    def test_mul_value(self) -> None:
        """BinaryOperator.MUL should have value '*'."""
        # Act & Assert
        assert BinaryOperator.MUL.value == "*"
        assert BinaryOperator.MUL == "*"

    def test_div_value(self) -> None:
        """BinaryOperator.DIV should have value '/'."""
        # Act & Assert
        assert BinaryOperator.DIV.value == "/"
        assert BinaryOperator.DIV == "/"

    def test_mod_value(self) -> None:
        """BinaryOperator.MOD should have value '%'."""
        # Act & Assert
        assert BinaryOperator.MOD.value == "%"
        assert BinaryOperator.MOD == "%"

    def test_floordiv_value(self) -> None:
        """BinaryOperator.FLOORDIV should have value '//'."""
        # Act & Assert
        assert BinaryOperator.FLOORDIV.value == "//"
        assert BinaryOperator.FLOORDIV == "//"

    def test_pow_value(self) -> None:
        """BinaryOperator.POW should have value '**'."""
        # Act & Assert
        assert BinaryOperator.POW.value == "**"
        assert BinaryOperator.POW == "**"

    def test_all_operators_exist(self) -> None:
        """BinaryOperator should have exactly 7 operators."""
        # Arrange
        expected_operators = {"+", "-", "*", "/", "%", "//", "**"}

        # Act
        actual_operators = {op.value for op in BinaryOperator}

        # Assert
        assert actual_operators == expected_operators

    @pytest.mark.parametrize(
        ("operator", "op1", "op2", "expected"),
        [
            (BinaryOperator.ADD, Decimal(3), Decimal(5), Decimal(8)),
            (BinaryOperator.ADD, Decimal(-5), Decimal(3), Decimal(-2)),
            (BinaryOperator.ADD, Decimal("3.4"), Decimal("2.2"), Decimal("5.6")),
        ],
        ids=["positive_integers", "with_negative", "decimals"],
    )
    def test_add_apply(
        self,
        operator: BinaryOperator,
        op1: Decimal,
        op2: Decimal,
        expected: Decimal,
    ) -> None:
        """BinaryOperator.ADD.apply should correctly add operands.

        Result is op1 + op2.
        """
        # Act
        result = operator.apply(op1, op2)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operator", "op1", "op2", "expected"),
        [
            # apply(op1, op2) computes op1 - op2
            (BinaryOperator.SUB, Decimal(5), Decimal(3), Decimal(2)),  # 5 - 3 = 2
            (BinaryOperator.SUB, Decimal(2), Decimal(-5), Decimal(7)),  # 2 - (-5) = 7
            (BinaryOperator.SUB, Decimal("2.2"), Decimal("3.4"), Decimal("-1.2")),
        ],
        ids=["positive_integers", "with_negative", "decimals"],
    )
    def test_sub_apply(
        self,
        operator: BinaryOperator,
        op1: Decimal,
        op2: Decimal,
        expected: Decimal,
    ) -> None:
        """BinaryOperator.SUB.apply should correctly subtract operands."""
        # Act
        result = operator.apply(op1, op2)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operator", "op1", "op2", "expected"),
        [
            (BinaryOperator.MUL, Decimal(3), Decimal(5), Decimal(15)),
            (BinaryOperator.MUL, Decimal(-2), Decimal(5), Decimal(-10)),
            (BinaryOperator.MUL, Decimal("2.5"), Decimal(4), Decimal(10)),
        ],
        ids=["positive_integers", "with_negative", "decimals"],
    )
    def test_mul_apply(
        self,
        operator: BinaryOperator,
        op1: Decimal,
        op2: Decimal,
        expected: Decimal,
    ) -> None:
        """BinaryOperator.MUL.apply should correctly multiply operands."""
        # Act
        result = operator.apply(op1, op2)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operator", "op1", "op2", "expected"),
        [
            # apply(op1, op2) computes op1 / op2
            (BinaryOperator.DIV, Decimal(6), Decimal(3), Decimal(2)),  # 6 / 3 = 2
            (BinaryOperator.DIV, Decimal(5), Decimal(2), Decimal("2.5")),  # 5 / 2 = 2.5
        ],
        ids=["even_division", "fractional_result"],
    )
    def test_div_apply(
        self,
        operator: BinaryOperator,
        op1: Decimal,
        op2: Decimal,
        expected: Decimal,
    ) -> None:
        """BinaryOperator.DIV.apply should correctly divide operands."""
        # Act
        result = operator.apply(op1, op2)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operator", "op1", "op2", "expected"),
        [
            # apply(op1, op2) computes op1 % op2
            (BinaryOperator.MOD, Decimal(5), Decimal(3), Decimal(2)),  # 5 % 3 = 2
            (BinaryOperator.MOD, Decimal(7), Decimal(3), Decimal(1)),  # 7 % 3 = 1
        ],
        ids=["remainder_2", "remainder_1"],
    )
    def test_mod_apply(
        self,
        operator: BinaryOperator,
        op1: Decimal,
        op2: Decimal,
        expected: Decimal,
    ) -> None:
        """BinaryOperator.MOD.apply should correctly compute modulo."""
        # Act
        result = operator.apply(op1, op2)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operator", "op1", "op2", "expected"),
        [
            # apply(op1, op2) computes op1 // op2
            (BinaryOperator.FLOORDIV, Decimal(7), Decimal(3), Decimal(2)),  # 7 // 3 = 2
            (BinaryOperator.FLOORDIV, Decimal(5), Decimal(3), Decimal(1)),  # 5 // 3 = 1
        ],
        ids=["floor_div_7_by_3", "floor_div_5_by_3"],
    )
    def test_floordiv_apply(
        self,
        operator: BinaryOperator,
        op1: Decimal,
        op2: Decimal,
        expected: Decimal,
    ) -> None:
        """BinaryOperator.FLOORDIV.apply should correctly compute floor division."""
        # Act
        result = operator.apply(op1, op2)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operator", "op1", "op2", "expected"),
        [
            # apply(op1, op2) computes op1 ** op2
            (BinaryOperator.POW, Decimal(3), Decimal(2), Decimal(9)),  # 3 ** 2 = 9
            (BinaryOperator.POW, Decimal(2), Decimal(3), Decimal(8)),  # 2 ** 3 = 8
        ],
        ids=["3_squared", "2_cubed"],
    )
    def test_pow_apply(
        self,
        operator: BinaryOperator,
        op1: Decimal,
        op2: Decimal,
        expected: Decimal,
    ) -> None:
        """BinaryOperator.POW.apply should correctly compute exponentiation."""
        # Act
        result = operator.apply(op1, op2)

        # Assert
        assert result == expected

    def test_can_construct_from_string(self) -> None:
        """BinaryOperator should be constructable from string value."""
        # Act
        op = BinaryOperator("+")

        # Assert
        assert op == BinaryOperator.ADD

    def test_invalid_string_raises_valueerror(self) -> None:
        """BinaryOperator should raise ValueError for invalid string."""
        # Act & Assert
        with pytest.raises(ValueError, match="'invalid' is not a valid BinaryOperator"):
            BinaryOperator("invalid")


class TestUnaryOperator:
    """Tests for the UnaryOperator enum."""

    def test_abs_value(self) -> None:
        """UnaryOperator.ABS should have value 'abs'."""
        # Act & Assert
        assert UnaryOperator.ABS.value == "abs"
        assert UnaryOperator.ABS == "abs"

    def test_sqrt_value(self) -> None:
        """UnaryOperator.SQRT should have value 'sqrt'."""
        # Act & Assert
        assert UnaryOperator.SQRT.value == "sqrt"
        assert UnaryOperator.SQRT == "sqrt"

    def test_ceil_value(self) -> None:
        """UnaryOperator.CEIL should have value 'ceil'."""
        # Act & Assert
        assert UnaryOperator.CEIL.value == "ceil"
        assert UnaryOperator.CEIL == "ceil"

    def test_floor_value(self) -> None:
        """UnaryOperator.FLOOR should have value 'floor'."""
        # Act & Assert
        assert UnaryOperator.FLOOR.value == "floor"
        assert UnaryOperator.FLOOR == "floor"

    def test_all_operators_exist(self) -> None:
        """UnaryOperator should have exactly 4 operators."""
        # Arrange
        expected_operators = {"abs", "sqrt", "ceil", "floor"}

        # Act
        actual_operators = {op.value for op in UnaryOperator}

        # Assert
        assert actual_operators == expected_operators

    @pytest.mark.parametrize(
        ("operand", "expected"),
        [
            (Decimal(3), Decimal(3)),
            (Decimal(-5), Decimal(5)),
            (Decimal("-3.4"), Decimal("3.4")),
            (Decimal(0), Decimal(0)),
        ],
        ids=["positive", "negative", "negative_decimal", "zero"],
    )
    def test_abs_apply(self, operand: Decimal, expected: Decimal) -> None:
        """UnaryOperator.ABS.apply should return absolute value."""
        # Act
        result = UnaryOperator.ABS.apply(operand)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operand", "expected"),
        [
            (Decimal(4), Decimal(2)),
            (Decimal(9), Decimal(3)),
            (Decimal(2), Decimal(2).sqrt()),
        ],
        ids=["sqrt_4", "sqrt_9", "sqrt_2"],
    )
    def test_sqrt_apply(self, operand: Decimal, expected: Decimal) -> None:
        """UnaryOperator.SQRT.apply should return square root."""
        # Act
        result = UnaryOperator.SQRT.apply(operand)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operand", "expected"),
        [
            (Decimal("3.4"), Decimal(4)),
            (Decimal("-3.4"), Decimal(-3)),
            (Decimal(5), Decimal(5)),
            (Decimal("0.1"), Decimal(1)),
        ],
        ids=["positive_decimal", "negative_decimal", "integer", "small_decimal"],
    )
    def test_ceil_apply(self, operand: Decimal, expected: Decimal) -> None:
        """UnaryOperator.CEIL.apply should return ceiling value."""
        # Act
        result = UnaryOperator.CEIL.apply(operand)

        # Assert
        assert result == expected

    @pytest.mark.parametrize(
        ("operand", "expected"),
        [
            (Decimal("3.4"), Decimal(3)),
            (Decimal("-3.4"), Decimal(-4)),
            (Decimal(5), Decimal(5)),
            (Decimal("0.9"), Decimal(0)),
        ],
        ids=["positive_decimal", "negative_decimal", "integer", "small_decimal"],
    )
    def test_floor_apply(self, operand: Decimal, expected: Decimal) -> None:
        """UnaryOperator.FLOOR.apply should return floor value."""
        # Act
        result = UnaryOperator.FLOOR.apply(operand)

        # Assert
        assert result == expected

    def test_can_construct_from_string(self) -> None:
        """UnaryOperator should be constructable from string value."""
        # Act
        op = UnaryOperator("abs")

        # Assert
        assert op == UnaryOperator.ABS

    def test_invalid_string_raises_valueerror(self) -> None:
        """UnaryOperator should raise ValueError for invalid string."""
        # Act & Assert
        with pytest.raises(ValueError, match="'invalid' is not a valid UnaryOperator"):
            UnaryOperator("invalid")


class TestGetBinaryOperators:
    """Tests for the get_binary_operators function."""

    def test_returns_frozenset(self) -> None:
        """get_binary_operators should return a frozenset."""
        # Act
        result = get_binary_operators()

        # Assert
        assert isinstance(result, frozenset)

    def test_contains_all_operators(self) -> None:
        """get_binary_operators should contain all binary operator tokens."""
        # Arrange
        expected = frozenset({"+", "-", "*", "/", "%", "//", "**"})

        # Act
        result = get_binary_operators()

        # Assert
        assert result == expected

    def test_is_immutable(self) -> None:
        """get_binary_operators result should be immutable (frozenset)."""
        # Act
        result = get_binary_operators()

        # Assert - frozenset should not have 'add' method
        assert not hasattr(result, "add")


class TestGetUnaryOperators:
    """Tests for the get_unary_operators function."""

    def test_returns_frozenset(self) -> None:
        """get_unary_operators should return a frozenset."""
        # Act
        result = get_unary_operators()

        # Assert
        assert isinstance(result, frozenset)

    def test_contains_all_operators(self) -> None:
        """get_unary_operators should contain all unary operator tokens."""
        # Arrange
        expected = frozenset({"abs", "sqrt", "ceil", "floor"})

        # Act
        result = get_unary_operators()

        # Assert
        assert result == expected

    def test_is_immutable(self) -> None:
        """get_unary_operators result should be immutable (frozenset)."""
        # Act
        result = get_unary_operators()

        # Assert - frozenset should not have 'add' method
        assert not hasattr(result, "add")
