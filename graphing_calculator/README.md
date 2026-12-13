# Graphing Calculator

[Back to the project overview](../README.md)

This folder contains an interactive calculator for plotting functions and
exploring equations visually. Start it from the repository root:

```bash
python graphing_calculator/main.py
```

## Features

The menu provides:

1. Plot one or more expressions in `x` over a selected horizontal interval.
2. Print a table of `(x, y)` values for a function over a chosen range and
   step.
3. Shade the region above or below a function.
4. Solve two equations in `x` and `y`, print the solutions, and plot
   intersections when each equation can be expressed as a function of `x`.
5. Zoom in or out around a chosen center point.
6. Solve a quadratic and report its coefficients, discriminant, roots, and
   vertex.

## Code organization

[`main.py`](./main.py) contains reusable functions as well as the
`run_graphing_calculator()` menu:

- `parse_expr()` normalizes entered expressions for SymPy.
- `graph_functions()`, `xy_table()`, and `shade_region()` handle function
  plotting and values.
- `solve_and_graph_system()` calculates system solutions and draws graphable
  equations.
- `zoom_graph()` derives graph bounds and uses the standard plotting helper.
- `solve_quadratic()` calculates quadratic properties.

The menu runs only when the file is launched directly. Matplotlib is used to
display plots, while SymPy performs symbolic parsing and solving and NumPy
provides plotting ranges.

## Entering expressions

Use `x` as the independent variable, explicit multiplication such as `2*x`,
and `**` for powers such as `x**2`. The graphing and equation helpers also
normalize `^` to `**`. For systems, use `x` and `y`; equations may be entered
with `=` or as expressions equal to zero.

Plots require a working Matplotlib display backend. Some equations cannot be
drawn as `y` values across the selected x-range; the solver may still return
solutions even when a curve cannot be plotted in that form.

Install dependencies using the steps in the
[project overview](../README.md).

