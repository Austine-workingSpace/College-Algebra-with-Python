# Multi-Function Calculator

[Back to the project overview](../README.md)

This folder contains a menu-driven calculator for algebra and common number
conversions. Run it from the repository root:

```bash
python multi_function_calculator/main.py
```

## What it can do

The menu offers six operations:

1. Solve a proportion of the form `a / b = c / d`. Enter `x` or `?` for the
   unknown.
2. Solve an equation for `x`. Enter an equation such as `2*x + 5 = 15`, or an
   expression such as `x**2 - 4`, which is treated as equal to zero.
3. Simplify the square root of a non-negative integer by extracting square
   factors.
4. Convert a decimal to a simplified fraction and percentage.
5. Convert a fraction to a decimal and percentage. Mixed numbers such as
   `1 1/2` are accepted.
6. Convert a percentage to a decimal and simplified fraction. The percent sign
   is optional.

## Code organization

[`main.py`](./main.py) keeps each calculation in a separate function so the
operations can be reused independently of the menu:

- `solve_proportion()` and `solve_for_x()` use SymPy to solve equations.
- `factor_square_root()` uses prime factorization to extract square factors.
- `from_decimal()`, `from_fraction()`, and `from_percent()` perform
  conversions.
- `run_calculator()` handles prompts, output, and the menu loop.

The menu starts only when `main.py` is run directly. Importing the file does
not start an interactive session.

## Dependencies and input notes

This tool uses SymPy in addition to the Python standard library. Install the
project dependencies by following the setup instructions in the
[project overview](../README.md).

Use explicit multiplication (`2*x`) and Python-style powers (`x**2`) in
equations. Invalid entries are reported in the menu and allow the user to
continue. A proportion denominator must not be zero, and square-root
simplification accepts only non-negative integers.

