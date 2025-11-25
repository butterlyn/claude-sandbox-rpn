# Installation

## Requirements

RPN Experimental requires Python 3.10 or later.

## Installing from PyPI

The recommended way to install RPN Experimental is from PyPI using pip:

```bash
pip install rpn-experimental
```

Or using uv (recommended):

```bash
uv add rpn-experimental
```

## Installing from Source

To install from source, clone the repository and install using pip:

```bash
git clone https://github.com/butterlyn/claude-sandbox-rpn.git
cd claude-sandbox-rpn
pip install .
```

## Development Installation

For development, install with the development dependencies:

```bash
git clone https://github.com/butterlyn/claude-sandbox-rpn.git
cd claude-sandbox-rpn
uv sync --all-groups
```

This will install:

- **pytest** and **pytest-cov** for testing
- **ruff** for linting
- **pyright** for type checking
- **mkdocs-material** and **mkdocstrings** for documentation

## Verifying Installation

After installation, you can verify that everything is working:

```python
from rpn_experimental import solve_rpn

result = solve_rpn("2 3 +")
print(result)  # Should print: 5
```
