"""Shared pytest fixtures for rpn_calc tests.

This module contains fixtures that are shared across multiple test modules.
"""

from __future__ import annotations

import decimal
from decimal import Context, Decimal
from typing import TYPE_CHECKING

import pytest

if TYPE_CHECKING:
    from collections.abc import Callable


@pytest.fixture
def default_context() -> Context:
    """Provide the default decimal context with extended limits.

    Returns
    -------
    Context
        A decimal.Context with maximum exponent limits.
    """
    return Context(Emax=decimal.MAX_EMAX, Emin=decimal.MIN_EMIN)


@pytest.fixture
def low_precision_context() -> Context:
    """Provide a low-precision decimal context for testing.

    Returns
    -------
    Context
        A decimal.Context with 5 digit precision.
    """
    return Context(prec=5, Emax=decimal.MAX_EMAX, Emin=decimal.MIN_EMIN)


@pytest.fixture
def strict_context() -> Context:
    """Provide a strict decimal context that traps all errors.

    Returns
    -------
    Context
        A decimal.Context that raises exceptions for all anomalies.
    """
    ctx = Context(Emax=decimal.MAX_EMAX, Emin=decimal.MIN_EMIN)
    ctx.traps[decimal.DivisionByZero] = True
    ctx.traps[decimal.InvalidOperation] = True
    ctx.traps[decimal.Overflow] = True
    return ctx


@pytest.fixture
def decimal_factory() -> Callable[[str], Decimal]:
    """Provide a factory for creating Decimal values from strings.

    Returns
    -------
    Callable[[str], Decimal]
        A function that creates Decimal instances.
    """

    def factory(value: str) -> Decimal:
        return Decimal(value)

    return factory


@pytest.fixture
def simple_expressions() -> list[tuple[str, str]]:
    """Provide simple RPN expressions for basic testing.

    Returns
    -------
    list[tuple[str, str]]
        List of (expression, expected_result) tuples.

    Notes
    -----
    In RPN "a b op", the operation is performed as b op a in the original
    library's implementation, e.g., "10 3 -" computes 3 - 10 = -7.
    """
    return [
        ("3 5 +", "8"),  # 5 + 3 = 8
        ("10 3 -", "-7"),  # 3 - 10 = -7
        ("4 5 *", "20"),  # 5 * 4 = 20
        ("4 20 /", "5"),  # 20 / 4 = 5
        ("5 17 %", "2"),  # 17 % 5 = 2
        ("3 2 **", "8"),  # 2 ** 3 = 8
        ("5 17 //", "3"),  # 17 // 5 = 3
    ]


@pytest.fixture
def complex_expressions() -> list[tuple[str, str]]:
    """Provide complex RPN expressions for advanced testing.

    Returns
    -------
    list[tuple[str, str]]
        List of (expression, expected_result) tuples.

    Notes
    -----
    Calculations follow original library semantics where "a b op"
    computes b.op(a).
    """
    return [
        ("3 4 + 2 *", "14"),  # (4 + 3) * 2 = 7 * 2 = 14
        ("15 7 1 1 + - / 3 * 2 1 1 + + -", "5"),  # Complex expression
    ]
