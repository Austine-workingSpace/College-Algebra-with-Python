# College Algebra with Python

This repository is a small collection of interactive Python tools for exploring
college-algebra topics and related quantitative skills. It is intended for
students, instructors, and anyone who wants to experiment with algebra,
functions, graphs, percentages, introductory financial mathematics, and
CSV-based data visualization.

The tools are separate scripts rather than one installed application. Each
script has its own menu or set of functions, and the graphing and game tools
display visual output. The scripts can be used from a Python environment that
supports their dependencies or, for notebook-oriented features, from Jupyter or
Google Colab.

## Repository contents

Each tool now lives in its own folder. Its `main.py` contains the code and its
`README.md` explains that tool in detail. Start with the component guides below
for usage and implementation notes.

| Folder | What it does | Guide |
| --- | --- | --- |
| [`multi_function_calculator/`](./multi_function_calculator/) | Algebra and number-format conversions | [`README.md`](./multi_function_calculator/README.md) |
| [`graphing_calculator/`](./graphing_calculator/) | Function graphs, equation systems, and quadratics | [`README.md`](./graphing_calculator/README.md) |
| [`financial_calculator/`](./financial_calculator/) | Interest, loan, savings, logarithm, and scientific-notation calculations | [`README.md`](./financial_calculator/README.md) |
| [`math_games/`](./math_games/) | Interactive coordinate, algebra, and projectile games | [`README.md`](./math_games/README.md) |
| [`data_graph_explorer/`](./data_graph_explorer/) | CSV loading, column selection, plots, and descriptive interpretation | [`README.md`](./data_graph_explorer/README.md) |

## Getting started

### Requirements

- Python 3
- The third-party libraries used by the tools:
  - `sympy`
  - `numpy`
  - `matplotlib`
  - `pandas`
  - `ipywidgets`

Create and activate a virtual environment from the repository root, then install
the dependencies:

```bash
python -m venv .venv
```

On macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install the libraries:

```bash
python -m pip install sympy numpy matplotlib pandas ipywidgets
```

The repository does not currently include a dependency lockfile, a
`requirements.txt`, or an automated test suite. If you add or update
dependencies, record them in a dependency file so future users can reproduce
the environment.

### Start a tool

Run a tool from the repository root. Each `main.py` starts its interactive
menu when executed directly:

```bash
python multi_function_calculator/main.py
python graphing_calculator/main.py
python financial_calculator/main.py
python math_games/main.py
python data_graph_explorer/main.py
```

To reuse the functions without launching a menu, import or execute the relevant
`main.py` in your own Python code. Each file guards its menu with
`if __name__ == "__main__":`, so importing it does not start an interactive
session.

The menus use `input()` and `print()`. Graphs require a working Matplotlib
display backend. The projectile game's slider mode uses `ipywidgets` and is
best run in Jupyter or Google Colab; its manual-coefficient mode and the other
games are driven by terminal input.

## Components

### [`multi_function_calculator/`](./multi_function_calculator/README.md) — algebra and number conversions

This script combines six operations in one menu:

1. Solve a proportion, `a / b = c / d`, for a value marked `x` or `?`.
2. Solve an equation for `x`, either as `left = right` or as an expression
   assumed equal to zero.
3. Simplify the square root of a non-negative integer by extracting square
   factors.
4. Convert a decimal to a fraction and percentage.
5. Convert a fraction (including a mixed number such as `1 1/2`) to a decimal
   and percentage.
6. Convert a percentage to a decimal and fraction.

The functions can also be imported and used individually. For equation inputs,
use conventional SymPy/Python notation such as `2*x + 5 = 15` or `x**2 - 4`.
The proportion and equation-solving features use SymPy; fraction conversions
use Python's `Fraction` type.

### [`graphing_calculator/`](./graphing_calculator/README.md) — graphs and equation solving

This tool focuses on visualizing functions and elementary algebra:

- Plot one or more expressions in `x` over a chosen interval.
- Print a table of `(x, y)` values for a function.
- Shade the region above or below a function.
- Solve two equations in `x` and `y`, print their solutions, and graph
  intersections where the equations can be expressed as functions of `x`.
- Zoom around a selected center point.
- Solve a quadratic and report its coefficients, discriminant, roots, and
  vertex.

Enter multiplication explicitly (for example, `2*x + 1`) and powers with
`**` (for example, `x**2`). The graphing helpers also accept `^` as a power
notation. Graph windows and output depend on the configured Matplotlib
backend.

### [`financial_calculator/`](./financial_calculator/README.md) — introductory financial calculations

This menu provides calculations involving:

- Future value of an annuity with monthly or continuous growth.
- Monthly payments for a fixed-rate mortgage.
- Estimated retirement balance from existing savings and recurring
  contributions.
- Time for an amount to double, including a Rule of 72 approximation.
- Solutions to logarithmic equations.
- Conversion between ordinary and scientific notation.

Annual rates can be entered as decimals (for example, `0.06`) or percentages
(for example, `6%`). The annuity and retirement functions offer monthly and
continuous growth modes; in continuous mode, the recurring monthly
contribution is treated as a contribution rate of twelve payments per year.
These are educational estimates, not financial advice: the calculations do
not model taxes, fees, inflation, or product-specific loan and investment
terms.

### [`math_games/`](./math_games/README.md) — practice games

The game hub contains three activities:

- **Scatter Plot Coordinate Game:** identify randomly plotted integer
  coordinates. Easy and hard modes use different graph sizes and point counts.
- **Algebra Practice Game:** solve randomly generated one-step and two-step
  equations, with a choice of difficulty and question count.
- **Projectile Wall Game:** adjust a quadratic trajectory to clear a
  randomly placed wall. Level 1 provides interactive sliders; Level 2 asks for
  the quadratic coefficients directly.

The coordinate and projectile activities use Matplotlib. The slider version of
the projectile game uses `ipywidgets`, so run it in a Jupyter-compatible
environment for the intended interactive controls.

### [`data_graph_explorer/`](./data_graph_explorer/README.md) — CSV data visualization

This script loads tabular data into a pandas DataFrame, lets you choose columns,
and creates a scatter or line plot. CSV data can be loaded in three ways:

1. Upload a local file in Google Colab (outside Colab, it asks for a local path).
2. Enter a CSV URL.
3. Use the default Iris dataset URL defined in the script.

After loading, the explorer prints the column names and first two rows. Choose
one column to plot it against row index, or two columns to plot one against the
other. Rows with missing values in the selected columns are omitted from the
plot. For numeric data, the tool reports descriptive statistics for a
single-column plot or Pearson correlation and ranges for a two-column plot.
The default dataset requires network access; the upload and local-path options
can be used with local data.

## Working with the code

- Each file is self-contained and exposes functions that can be reused as well
  as an interactive runner at the bottom.
- Keep mathematical calculations in the operation functions and user
  interaction in the runner functions when adding features.
- Preserve the existing menu-driven interaction unless a change intentionally
  introduces another interface.
- For graph-related changes, verify both the returned/calculated values and
  that the plot is configured with the intended axes, labels, and data.
- For new behavior, add focused tests and document any new dependencies or
  input conventions here.
- Treat user-supplied expressions and data as input: validate expected values
  and report understandable errors.

## Current project scope

This is an educational collection of scripts, not a packaged library or a
web application. There is no shared application launcher, persistent data
storage, or automated test/build workflow at present. Start the individual
runner that matches the activity you want to explore.
