---
icon: lucide/layers
---

# Design Notes

Modern RPN intentionally keeps the code base lean to align with the behaviour
of the original package while still profiting from modern Python ergonomics.

## Module layout

```
rpn/
├── __init__.py        # Re-export-only module for backwards compatibility
└── _core.py          # All implementation details live here
```

Every public object is implemented in `_core.py` and immediately exported
through `rpn.__init__`, which keeps the import surface stable for users who
still rely on `import rpn`.

## Decimal-first approach

- The evaluator stores every stack entry as a `Decimal`.
- Incoming numeric tokens are validated with a permissive, documented regex to
  prevent accidental acceptance of malformed input.
- Custom `decimal.Context` values are honored through `decimal.localcontext`,
  ensuring that rounding, precision, and traps stay local to each evaluation.

## Explicit operator registries

Binary and unary operators are defined once via `Mapping` instances and exposed
through both dictionaries (`binary_ops`, `unary_ops`) and enums
(`BinaryOperatorSymbol`, `UnaryOperatorSymbol`). Downstream consumers can rely
on these registries to introspect or extend the evaluator.

## Error handling

- `RPNError` is raised for syntactic issues (unknown tokens, insufficient
  operands, stray values).
- Numeric issues are surfaced via the original `decimal` exceptions and are
  intentionally *not* wrapped.

## Testing strategy

- One test module per source module.
- One test class per production object to avoid overloading fixtures.
- Parameterization plus fixtures for numeric contexts, whitespace handling, and
  cross-operator expressions.
- 100 % coverage enforced through `coverage.py` and CI.
