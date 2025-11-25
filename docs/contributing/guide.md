# Contributor Guide

Thank you for your interest in contributing to RPN Experimental! This guide will help you get started.

## Getting Started

### Prerequisites

- Python 3.10 or later
- [uv](https://docs.astral.sh/uv/) (recommended) or pip
- Git

### Setting Up Your Development Environment

1. **Fork and clone the repository**

    ```bash
    git clone https://github.com/YOUR_USERNAME/claude-sandbox-rpn.git
    cd claude-sandbox-rpn
    ```

2. **Install dependencies with uv**

    ```bash
    uv sync --all-groups
    ```

3. **Verify your setup**

    ```bash
    uv run pytest
    uv run ruff check
    uv run pyright
    ```

## Development Workflow

### Making Changes

1. **Create a feature branch**

    ```bash
    git checkout -b feature/your-feature-name
    ```

2. **Write tests first** (TDD approach)

    - Add tests in the `tests/` directory
    - Tests should follow the pattern: `test_<module>.py`
    - Use pytest fixtures and parameterization

3. **Implement your changes**

    - Follow the existing code style
    - Add docstrings in NumPy format
    - Include type hints

4. **Run the test suite**

    ```bash
    uv run pytest
    uv run pytest --cov=rpn_experimental  # With coverage
    ```

5. **Run linting and type checking**

    ```bash
    uv run ruff check src tests
    uv run ruff format src tests
    uv run pyright src tests
    ```

### Code Style

This project follows strict code quality standards:

- **Ruff**: All rules enabled (with minimal exceptions)
- **Pyright**: Strict mode
- **Docstrings**: NumPy style
- **Tests**: pytest with fixtures and parameterization

### Test Guidelines

Tests should follow the Arrange-Act-Assert pattern:

```python
def test_example(self) -> None:
    """Describe what this test verifies."""
    # Arrange
    expression = "3 5 +"

    # Act
    result = solve_rpn(expression)

    # Assert
    assert result == 8
```

Each test should:

- Have a clear docstring explaining what it tests
- Use the AAA pattern with comments
- Test one specific behavior
- Be grouped in test classes by functionality

### Documentation

- Update documentation when adding features
- Follow the existing documentation style
- Preview docs locally with:

    ```bash
    uv run mkdocs serve
    ```

## Submitting Changes

### Pull Request Process

1. **Update the CHANGELOG**

    Add your changes under the `[Unreleased]` section following the [Keep a Changelog](https://keepachangelog.com/) format.

2. **Ensure all checks pass**

    ```bash
    uv run pytest
    uv run ruff check
    uv run pyright
    ```

3. **Create a pull request**

    - Use a clear, descriptive title
    - Reference any related issues
    - Describe your changes in detail

### Commit Message Guidelines

Follow the conventional commits format:

- `feat:` New features
- `fix:` Bug fixes
- `docs:` Documentation changes
- `test:` Test changes
- `refactor:` Code refactoring
- `chore:` Maintenance tasks

Example:

```
feat: add modulo operator support

- Add MOD enum value to BinaryOperator
- Implement modulo operation in apply method
- Add comprehensive tests for modulo
```

## Project Structure

```
claude-sandbox-rpn/
├── src/rpn_experimental/    # Source code
│   ├── __init__.py          # Public API
│   ├── exceptions.py        # Custom exceptions
│   ├── operators.py         # Operator enums
│   ├── solver.py            # Main solver logic
│   └── py.typed             # Type hint marker
├── tests/                   # Test files
│   ├── test_exceptions.py
│   ├── test_operators.py
│   └── test_solver.py
├── docs/                    # Documentation
├── .github/workflows/       # CI/CD workflows
├── pyproject.toml           # Project configuration
└── mkdocs.yml               # Documentation configuration
```

## Getting Help

- **Issues**: Report bugs or request features on [GitHub Issues](https://github.com/butterlyn/claude-sandbox-rpn/issues)
- **Discussions**: Ask questions in [GitHub Discussions](https://github.com/butterlyn/claude-sandbox-rpn/discussions)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
