"""Pytest configuration and fixtures for RPN calculator tests."""

import decimal
from collections.abc import Generator
from decimal import Decimal

import pytest


@pytest.fixture
def high_precision_context() -> decimal.Context:
    """Provide a high-precision decimal context.

    Returns:
        A decimal context with 50 decimal places of precision.
    """
    return decimal.Context(prec=50)


@pytest.fixture
def low_precision_context() -> decimal.Context:
    """Provide a low-precision decimal context.

    Returns:
        A decimal context with 5 decimal places of precision.
    """
    return decimal.Context(prec=5)


@pytest.fixture
def strict_context() -> decimal.Context:
    """Provide a strict decimal context that raises on inexact operations.

    Returns:
        A decimal context with strict error handling.
    """
    return decimal.Context(
        prec=28,
        traps=[decimal.Inexact, decimal.Overflow, decimal.DivisionByZero],
    )


@pytest.fixture
def reset_decimal_context() -> Generator[None, None, None]:
    """Reset the decimal context after each test.

    This fixture saves the current context, yields control to the test,
    and then restores the original context.

    Yields:
        None
    """
    original_context = decimal.getcontext()
    yield
    decimal.setcontext(original_context)


@pytest.fixture
def simple_numbers() -> list[str]:
    """Provide a list of simple number expressions.

    Returns:
        A list of single number expressions.
    """
    return ["0", "1", "42", "-5", "3.14", "-0.5", "100", "999"]


@pytest.fixture
def decimal_values() -> dict[str, Decimal]:
    """Provide commonly used decimal values for testing.

    Returns:
        A dictionary mapping names to Decimal values.
    """
    return {
        "zero": Decimal("0"),
        "one": Decimal("1"),
        "two": Decimal("2"),
        "three": Decimal("3"),
        "negative_one": Decimal("-1"),
        "pi": Decimal("3.14159265358979323846"),
        "e": Decimal("2.71828182845904523536"),
        "sqrt_two": Decimal("2").sqrt(),
    }
