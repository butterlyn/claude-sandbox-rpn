import math
from collections.abc import Callable


class RPNError(Exception):
    """Custom exception for RPN errors."""

    pass


Number = int | float


class RPNCalculator:
    def __init__(self) -> None:
        self.stack: list[Number] = []
        self.operators: dict[str, Callable[..., Number]] = {
            "+": self._add,
            "-": self._subtract,
            "*": self._multiply,
            "/": self._divide,
            "^": self._power,
            "sqrt": self._sqrt,
        }

    def _add(self) -> Number:
        self._check_operands(2)
        b = self.stack.pop()
        a = self.stack.pop()
        return a + b

    def _subtract(self) -> Number:
        self._check_operands(2)
        b = self.stack.pop()
        a = self.stack.pop()
        return a - b

    def _multiply(self) -> Number:
        self._check_operands(2)
        b = self.stack.pop()
        a = self.stack.pop()
        return a * b

    def _divide(self) -> Number:
        self._check_operands(2)
        b = self.stack.pop()
        a = self.stack.pop()
        if b == 0:
            raise ZeroDivisionError("Division by zero")
        return a / b

    def _power(self) -> Number:
        self._check_operands(2)
        b = self.stack.pop()
        a = self.stack.pop()
        return math.pow(a, b)

    def _sqrt(self) -> Number:
        self._check_operands(1)
        a = self.stack.pop()
        if a < 0:
            raise RPNError("Cannot calculate square root of a negative number")
        return math.sqrt(a)

    def _check_operands(self, count: int) -> None:
        if len(self.stack) < count:
            msg = (
                f"Not enough operands on the stack. "
                f"Need {count}, have {len(self.stack)}"
            )
            raise RPNError(msg)

    def evaluate(self, expression: str) -> Number:
        self.stack = []
        if not expression.strip():
            return 0

        tokens = expression.split()

        for token in tokens:
            if token in self.operators:
                result = self.operators[token]()
                self.stack.append(result)
            else:
                try:
                    # Try converting to int first, then float
                    if "." in token:
                        number = float(token)
                    else:
                        number = int(token)
                    self.stack.append(number)
                except ValueError:
                    raise RPNError(f"Unknown token: {token}") from None

        if len(self.stack) != 1:
            msg = (
                f"Invalid expression. "
                f"Stack has {len(self.stack)} items left: {self.stack}"
            )
            raise RPNError(msg)

        return self.stack[0]


def solve(expression: str) -> Number:
    """
    Solves a Reverse Polish Notation expression.

    Args:
        expression: A string containing the RPN expression.

    Returns:
        The result of the calculation (int or float).

    Raises:
        RPNError: If the expression is invalid.
        ZeroDivisionError: If division by zero occurs.
    """
    calculator = RPNCalculator()
    return calculator.evaluate(expression)
