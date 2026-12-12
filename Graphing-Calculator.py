import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from sympy import Symbol, Eq, solve, sympify, lambdify

x = Symbol('x', real=True)
y = Symbol('y', real=True)


def parse_expr(expr_str):
    """Safely converts a math string (e.g. 'x**2 + 2*x - 3') into a SymPy expression."""
    cleaned = expr_str.strip().replace('^', '**')
    return sympify(cleaned)


# 1. Graph one or more functions (with optional zoom bounds)
def graph_functions(func_strings, x_min=-10, x_max=10, y_min=None, y_max=None, title="Function Graph"):
    x_vals = np.linspace(float(x_min), float(x_max), 800)
    plt.figure(figsize=(8, 5))

    for f_str in func_strings:
        expr = parse_expr(f_str)
        f_num = lambdify(x, expr, modules=["numpy"])
        y_vals = f_num(x_vals)
        # Handle scalar constants like '5' so they plot across all x_vals
        if np.ndim(y_vals) == 0:
            y_vals = np.full_like(x_vals, float(y_vals), dtype=float)
        plt.plot(x_vals, y_vals, label=f"y = {expr}", linewidth=2)

    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.xlim(float(x_min), float(x_max))
    if y_min is not None and y_max is not None:
        plt.ylim(float(y_min), float(y_max))
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title(title)
    plt.legend()
    plt.show()


# 2. Create a table of (x, y) values
def xy_table(func_str, x_start=-5, x_end=5, step=1):
    expr = parse_expr(func_str)
    f_num = lambdify(x, expr, modules=["numpy"])
    xs = np.arange(float(x_start), float(x_end) + float(step) * 0.5, float(step))
    ys = f_num(xs)
    if np.ndim(ys) == 0:
        ys = np.full_like(xs, float(ys), dtype=float)

    print(f"\nTable of (x, y) for y = {expr}:")
    print(f"{'x':>10} | {'y':>12}")
    print("-" * 25)
    for xv, yv in zip(xs, ys):
        print(f"{xv:10.4g} | {yv:12.4g}")
    return list(zip(xs, ys))


# 3. Shade above or below a line / curve
def shade_region(func_str, direction="above", x_min=-10, x_max=10, y_min=-10, y_max=10):
    expr = parse_expr(func_str)
    f_num = lambdify(x, expr, modules=["numpy"])
    x_vals = np.linspace(float(x_min), float(x_max), 600)
    y_vals = f_num(x_vals)
    if np.ndim(y_vals) == 0:
        y_vals = np.full_like(x_vals, float(y_vals), dtype=float)

    plt.figure(figsize=(8, 5))
    plt.plot(x_vals, y_vals, label=f"y = {expr}", linewidth=2)

    if direction.strip().lower() == "above":
        plt.fill_between(x_vals, y_vals, float(y_max), alpha=0.3, label=f"y > {expr}")
    elif direction.strip().lower() == "below":
        plt.fill_between(x_vals, float(y_min), y_vals, alpha=0.3, label=f"y < {expr}")
    else:
        raise ValueError("Direction must be 'above' or 'below'.")

    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.xlim(float(x_min), float(x_max))
    plt.ylim(float(y_min), float(y_max))
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title(f"Shaded {direction.capitalize()} y = {expr}")
    plt.legend()
    plt.show()


# 4. Solve and graph a system of equations (in x and y)
def solve_and_graph_system(eq1_str, eq2_str, x_min=-10, x_max=10):
    def to_eq(s):
        s = s.strip().replace('^', '**')
        if '=' in s:
            lhs, rhs = s.split('=', 1)
            return Eq(sympify(lhs), sympify(rhs))
        return Eq(sympify(s), 0)

    eq1 = to_eq(eq1_str)
    eq2 = to_eq(eq2_str)
    sols = solve([eq1, eq2], (x, y), dict=True)
    print("\nSystem Solutions:", sols)

    x_vals = np.linspace(float(x_min), float(x_max), 600)
    plt.figure(figsize=(8, 5))

    for idx, eq in enumerate([eq1, eq2], start=1):
        y_exprs = solve(eq, y)
        if y_exprs:
            for y_ex in y_exprs:
                y_fn = lambdify(x, y_ex, modules=["numpy"])
                y_vals = y_fn(x_vals)
                if np.ndim(y_vals) == 0:
                    y_vals = np.full_like(x_vals, float(y_vals), dtype=float)
                plt.plot(x_vals, y_vals, label=f"Eq {idx}: {eq.lhs} = {eq.rhs}", linewidth=2)

    # Plot intersection points if real
    for pt in sols:
        try:
            px = float(pt[x].evalf())
            py = float(pt[y].evalf())
            if np.isfinite(px) and np.isfinite(py):
                plt.scatter([px], [py], zorder=5, s=60, label=f"Intersection ({px:.3g}, {py:.3g})")
        except (TypeError, ValueError):
            pass

    plt.axhline(0, color="black", linewidth=0.8)
    plt.axvline(0, color="black", linewidth=0.8)
    plt.xlim(float(x_min), float(x_max))
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("System of Equations")
    plt.legend()
    plt.show()
    return sols


# 5. Zoom in or out on a graph by a zoom factor around a center point
def zoom_graph(func_strings, zoom_factor=0.5, center_x=0.0, center_y=0.0, base_half_span=10.0):
    """
    zoom_factor < 1 zooms IN (smaller axis span).
    zoom_factor > 1 zooms OUT (larger axis span).
    """
    half_span = float(base_half_span) * float(zoom_factor)
    x_min, x_max = float(center_x) - half_span, float(center_x) + half_span
    y_min, y_max = float(center_y) - half_span, float(center_y) + half_span
    graph_functions(
        func_strings,
        x_min=x_min,
        x_max=x_max,
        y_min=y_min,
        y_max=y_max,
        title=f"Zoomed Graph (factor={zoom_factor}) around ({center_x}, {center_y})",
    )


# 6. Solve quadratic equations (a*x**2 + b*x + c = 0 or full equation with '=')
def solve_quadratic(eq_str):
    text = eq_str.strip().replace('^', '**')
    if '=' in text:
        lhs, rhs = text.split('=', 1)
        expr = sp.simplify(sympify(lhs) - sympify(rhs))
    else:
        expr = sp.simplify(sympify(text))

    poly = sp.Poly(expr, x)
    if poly.degree() != 2:
        raise ValueError(f"Expected a quadratic equation (degree 2), got degree {poly.degree()}.")

    a_coef, b_coef, c_coef = poly.all_coeffs()
    roots = solve(Eq(expr, 0), x)
    discriminant = b_coef**2 - 4 * a_coef * c_coef
    vertex_x = -b_coef / (2 * a_coef)
    vertex_y = expr.subs(x, vertex_x)

    print(f"\nQuadratic: {expr} = 0")
    print(f"Coefficients: a = {a_coef}, b = {b_coef}, c = {c_coef}")
    print(f"Discriminant (b^2 - 4ac): {discriminant}")
    print(f"Roots for x: {roots}")
    print(f"Vertex: ({vertex_x}, {vertex_y})")
    return roots


# Interactive CLI / Colab Runner
def run_graphing_calculator():
    menu = """
=== Python Graphing Calculator ===
1. Graph one or more functions
2. Create a table of (x, y) values
3. Shade above or below a line/curve
4. Solve and graph a system of equations
5. Zoom in or out on a graph
6. Solve a quadratic equation
q. Quit
"""
    while True:
        print(menu)
        choice = input("Select an option (1-6 or q): ").strip().lower()
        if choice == 'q':
            print("Done!")
            break

        try:
            if choice == '1':
                raw = input("Enter function(s) of x separated by commas (e.g. x**2, 2*x + 1): ")
                funcs = [f.strip() for f in raw.split(',') if f.strip()]
                xmin = float(input("x_min (default -10): ") or -10)
                xmax = float(input("x_max (default 10): ") or 10)
                graph_functions(funcs, xmin, xmax)

            elif choice == '2':
                f_in = input("Enter function of x (e.g. 2*x + 3): ")
                x0 = float(input("Start x (default -5): ") or -5)
                x1 = float(input("End x (default 5): ") or 5)
                step = float(input("Step size (default 1): ") or 1)
                xy_table(f_in, x0, x1, step)

            elif choice == '3':
                f_in = input("Enter boundary function y = f(x) (e.g. x + 1): ")
                dir_in = input("Shade 'above' or 'below': ").strip().lower()
                shade_region(f_in, dir_in)

            elif choice == '4':
                e1 = input("Enter equation 1 (e.g. x + y = 5): ")
                e2 = input("Enter equation 2 (e.g. 2*x - y = 1): ")
                solve_and_graph_system(e1, e2)

            elif choice == '5':
                raw = input("Enter function(s) separated by commas (e.g. x**2 - 4): ")
                funcs = [f.strip() for f in raw.split(',') if f.strip()]
                zf = float(input("Zoom factor (<1 zooms in, >1 zooms out, e.g. 0.5 or 2): ") or 1)
                cx = float(input("Center x (default 0): ") or 0)
                cy = float(input("Center y (default 0): ") or 0)
                zoom_graph(funcs, zf, cx, cy)

            elif choice == '6':
                q_in = input("Enter quadratic equation (e.g. x**2 - 5*x + 6 = 0 or 2*x**2 + 3*x - 2): ")
                solve_quadratic(q_in)

            else:
                print("Invalid choice. Enter 1-6 or q.")

        except Exception as err:
            print(f"Error: {err}")


# Uncomment below to run the interactive menu in Colab:
# run_graphing_calculator()