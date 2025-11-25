# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [0.1.0] - 2024-01-01

### Added

- Initial release of RPN Experimental
- Core `solve_rpn` function for evaluating RPN expressions
- `solve_rpn_safe` function that returns errors instead of raising
- `validate_expression` function for expression validation without evaluation
- `RPNError` exception for RPN input errors
- `BinaryOperator` enum with support for:
  - Addition (`+`)
  - Subtraction (`-`)
  - Multiplication (`*`)
  - True division (`/`)
  - Modulo (`%`)
  - Floor division (`//`)
  - Exponentiation (`**`)
- `UnaryOperator` enum with support for:
  - Absolute value (`abs`)
  - Square root (`sqrt`)
  - Ceiling (`ceil`)
  - Floor (`floor`)
- Arbitrary precision decimal arithmetic using Python's `Decimal` type
- Full type hints and strict Pyright type checking
- Comprehensive test suite with 99%+ coverage
- NumPy-style docstrings
- MkDocs documentation with Material theme
- GitHub Actions CI/CD workflows for:
  - Testing (pytest)
  - Linting (ruff)
  - Type checking (pyright)
  - Documentation building
  - PyPI publishing
- Support for Python 3.10 through 3.14

[Unreleased]: https://github.com/butterlyn/claude-sandbox-rpn/compare/v0.1.0...HEAD
[0.1.0]: https://github.com/butterlyn/claude-sandbox-rpn/releases/tag/v0.1.0
