# Financial Calculator

[Back to the project overview](../README.md)

This folder contains educational calculations for interest, loans, savings,
logarithms, and scientific notation. Run the menu from the repository root:

```bash
python financial_calculator/main.py
```

## Features

The menu can:

- Calculate the future value of an annuity using monthly or continuous growth.
- Estimate a fixed-rate mortgage's monthly payment.
- Estimate a retirement balance from current savings and monthly contributions.
- Calculate doubling time for monthly or continuous compounding and compare it
  with the Rule of 72.
- Solve logarithmic equations, optionally specifying a logarithm base.
- Convert between ordinary and scientific notation.

## Code organization

[`main.py`](./main.py) separates calculation logic from interactive prompts:

- `calculate_annuity()`, `calculate_monthly_mortgage()`, and
  `estimate_retirement_balance()` handle savings and loan calculations.
- `time_to_double()` calculates exact doubling time for supported compounding
  modes and returns a Rule of 72 estimate.
- `solve_log_equation()` handles logarithmic expressions with SymPy.
- `scientific_notation()` parses and formats ordinary and scientific notation.
- `run_financial_calculator()` provides the menu.

The menu starts only when the file is run directly. The mathematical
calculations use the Python standard library and SymPy.

## Inputs and assumptions

Annual rates may be entered as decimal values (for example, `0.06`) or
percentages (for example, `6%`). Enter time in years and monetary amounts as
numbers. The annuity function accepts monthly payments; in continuous mode it
models these as a contribution rate of twelve payments per year.

These are simplified educational estimates, not financial advice. They do not
account for taxes, fees, inflation, variable rates, or other lender- or
investment-specific terms. Install dependencies using the instructions in the
[project overview](../README.md).

