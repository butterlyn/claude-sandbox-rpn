---
icon: lucide/history
---

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-01-01

### Added

- Initial release of rpn-calc library
- `solve_rpn` function for evaluating RPN expressions
- Binary operators: `+`, `-`, `*`, `/`, `%`, `**`, `//`
- Unary operators: `abs`, `sqrt`, `ceil`, `floor`
- `RPNError` exception class for error handling
- `BinaryOperator` and `UnaryOperator` string enums
- `get_all_operators` helper function
- Full type hints (py.typed marker)
- NumPy-style docstrings
- Comprehensive test suite with 95%+ coverage
- Support for Python 3.10 - 3.14
- Custom decimal context support

### Compatibility

- API mirrors the original [python-rpn](https://github.com/augustawind/python-rpn) library
- No CLI functionality (library only)

### Development

- Modern tooling: uv, ruff, pyright
- CI/CD with GitHub Actions
- Documentation with Zensical
