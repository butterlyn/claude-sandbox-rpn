# Quick Start Guide

## Installation

```bash
pip install rpn-calc
```

## Basic Usage

```python
from rpn_calc import solve_rpn

# Simple arithmetic
result = solve_rpn("3 4 +")
print(result)  # 7

# More complex
result = solve_rpn("15 7 1 1 + - / 3 * 2 1 1 + + -")
print(result)  # 5
```

## Development Setup

```bash
# Clone and install
git clone https://github.com/yourusername/rpn-calc.git
cd rpn-calc
uv sync

# Run tests
uv run pytest

# Check code quality
uv run ruff check src/ tests/
uv run pyright src/ tests/
```

## What's Included

✅ **300+ lines** of production-ready Python code
✅ **32 comprehensive tests** with 95%+ coverage
✅ **Full type hints** with strict pyright checking
✅ **All ruff rules** enabled
✅ **Complete documentation** with examples
✅ **GitHub Actions CI/CD** for testing, publishing, and docs
✅ **Python 3.10-3.14** support
✅ **Cross-platform** (Linux, macOS, Windows)

## Project Files

- `src/rpn_calc/rpn.py` - Core implementation (277 lines)
- `tests/test_rpn.py` - Comprehensive tests (352 lines)
- `docs/` - Full documentation with Zensical
- `.github/workflows/` - CI/CD pipelines
- `pyproject.toml` - Modern Python project configuration

## Key Features Over Original python-rpn

1. **Fixed operator order bug** for non-commutative operations
2. **Full type safety** with strict type checking
3. **Modern tooling** (uv, ruff, pyright)
4. **Comprehensive tests** with TDD methodology
5. **CI/CD pipeline** with automated publishing
6. **Complete documentation** with examples
7. **Active maintenance** with latest Python versions

## Next Steps

1. Read the [full documentation](docs/index.md)
2. Check out [examples](docs/examples.md)
3. Review [contributing guidelines](docs/contributing.md)
4. Star the repository ⭐
5. Open issues or PRs for improvements

Enjoy using RPN Calc! 🎉
