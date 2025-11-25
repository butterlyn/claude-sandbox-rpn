"""Public API for the modern_rpn package."""

from importlib import metadata as _metadata

from .rpn import BinaryOperator, RPNError, UnaryOperator, solve_rpn

__all__ = ["BinaryOperator", "RPNError", "UnaryOperator", "__version__", "solve_rpn"]

try:
    __version__ = _metadata.version("modern-rpn")
except (
    _metadata.PackageNotFoundError
):  # pragma: no cover - fallback for editable installs
    __version__ = "0.0.0"
