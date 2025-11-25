# Changelog

All notable changes to RPN Calc will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2024-01-01

### Added

- Initial release of RPN Calc
- Core `solve_rpn()` function for evaluating RPN expressions
- `validate_expression()` function for syntax validation
- `get_supported_operators()` function to list available operators
- Binary operators: `+`, `-`, `*`, `/`, `%`, `//`, `**`
- Unary operators: `abs`, `sqrt`, `ceil`, `floor`
- Custom exception hierarchy:
    - `RPNError` - Base exception
    - `EmptyExpressionError` - Empty input handling
    - `UnknownOperatorError` - Unknown identifier handling
    - `InsufficientOperandsError` - Missing operand handling
    - `ExcessOperandsError` - Extra operand handling
- `BinaryOperator` and `UnaryOperator` string enums
- Full type hints with strict pyright validation
- Support for custom `decimal.Context`
- Comprehensive test suite with 90%+ coverage
- Documentation with Zensical
- GitHub Actions CI/CD pipeline
- Support for Python 3.10 through 3.14

[1.0.0]: https://github.com/example/rpn-calc/releases/tag/v1.0.0
