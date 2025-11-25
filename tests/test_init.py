"""Tests for rpn_calc package public API.

This module tests the public interface exposed by the rpn_calc package
through its __init__.py module.
"""

from __future__ import annotations

from decimal import Decimal

import pytest

import rpn_calc
from rpn_calc import (
    BinaryOperator,
    EmptyExpressionError,
    ExcessOperandsError,
    InsufficientOperandsError,
    RPNError,
    UnaryOperator,
    UnknownOperatorError,
    get_supported_operators,
    solve_rpn,
    validate_expression,
)


class TestPublicAPIExports:
    """Test suite for verifying public API exports."""

    def test_solve_rpn_is_exported(self) -> None:
        """Test that solve_rpn is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "solve_rpn")
        assert rpn_calc.solve_rpn is solve_rpn

    def test_validate_expression_is_exported(self) -> None:
        """Test that validate_expression is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "validate_expression")
        assert rpn_calc.validate_expression is validate_expression

    def test_get_supported_operators_is_exported(self) -> None:
        """Test that get_supported_operators is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "get_supported_operators")
        assert rpn_calc.get_supported_operators is get_supported_operators

    def test_rpn_error_is_exported(self) -> None:
        """Test that RPNError is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "RPNError")
        assert rpn_calc.RPNError is RPNError

    def test_empty_expression_error_is_exported(self) -> None:
        """Test that EmptyExpressionError is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "EmptyExpressionError")
        assert rpn_calc.EmptyExpressionError is EmptyExpressionError

    def test_excess_operands_error_is_exported(self) -> None:
        """Test that ExcessOperandsError is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "ExcessOperandsError")
        assert rpn_calc.ExcessOperandsError is ExcessOperandsError

    def test_insufficient_operands_error_is_exported(self) -> None:
        """Test that InsufficientOperandsError is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "InsufficientOperandsError")
        assert rpn_calc.InsufficientOperandsError is InsufficientOperandsError

    def test_unknown_operator_error_is_exported(self) -> None:
        """Test that UnknownOperatorError is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "UnknownOperatorError")
        assert rpn_calc.UnknownOperatorError is UnknownOperatorError

    def test_binary_operator_enum_is_exported(self) -> None:
        """Test that BinaryOperator enum is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "BinaryOperator")
        assert rpn_calc.BinaryOperator is BinaryOperator

    def test_unary_operator_enum_is_exported(self) -> None:
        """Test that UnaryOperator enum is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "UnaryOperator")
        assert rpn_calc.UnaryOperator is UnaryOperator

    def test_version_is_exported(self) -> None:
        """Test that __version__ is exported from package."""
        # ARRANGE & ACT & ASSERT
        assert hasattr(rpn_calc, "__version__")
        assert isinstance(rpn_calc.__version__, str)


class TestAllExports:
    """Test suite for __all__ export list."""

    def test_all_contains_expected_names(self) -> None:
        """Test that __all__ contains all expected public names."""
        # ARRANGE
        expected_names = {
            "solve_rpn",
            "validate_expression",
            "get_supported_operators",
            "RPNError",
            "EmptyExpressionError",
            "ExcessOperandsError",
            "InsufficientOperandsError",
            "UnknownOperatorError",
            "BinaryOperator",
            "UnaryOperator",
            "__version__",
        }

        # ACT & ASSERT
        assert hasattr(rpn_calc, "__all__")
        assert set(rpn_calc.__all__) == expected_names

    def test_all_items_are_actually_exported(self) -> None:
        """Test that all items in __all__ are actually accessible."""
        # ARRANGE & ACT & ASSERT
        for name in rpn_calc.__all__:
            assert hasattr(rpn_calc, name), f"{name} is in __all__ but not accessible"


class TestPackageUsability:
    """Test suite for package usability through public API."""

    def test_basic_calculation_through_package(self) -> None:
        """Test that basic calculation works through package import."""
        # ARRANGE
        expression = "3 4 +"

        # ACT
        result = rpn_calc.solve_rpn(expression)

        # ASSERT
        assert result == Decimal(7)

    def test_error_handling_through_package(self) -> None:
        """Test that error handling works through package import."""
        # ARRANGE
        expression = "3 +"

        # ACT & ASSERT
        with pytest.raises(rpn_calc.InsufficientOperandsError) as exc_info:
            rpn_calc.solve_rpn(expression)

        assert exc_info.value.operator == "+"

    def test_validation_through_package(self) -> None:
        """Test that validation works through package import."""
        # ARRANGE
        valid_expr = "3 4 +"
        invalid_expr = "3 foo"

        # ACT
        valid_result = rpn_calc.validate_expression(valid_expr)
        invalid_result = rpn_calc.validate_expression(invalid_expr)

        # ASSERT
        assert valid_result[0] is True
        assert invalid_result[0] is False

    def test_operator_enum_usage_through_package(self) -> None:
        """Test that operator enums are usable through package import."""
        # ARRANGE & ACT
        add_op = rpn_calc.BinaryOperator.ADD
        abs_op = rpn_calc.UnaryOperator.ABS

        # ASSERT
        assert add_op == "+"
        assert abs_op == "abs"

    def test_get_operators_through_package(self) -> None:
        """Test that get_supported_operators works through package import."""
        # ARRANGE & ACT
        binary, unary = rpn_calc.get_supported_operators()

        # ASSERT
        assert "+" in binary
        assert "sqrt" in unary


class TestVersionInfo:
    """Test suite for version information."""

    def test_version_is_string(self) -> None:
        """Test that version is a string."""
        # ARRANGE & ACT & ASSERT
        assert isinstance(rpn_calc.__version__, str)

    def test_version_is_valid_semver(self) -> None:
        """Test that version follows semantic versioning format."""
        # ARRANGE
        version = rpn_calc.__version__

        # ACT
        parts = version.split(".")

        # ASSERT
        assert len(parts) >= 2  # At least major.minor
        for part in parts[:3]:  # Check major, minor, patch
            assert part.isdigit() or part.split("-")[0].isdigit()
