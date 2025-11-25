import pytest

from rpn import RPNCalculator, RPNError, solve


@pytest.fixture
def calculator():
    return RPNCalculator()

@pytest.mark.parametrize("expression, expected", [
    ("1 2 +", 3),
    ("1 2 -", -1),
    ("2 1 -", 1),
    ("3 4 *", 12),
    ("10 2 /", 5),
    ("5 2 /", 2.5),
    ("2 3 ^", 8),
    ("4 sqrt", 2),
    ("1 2 + 4 *", 12),
    ("3 4 5 * -", -17),  # 3 - (4 * 5) = 3 - 20 = -17
])
def test_solve_basic(expression, expected):
    assert solve(expression) == expected

def test_calculator_class(calculator):
    assert calculator.evaluate("1 1 +") == 2

def test_empty_expression():
    assert solve("") == 0

def test_single_number():
    assert solve("42") == 42

def test_invalid_expression():
    with pytest.raises(RPNError):
        solve("1 +")  # Not enough operands

def test_unknown_operator():
    with pytest.raises(RPNError):
        solve("1 2 $")

def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        solve("1 0 /")

def test_sqrt_negative():
    with pytest.raises(RPNError, match="Cannot calculate square root of a negative number"):
        solve("-4 sqrt")

