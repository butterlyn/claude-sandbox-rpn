from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from decimal import Context, DivisionByZero, InvalidOperation, Overflow

from .evaluator import RPNError, solve_rpn


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point."""

    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.expression is None or not args.expression.strip():
        _log_error("No equation given")
        return 1

    if args.precision is not None and args.precision <= 0:
        _log_error("Precision, when provided, must be a positive integer")
        return 1

    context = Context(prec=args.precision) if args.precision else None
    try:
        result = solve_rpn(args.expression, context=context)
    except RPNError as exc:
        _log_error(exc.message)
        return 1
    except (Overflow, InvalidOperation, DivisionByZero) as exc:
        _log_error(str(exc), prefix=f"decimal.{exc.__class__.__name__}")
        return 2

    print(result)
    return 0


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="rpn",
        description="Evaluate Reverse Polish Notation expressions.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "expression",
        nargs="?",
        help="The RPN expression to evaluate. Wrap quotes to preserve spaces.",
    )
    parser.add_argument(
        "-p",
        "--precision",
        type=int,
        default=None,
        help="Override the Decimal precision for this invocation.",
    )
    return parser


def _log_error(message: str, *, prefix: str = "Error") -> None:
    print(f"rpn: {prefix}: {message}", file=sys.stderr)


if __name__ == "__main__":
    raise SystemExit(main())
