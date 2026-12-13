# Data Graph Explorer

[Back to the project overview](../README.md)

This folder contains an interactive CSV explorer. It loads a dataset into a
pandas DataFrame, lets you select columns, and plots and summarizes the
selected data. Run it from the repository root:

```bash
python data_graph_explorer/main.py
```

## Typical workflow

1. Choose how to load a CSV file.
2. Review the column names and first two rows printed by the tool.
3. Enter an x-column name and, optionally, a y-column name.
4. Choose a scatter or line chart.
5. Review the plot and any printed numeric summaries, then select another
   column combination or exit.

The input options are a Google Colab file upload, a CSV URL, or the default
Iris dataset URL configured in the script. Outside Colab, choosing upload asks
for a local CSV path instead. The default URL requires an internet connection.

## Code organization

[`main.py`](./main.py) divides the workflow into reusable functions:

- `load_csv_dataframe()` loads CSV data from an upload, URL, or configured
  default.
- `inspect_dataframe()` prints column names and a two-row preview.
- `columns_to_numpy()` validates selected columns, removes rows with missing
  selected values, and converts values to NumPy arrays.
- `plot_and_interpret()` draws a scatter or line plot and reports basic
  statistics or correlation when values are numeric.
- `run_data_graph_explorer()` handles the interactive prompts.

The file's menu runs when `main.py` is executed directly. It uses pandas for
CSV/data handling, NumPy for arrays and statistics, and Matplotlib for plots.
Google Colab upload support is imported only when that option is selected.

## Data notes

When plotting one column, its values are shown against row index. When plotting
two columns, rows missing either selected value are dropped so the x/y arrays
remain aligned. Correlation is only reported for numeric data with enough
observations; it describes a linear relationship and does not establish
causation.

Install dependencies using the instructions in the
[project overview](../README.md).

