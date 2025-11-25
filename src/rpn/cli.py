"""Command-line interface for the RPN calculator.

This module provides a CLI entry point for evaluating RPN expressions
from the command line.

Example:
    $ rpn "3 4 + 2 *"
    14
"""

from __future__ import annotations

import argparse
import sys
from decimal import DivisionByZero, InvalidOperation, Overflow
from typing import TYPE_CHECKING

from rpn.calculator import RPNError, solve_rpn

if TYPE_CHECKING:
    from collections.abc import Sequence


def _log_error(message: str, title: str = "Error") -> None:
    """Print an error message to stderr.

    Args:
        message: The error message to display.
        title: The error title/category.
    """
    print(f"rpn: {title}: {message}", file=sys.stderr)


def _create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI.

    Returns:
        The configured argument parser.
    """
    parser = argparse.ArgumentParser(
        prog="rpn",
        description="Evaluate expressions in Reverse Polish Notation (RPN).",
        epilog="""
Examples:
  rpn "3 4 +"       # Addition: 7
  rpn "10 3 -"      # Subtraction: 7
  rpn "3 4 + 2 *"   # Combined: 14
  rpn "-5 abs"      # Absolute value: 5
  rpn "2 sqrt"      # Square root: ~1.414
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "expression",
        nargs="?",
        help="The RPN expression to evaluate (tokens separated by spaces)",
    )
    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version="%(prog)s 0.1.0",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Main entry point for the CLI.

    Args:
        argv: Command line arguments. If None, uses sys.argv.

    Returns:
        Exit code (0 for success, 1 for error).
    """
    parser = _create_parser()
    args = parser.parse_args(argv)

    if args.expression is None:
        _log_error("No expression given")
        parser.print_usage(sys.stderr)
        return 1

    try:
        result = solve_rpn(args.expression)
    except RPNError as err:
        _log_error(err.message)
        return 1
    except (Overflow, InvalidOperation, DivisionByZero) as err:
        _log_error(str(err), f"decimal.{err.__class__.__name__}")
        return 1

    # Format the result nicely (remove trailing zeros for cleaner output)
    normalized = result.normalize()
    print(normalized)
    return 0


if __name__ == "__main__":
    sys.exit(main())
