---
icon: lucide/download
---

# Installation

## Requirements

- Python 3.10 or higher (up to 3.14)
- No external dependencies

## Using pip

```bash
pip install rpn-calc
```

## Using uv

```bash
uv add rpn-calc
```

## Using Poetry

```bash
poetry add rpn-calc
```

## Development Installation

To install for development:

```bash
# Clone the repository
git clone https://github.com/rpn-calc/rpn-calc.git
cd rpn-calc

# Install with uv (recommended)
uv sync

# Or with pip
pip install -e ".[dev]"
```

## Verifying Installation

```python
from rpn_calc import solve_rpn, __version__

print(f"rpn-calc version: {__version__}")
result = solve_rpn("2 3 +")
print(f"2 + 3 = {result}")  # Should print: 2 + 3 = 5
```
