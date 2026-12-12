import math
from fractions import Fraction
import sympy as sp
from sympy import Symbol, Eq, solve, simplify, sqrt, factorint, sympify


# 1. Solve proportions: a / b = c / d (where one value is 'x' or '?')
def solve_proportion(a, b, c, d):
    """
    Solves a proportion of the form a / b = c / d.
    Pass 'x' or '?' (as a string) for the unknown value, and numbers/expressions for the rest.
    """
    x = Symbol('x', real=True)

    def parse_val(val):
        if isinstance(val, str) and val.strip().lower() in ('x', '?'):
            return x
        return sympify(val)

    pa, pb, pc, pd = map(parse_val, (a, b, c, d))

    if pb == 0 or pd == 0:
        raise ValueError("Denominators cannot be zero.")

    eq = Eq(pa / pb, pc / pd)
    solutions = solve(eq, x)
    return solutions


# 2. Solve for x in equations
def solve_for_x(equation_str):
    """
    Solves an equation for x.
    Accepts either 'lhs = rhs' (e.g. '2*x + 5 = 15') or an expression assumed equal to 0 (e.g. 'x**2 - 4').
    """
    x = Symbol('x')
    text = equation_str.strip()

    # Support single '=' while avoiding '==', '<=', '>='
    if '=' in text and '==' not in text and '<=' not in text and '>=' not in text:
        parts = text.split('=')
        if len(parts) != 2:
            raise ValueError("Please provide a single '=' sign in the equation.")
        lhs = sympify(parts[0])
        rhs = sympify(parts[1])
        eq = Eq(lhs, rhs)
    else:
        eq = Eq(sympify(text), 0)

    return solve(eq, x)


# 3. Factor square roots (simplifies sqrt(n) into outside * sqrt(inside))
def factor_square_root(n):
    """
    Simplifies sqrt(n) for a positive integer n into (outside_coeff, inside_radicand)
    and returns a formatted string plus SymPy expression.
    """
    num = int(sympify(n))
    if num < 0:
        raise ValueError("Enter a non-negative integer for real square root simplification.")
    if num == 0:
        return {"outside": 0, "inside": 0, "expr": sp.Integer(0), "text": "0"}

    # Extract largest square factor using prime factorization
    factors = factorint(num)
    outside = 1
    inside = 1
    for prime, exp in factors.items():
        outside *= prime ** (exp // 2)
        if exp % 2 == 1:
            inside *= prime

    expr = outside * sqrt(inside) if inside > 1 else sp.Integer(outside)
    if inside == 1:
        text = f"{outside}"
    elif outside == 1:
        text = f"sqrt({inside})"
    else:
        text = f"{outside}*sqrt({inside})"

    return {
        "outside": outside,
        "inside": inside,
        "expr": expr,
        "text": text,
    }


# 4. Decimal -> Fraction and Percent
def from_decimal(dec_str):
    """Converts a decimal string or number to simplified Fraction and Percent."""
    frac = Fraction(str(dec_str).strip()).limit_denominator(10**9)
    percent_val = float(frac) * 100
    return {
        "fraction": f"{frac.numerator}/{frac.denominator}" if frac.denominator != 1 else f"{frac.numerator}",
        "percent": f"{percent_val:g}%",
    }


# 5. Fraction -> Decimal and Percent
def from_fraction(frac_str):
    """Converts a fraction string (e.g. '3/4' or '1 1/2') to Decimal and Percent."""
    text = str(frac_str).strip()
    if ' ' in text:
        whole_str, rem_str = text.split(None, 1)
        frac = Fraction(whole_str) + Fraction(rem_str)
    else:
        frac = Fraction(text)

    dec_val = float(frac)
    pct_val = dec_val * 100
    return {
        "decimal": f"{dec_val:g}",
        "percent": f"{pct_val:g}%",
    }


# 6. Percent -> Decimal and Fraction
def from_percent(pct_str):
    """Converts a percent string (e.g. '25%' or '12.5') to Decimal and Fraction."""
    cleaned = str(pct_str).strip().rstrip('%').strip()
    frac = Fraction(cleaned) / Fraction(100)
    dec_val = float(frac)
    return {
        "decimal": f"{dec_val:g}",
        "fraction": f"{frac.numerator}/{frac.denominator}" if frac.denominator != 1 else f"{frac.numerator}",
    }


# Interactive CLI / Colab Runner
def run_calculator():
    menu = """
=== Python Multi-Function Calculator ===
1. Solve a proportion (a/b = c/d)
2. Solve for x in an equation
3. Factor / simplify a square root
4. Convert decimal -> fraction & percent
5. Convert fraction -> decimal & percent
6. Convert percent -> decimal & fraction
q. Quit
"""
    while True:
        print(menu)
        choice = input("Select an option (1-6 or q): ").strip().lower()

        if choice == 'q':
            print("Goodbye!")
            break

        try:
            if choice == '1':
                print("Enter the 4 parts of a/b = c/d. Use 'x' for the unknown value:")
                a = input("a = ")
                b = input("b = ")
                c = input("c = ")
                d = input("d = ")
                sols = solve_proportion(a, b, c, d)
                print("Solution for x:", sols)

            elif choice == '2':
                eq_in = input("Enter equation (e.g., 3*x + 2 = 11 or x**2 - 5*x + 6 = 0): ")
                sols = solve_for_x(eq_in)
                print("x =", sols)

            elif choice == '3':
                n_in = input("Enter integer under radical sqrt(n): ")
                res = factor_square_root(n_in)
                print(f"Simplified: {res['text']} (approx: {float(res['expr']):.6g})")

            elif choice == '4':
                d_in = input("Enter decimal (e.g., 0.75): ")
                res = from_decimal(d_in)
                print(f"Fraction: {res['fraction']} | Percent: {res['percent']}")

            elif choice == '5':
                f_in = input("Enter fraction (e.g., 3/8 or 1 1/4): ")
                res = from_fraction(f_in)
                print(f"Decimal: {res['decimal']} | Percent: {res['percent']}")

            elif choice == '6':
                p_in = input("Enter percent (e.g., 45% or 12.5): ")
                res = from_percent(p_in)
                print(f"Decimal: {res['decimal']} | Fraction: {res['fraction']}")

            else:
                print("Invalid choice. Please enter 1-6 or q.")

        except Exception as err:
            print(f"Error: {err}")


# Uncomment below to launch the interactive menu in Colab:
# run_calculator()