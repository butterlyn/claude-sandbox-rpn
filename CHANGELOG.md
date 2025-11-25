# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 2025-11-25

### Added
- Initial release of rpn-calc
- Core RPN calculator functionality with `solve_rpn()` function
- Support for binary operators: +, -, *, /, %, **, //
- Support for unary operators: abs, sqrt, ceil, floor
- Custom decimal context support for precision control
- Comprehensive error handling with `RPNError` exception
- Full type hints with strict type checking (pyright)
- 95%+ test coverage with pytest
- Comprehensive documentation with Zensical
- GitHub Actions CI/CD workflows
- Support for Python 3.10 through 3.14

### Features
- Arbitrary precision arithmetic using Python's Decimal type
- Compatible API with python-rpn library
- Modern Python packaging with uv
- Code quality enforced with ruff (all rules enabled)
- Extensive test suite using TDD methodology

### Documentation
- Getting started guide
- API reference
- Usage examples
- Contributing guidelines

[0.1.0]: https://github.com/yourusername/rpn-calc/releases/tag/v0.1.0
