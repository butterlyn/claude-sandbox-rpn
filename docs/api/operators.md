# Operators Module

The operators module defines the binary and unary operators supported by the RPN calculator.

## Binary Operators

::: rpn_experimental.operators.BinaryOperator
    options:
      show_root_heading: true
      show_source: true
      members:
        - ADD
        - SUB
        - MUL
        - DIV
        - MOD
        - FLOORDIV
        - POW
        - apply

---

## Unary Operators

::: rpn_experimental.operators.UnaryOperator
    options:
      show_root_heading: true
      show_source: true
      members:
        - ABS
        - SQRT
        - CEIL
        - FLOOR
        - apply

---

## Helper Functions

::: rpn_experimental.operators.get_binary_operators
    options:
      show_root_heading: true
      show_source: true

---

::: rpn_experimental.operators.get_unary_operators
    options:
      show_root_heading: true
      show_source: true
