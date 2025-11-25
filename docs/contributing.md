# Contributing

Thank you for considering contributing to RPN Calc! This document provides guidelines and instructions for contributing.

## Development Setup

### Prerequisites

- Python 3.10 or higher
- [uv](https://github.com/astral-sh/uv) package manager

### Setting Up Your Environment

1. Clone the repository:
```bash
git clone https://github.com/yourusername/rpn-calc.git
cd rpn-calc
```

2. Install dependencies:
```bash
uv sync
```

3. Activate the virtual environment:
```bash
source .venv/bin/activate  # On Unix/macOS
# or
.venv\Scripts\activate  # On Windows
```

## Development Workflow

### Running Tests

Run the full test suite:
```bash
uv run pytest
```

Run tests with coverage:
```bash
uv run pytest --cov=rpn_calc --cov-report=html
```

Run specific tests:
```bash
uv run pytest tests/test_rpn.py::TestSolveRpn::test_simple_addition
```

### Code Quality Checks

We use ruff for linting and formatting, and pyright for type checking.

Run ruff:
```bash
uv run ruff check src/ tests/
```

Auto-fix ruff issues:
```bash
uv run ruff check --fix src/ tests/
```

Format code:
```bash
uv run ruff format src/ tests/
```

Run pyright:
```bash
uv run pyright src/ tests/
```

Run all checks:
```bash
uv run pytest && uv run ruff check src/ tests/ && uv run pyright src/ tests/
```

## Code Style Guidelines

### Type Hints

All code must be fully type-hinted:

```python
def solve_rpn(
    equation: str,
    context: Context | None = None,
) -> Decimal:
    """Solve an RPN expression."""
    ...
```

### Docstrings

Use numpy-style docstrings:

```python
def example_function(param1: str, param2: int) -> bool:
    """Brief description.

    Longer description if needed.

    Parameters
    ----------
    param1 : str
        Description of param1.
    param2 : int
        Description of param2.

    Returns
    -------
    bool
        Description of return value.

    Raises
    ------
    ValueError
        When something goes wrong.

    Examples
    --------
    >>> example_function("test", 42)
    True
    """
    ...
```

### Testing

We follow Test-Driven Development (TDD):

1. Write a failing test first
2. Implement the minimum code to pass
3. Refactor while keeping tests green

Test structure:
```python
class TestFeature:
    """Test class for Feature."""

    def test_specific_behavior(self) -> None:
        """Test that specific behavior works correctly."""
        # ARRANGE
        input_data = "test"
        
        # ACT
        result = function(input_data)
        
        # ASSERT
        assert result == expected
```

Guidelines:
- One test file per source file
- One test class per source class/major component
- Use descriptive test names
- Use pytest fixtures for setup/teardown
- Use parametrize for testing multiple cases
- Aim for 95%+ code coverage

### File Organization

```
rpn-calc/
├── src/
│   └── rpn_calc/
│       ├── __init__.py
│       ├── rpn.py
│       └── py.typed
├── tests/
│   ├── __init__.py
│   └── test_rpn.py
├── docs/
│   ├── index.md
│   └── ...
└── pyproject.toml
```

Maintain 1-to-1 mapping between source files and test files.

## Pull Request Process

1. **Fork the repository** and create a new branch:
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes** following the guidelines above

3. **Run all quality checks**:
```bash
uv run pytest
uv run ruff check src/ tests/
uv run pyright src/ tests/
```

4. **Commit your changes** with a descriptive message:
```bash
git commit -m "Add feature: description of your changes"
```

5. **Push to your fork**:
```bash
git push origin feature/your-feature-name
```

6. **Open a Pull Request** with:
   - Clear title and description
   - Reference to any related issues
   - Screenshots/examples if applicable

### PR Requirements

- All tests must pass
- Code coverage must not decrease
- All linting checks must pass
- All type checking must pass
- Documentation must be updated if needed

## Reporting Bugs

When reporting bugs, please include:

1. **Description**: Clear description of the bug
2. **Steps to reproduce**: Minimal code example
3. **Expected behavior**: What should happen
4. **Actual behavior**: What actually happens
5. **Environment**: Python version, OS, etc.

Example:
```python
from rpn_calc import solve_rpn

# Expected: Decimal('7')
# Actual: Raises RPNError
result = solve_rpn("3 4 +")
```

## Feature Requests

We welcome feature requests! Please:

1. Check if the feature already exists or is planned
2. Provide a clear use case
3. Describe the proposed API
4. Include example code if possible

## Code of Conduct

- Be respectful and inclusive
- Accept constructive criticism gracefully
- Focus on what's best for the project
- Show empathy towards other contributors

## Questions?

Feel free to open an issue for any questions about contributing.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
