from __future__ import annotations

from decimal import Context, Decimal, DivisionByZero, InvalidOperation, Overflow

import pytest

from rpn import RPNError, solve_rpn
from rpn.cli import main as cli_main


@pytest.fixture()
def low_precision_context() -> Context:
    """Context fixture to assert that custom precision is honored."""

    return Context(prec=5)


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("3 5 +", Decimal("8")),
        ("-5 3 +", Decimal("-2")),
        ("5 4 + 3 +", Decimal("12")),
        ("3 5 -", Decimal("-2")),
        ("5 3 -", Decimal("2")),
        ("5 4 - 3 -", Decimal("-2")),
        ("3 5 *", Decimal("15")),
        ("5 4 * 3 *", Decimal("60")),
        ("3 5 /", Decimal("0.6")),
        ("5 3 /", Decimal("1.666666666666666666666666667")),
        ("3 5 %", Decimal("3")),
        ("5 3 %", Decimal("2")),
        ("3 5 **", Decimal("243")),
        ("5 3 **", Decimal("125")),
        ("7 3 //", Decimal("2")),
        ("3 7 //", Decimal("0")),
    ],
)
def test_binary_operations(expression: str, expected: Decimal) -> None:
    assert solve_rpn(expression) == expected


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("3 abs", Decimal("3")),
        ("-5 abs", Decimal("5")),
        ("3.4 abs", Decimal("3.4")),
        ("-3.4 abs", Decimal("3.4")),
        ("3 sqrt", Decimal("1.732050807568877293527446342")),
        ("9 sqrt", Decimal("3")),
        ("3.4 ceil", Decimal("4")),
        ("-3.4 ceil", Decimal("-3")),
        ("3.4 floor", Decimal("3")),
        ("-3.4 floor", Decimal("-4")),
    ],
)
def test_unary_operations(expression: str, expected: Decimal) -> None:
    assert solve_rpn(expression) == expected


def test_whitespace_and_complex_stack() -> None:
    assert solve_rpn("  3   -4  abs  +  7  *  10  100  sqrt  -  * ") == Decimal("0")


@pytest.mark.parametrize(
    ("expression", "message"),
    [
        ("", "No equation given"),
        ("   ", "No equation given"),
        ("+", "Too few arguments for operator '+'"),
        ("3 +", "Too few arguments for operator '+'"),
        ("3 3 3 +", "No remaining operator(s) for numbers"),
    ],
)
def test_rpn_errors(expression: str, message: str) -> None:
    with pytest.raises(RPNError) as err:
        solve_rpn(expression)

    assert message in str(err.value)


def test_unknown_identifier() -> None:
    with pytest.raises(RPNError) as err:
        solve_rpn("3 4 a +")

    assert "Unknown identifier 'a'" == str(err.value)


def test_equation_must_be_string() -> None:
    with pytest.raises(TypeError):
        solve_rpn(123)  # type: ignore[arg-type]


def test_decimal_errors() -> None:
    with pytest.raises(InvalidOperation):
        solve_rpn("-9 sqrt")

    with pytest.raises(DivisionByZero):
        solve_rpn("5 0 /")

    with pytest.raises(DivisionByZero):
        solve_rpn("5 0 //")

    with pytest.raises(Overflow):
        solve_rpn("99999999999999 99999999999999 **")


def test_custom_context_precision_is_not_mutated(low_precision_context: Context) -> None:
    result = solve_rpn("1 3 /", context=low_precision_context)
    assert result == Decimal("0.33333")
    assert low_precision_context.prec == 5


def test_cli_success_and_zero_output(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = cli_main(["5 5 -"])
    captured = capsys.readouterr()

    assert exit_code == 0
    assert captured.out.strip() == "0"
    assert captured.err == ""


def test_cli_reports_rpn_errors(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = cli_main(["3 +"])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "Too few arguments for operator '+'" in captured.err


def test_cli_reports_decimal_errors(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = cli_main(["5 0 /"])
    captured = capsys.readouterr()

    assert exit_code == 2
    assert "decimal.DivisionByZero" in captured.err


def test_cli_requires_expression(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = cli_main([])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "No equation given" in captured.err


def test_cli_validates_precision(capsys: pytest.CaptureFixture[str]) -> None:
    exit_code = cli_main(["-p", "0", "3 5 +"])
    captured = capsys.readouterr()

    assert exit_code == 1
    assert "Precision, when provided, must be a positive integer" in captured.err
