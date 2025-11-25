# Copyright (c) 2025 Nicholas Butterly
"""Tests for `rpn.__init__`."""

from __future__ import annotations

import importlib

from rpn import BinaryOperatorSymbol as PublicBinaryOperatorSymbol
from rpn import RPNError as PublicRPNError
from rpn import UnaryOperatorSymbol as PublicUnaryOperatorSymbol
from rpn import binary_ops as public_binary_ops
from rpn import solve_rpn as public_solve_rpn
from rpn import unary_ops as public_unary_ops

core = importlib.import_module("rpn._core")


class TestInitSolveRpn:
    """Ensure `solve_rpn` is re-exported."""

    def test_solver_aliases_core_function(self) -> None:
        """The public solver points to the implementation."""
        # ARRANGE

        # ACT
        reference = core.solve_rpn

        # ASSERT
        assert public_solve_rpn is reference


class TestInitRpnError:
    """Ensure `RPNError` is re-exported."""

    def test_error_aliases_core_exception(self) -> None:
        """The public error mirrors the implementation."""
        # ARRANGE

        # ACT
        reference = core.RPNError

        # ASSERT
        assert PublicRPNError is reference


class TestInitBinaryOps:
    """Ensure `binary_ops` is re-exported."""

    def test_mapping_matches_core(self) -> None:
        """The binary operator mapping is shared."""
        # ARRANGE

        # ACT
        reference = core.binary_ops

        # ASSERT
        assert public_binary_ops is reference


class TestInitUnaryOps:
    """Ensure `unary_ops` is re-exported."""

    def test_mapping_matches_core(self) -> None:
        """The unary operator mapping is shared."""
        # ARRANGE

        # ACT
        reference = core.unary_ops

        # ASSERT
        assert public_unary_ops is reference


class TestInitBinaryOperatorSymbol:
    """Ensure `BinaryOperatorSymbol` is re-exported."""

    def test_enum_matches_core(self) -> None:
        """The binary operator enum is shared."""
        # ARRANGE

        # ACT
        reference = core.BinaryOperatorSymbol

        # ASSERT
        assert PublicBinaryOperatorSymbol is reference


class TestInitUnaryOperatorSymbol:
    """Ensure `UnaryOperatorSymbol` is re-exported."""

    def test_enum_matches_core(self) -> None:
        """The unary operator enum is shared."""
        # ARRANGE

        # ACT
        reference = core.UnaryOperatorSymbol

        # ASSERT
        assert PublicUnaryOperatorSymbol is reference
