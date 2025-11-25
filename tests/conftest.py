"""Pytest configuration and shared fixtures for RPN Calculator tests."""

from __future__ import annotations

import decimal
from decimal import Decimal
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from collections.abc import Generator


@pytest.fixture
def default_context() -> decimal.Context:
    """Provide a default decimal context for testing.

    Returns
    -------
    decimal.Context
        A decimal context with maximum precision limits.
    """
    return decimal.Context(
        prec=decimal.MAX_PREC,
        Emax=decimal.MAX_EMAX,
        Emin=decimal.MIN_EMIN,
    )


@pytest.fixture
def limited_precision_context() -> decimal.Context:
    """Provide a decimal context with limited precision for testing.

    Returns
    -------
    decimal.Context
        A decimal context with precision of 10.
    """
    return decimal.Context(prec=10)


@pytest.fixture
def strict_context() -> decimal.Context:
    """Provide a strict decimal context that raises on all signals.

    Returns
    -------
    decimal.Context
        A decimal context configured to raise on division by zero,
        invalid operations, and overflow.
    """
    ctx = decimal.Context(
        prec=28,
        traps=[
            decimal.DivisionByZero,
            decimal.InvalidOperation,
            decimal.Overflow,
        ],
    )
    return ctx


@pytest.fixture
def sample_decimal_values() -> list[Decimal]:
    """Provide a list of sample Decimal values for testing.

    Returns
    -------
    list[Decimal]
        A list of various Decimal values including positive, negative,
        zero, integers, and floating-point numbers.
    """
    return [
        Decimal(0),
        Decimal(1),
        Decimal(-1),
        Decimal("3.14159"),
        Decimal("-2.71828"),
        Decimal(100),
        Decimal("0.001"),
        Decimal("-0.5"),
    ]


@pytest.fixture(autouse=True)
def reset_decimal_context() -> Generator[None, None, None]:
    """Reset the decimal context after each test.

    This fixture ensures tests don't affect each other through
    shared decimal context state.

    Yields
    ------
    None
        Yields control to the test, then resets the context.
    """
    # Store original context
    original_context = decimal.getcontext().copy()

    yield

    # Restore original context
    decimal.setcontext(original_context)
