"""Unit tests for ``modern_rpn.__init__``."""

from __future__ import annotations

import modern_rpn


class TestInitModule:
    """Tests ensuring the package exports remain stable."""

    def test_re_exports_are_available(self) -> None:
        """The canonical API objects should be accessible from the package root."""
        # ARRANGE
        expected_exports = {
            "BinaryOperator",
            "UnaryOperator",
            "RPNError",
            "solve_rpn",
        }

        # ACT
        available_exports = set(modern_rpn.__all__)

        # ASSERT
        assert expected_exports.issubset(available_exports)
        assert modern_rpn.solve_rpn is not None

    def test_version_string_is_defined(self) -> None:
        """The package should expose a string ``__version__`` attribute."""
        # ARRANGE
        attribute_name = "__version__"

        # ACT
        version_value = getattr(modern_rpn, attribute_name)

        # ASSERT
        assert isinstance(version_value, str)
        assert version_value != ""
