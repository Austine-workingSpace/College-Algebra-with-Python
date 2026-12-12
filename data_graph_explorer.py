import io
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Default CSV URL placed directly in the code (option 3: URL in code)
DEFAULT_CSV_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"


# ==========================================
# 1. LOAD CSV IN THREE WAYS -> PANDAS DATAFRAME
# ==========================================
def load_csv_dataframe(source_mode="url_in_code", custom_url=None):
    """
    Loads a CSV into a pandas DataFrame using one of three methods:
      - 'upload': upload a .csv file from local computer (Colab files.upload)
      - 'url_input': read from a URL provided by the user
      - 'url_in_code': read from DEFAULT_CSV_URL defined in code
    """
    mode = source_mode.strip().lower()

    if mode == "upload":
        try:
            from google.colab import files
            print("Please select a .csv file from your computer...")
            uploaded = files.upload()
            if not uploaded:
                raise ValueError("No file was uploaded.")
            filename = next(iter(uploaded.keys()))
            df = pd.read_csv(io.BytesIO(uploaded[filename]))
            print(f"Loaded uploaded file: {filename}")
        except ImportError:
            local_path = input("Not in Colab environment. Enter local .csv path: ").strip()
            df = pd.read_csv(local_path)
            print(f"Loaded local file: {local_path}")

    elif mode == "url_input":
        url = (custom_url or "").strip()
        if not url:
            url = input("Enter the full .csv URL: ").strip()
        if not url:
            raise ValueError("URL cannot be empty.")
        df = pd.read_csv(url)
        print(f"Loaded CSV from user URL: {url}")

    elif mode in ("url_in_code", "default", "code_url"):
        url = (custom_url or DEFAULT_CSV_URL).strip()
        df = pd.read_csv(url)
        print(f"Loaded CSV from URL in code: {url}")

    else:
        raise ValueError("Invalid mode. Choose 'upload', 'url_input', or 'url_in_code'.")

    return df


# ==========================================
# 2. INSPECT HEADINGS, FIRST TWO ROWS & COLUMN LIST
# ==========================================
def inspect_dataframe(df):
    """
    Prints column headings and the first two rows, and returns column names as a Python list.
    """
    column_names = list(df.columns)
    print("\n--- Column Headings ---")
    print(column_names)

    print("\n--- First Two Rows ---")
    print(df.head(2))

    return column_names


# ==========================================
# 3. CONVERT ONE OR TWO COLUMNS TO NUMPY ARRAYS
# ==========================================
def columns_to_numpy(df, col_x, col_y=None):
    """
    Converts one column (if col_y is None) or two columns (col_x and col_y) into NumPy arrays.
    Drops rows where selected columns are missing (NaN) so plotting/math stays clean.
    """
    if col_x not in df.columns:
        raise KeyError(f"Column '{col_x}' not found. Available columns: {list(df.columns)}")

    if col_y is not None and col_y not in df.columns:
        raise KeyError(f"Column '{col_y}' not found. Available columns: {list(df.columns)}")

    if col_y is None:
        clean_series = df[col_x].dropna()
        arr_x = np.asarray(clean_series, dtype=float) if pd.api.types.is_numeric_dtype(clean_series) else np.asarray(clean_series)
        return arr_x, None

    pair_df = df[[col_x, col_y]].dropna()
    arr_x = np.asarray(pair_df[col_x], dtype=float) if pd.api.types.is_numeric_dtype(pair_df[col_x]) else np.asarray(pair_df[col_x])
    arr_y = np.asarray(pair_df[col_y], dtype=float) if pd.api.types.is_numeric_dtype(pair_df[col_y]) else np.asarray(pair_df[col_y])
    return arr_x, arr_y


# ==========================================
# 4. PLOT SCATTER OR LINE GRAPH + INTERPRETATION SUMMARY
# ==========================================
def plot_and_interpret(arr_x, arr_y, col_x, col_y=None, chart_type="scatter"):
    """
    Displays a scatter plot or line graph for one column (vs index) or two columns,
    and prints numerical statistics to aid graph interpretation.
    """
    ctype = chart_type.strip().lower()
    plt.figure(figsize=(8, 5))

    if col_y is None or arr_y is None:
        x_axis = np.arange(len(arr_x))
        if ctype == "line":
            plt.plot(x_axis, arr_x, marker="o", linewidth=1.8, markersize=4)
            plt.title(f"Line Graph of {col_x} (by Row Index)")
        elif ctype == "scatter":
            plt.scatter(x_axis, arr_x, alpha=0.75)
            plt.title(f"Scatter Plot of {col_x} (by Row Index)")
        else:
            raise ValueError("chart_type must be 'scatter' or 'line'.")

        plt.xlabel("Row Index")
        plt.ylabel(col_x)
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.show()

        if np.issubdtype(arr_x.dtype, np.number) and len(arr_x) > 0:
            print(f"\n--- Interpretation Notes for '{col_x}' ---")
            print(f"Count: {len(arr_x)} | Min: {np.min(arr_x):.4g} | Max: {np.max(arr_x):.4g}")
            print(f"Mean: {np.mean(arr_x):.4g} | Median: {np.median(arr_x):.4g} | Std Dev: {np.std(arr_x):.4g}")
            if len(arr_x) > 1:
                change = arr_x[-1] - arr_x[0]
                direction = "higher" if change > 0 else ("lower" if change < 0 else "unchanged")
                print(f"End-to-start shift: {change:+.4g} (last value is {direction} than first value).")
    else:
        if ctype == "line":
            plt.plot(arr_x, arr_y, marker="o", linewidth=1.8, markersize=4)
            plt.title(f"Line Graph: {col_y} vs. {col_x}")
        elif ctype == "scatter":
            plt.scatter(arr_x, arr_y, alpha=0.75)
            plt.title(f"Scatter Plot: {col_y} vs. {col_x}")
        else:
            raise ValueError("chart_type must be 'scatter' or 'line'.")

        plt.xlabel(col_x)
        plt.ylabel(col_y)
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.show()

        print(f"\n--- Interpretation Notes for '{col_x}' vs. '{col_y}' ---")
        print(f"Plotted data points: {len(arr_x)}")
        if np.issubdtype(arr_x.dtype, np.number) and np.issubdtype(arr_y.dtype, np.number) and len(arr_x) > 1:
            corr = np.corrcoef(arr_x, arr_y)[0, 1]
            if np.isnan(corr):
                rel = "undefined (constant values in one or both columns)"
            elif corr >= 0.7:
                rel = "strong positive linear trend (as x increases, y tends to rise)"
            elif corr >= 0.3:
                rel = "moderate positive trend"
            elif corr <= -0.7:
                rel = "strong negative linear trend (as x increases, y tends to fall)"
            elif corr <= -0.3:
                rel = "moderate negative trend"
            else:
                rel = "weak or no strong linear correlation (check for curves, clusters, or spread)"
            print(f"Pearson correlation (r): {corr:.4f} -> {rel}")
            print(f"{col_x} range: [{np.min(arr_x):.4g}, {np.max(arr_x):.4g}] | {col_y} range: [{np.min(arr_y):.4g}, {np.max(arr_y):.4g}]")
        else:
            print("One or both columns are non-numeric; inspect clusters, categories, or ordering visually.")


# ==========================================
# 5. INTERACTIVE DATA GRAPH EXPLORER LOOP
# ==========================================
def run_data_graph_explorer():
    print("=== Python Data Graph Explorer ===")
    print("How do you want to load the .csv file?")
    print("  1. Upload a .csv file from your computer")
    print("  2. Enter a .csv URL")
    print("  3. Use the URL already set in the code")

    choice = input("Choose 1, 2, or 3 (default 3): ").strip() or "3"
    mode_map = {"1": "upload", "2": "url_input", "3": "url_in_code"}
    mode = mode_map.get(choice, "url_in_code")

    df = load_csv_dataframe(source_mode=mode)
    columns_list = inspect_dataframe(df)

    while True:
        print("\nAvailable columns:", columns_list)
        col_x = input("Enter X column name (or 'q' to quit): ").strip()
        if col_x.lower() == "q":
            print("Exiting explorer.")
            break

        col_y_raw = input("Enter Y column name (or press Enter for single-column plot): ").strip()
        col_y = col_y_raw if col_y_raw else None

        chart_type = input("Chart type ('scatter' or 'line', default 'scatter'): ").strip().lower() or "scatter"

        try:
            arr_x, arr_y = columns_to_numpy(df, col_x, col_y)
            plot_and_interpret(arr_x, arr_y, col_x, col_y, chart_type=chart_type)
        except Exception as err:
            print(f"Error: {err}")

        again = input("\nExplore another column combination? (y/n, default y): ").strip().lower() or "y"
        if again != "y":
            print("Done exploring!")
            break


# Uncomment below to run interactively in Google Colab:
# run_data_graph_explorer()