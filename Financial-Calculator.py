import math
import sympy as sp
from sympy import Symbol, Eq, solve, sympify, log


# 1. Calculate annuity (future value) with monthly or continuous growth
def calculate_annuity(pmt, rate, years, compounding="monthly", timing="end"):
    """
    Calculates future value of an annuity:
      - monthly: standard periodic compounding (n = 12) with PMT per month
      - continuous: continuous compounding with PMT deposited continuously over t years
        FV_cont = PMT * (exp(r * t) - 1) / r  (for r != 0; PMT * t for r == 0)
    rate: annual interest rate as a decimal (e.g. 0.06 for 6%) or percentage string like '6%'
    """
    pmt = float(pmt)
    r = float(str(rate).replace("%", "").strip()) / 100.0 if "%" in str(rate) else float(rate)
    t = float(years)
    mode = compounding.strip().lower()

    if mode == "monthly":
        n = 12
        period_rate = r / n
        total_periods = n * t
        if abs(period_rate) < 1e-12:
            fv = pmt * total_periods
        else:
            fv = pmt * (((1.0 + period_rate) ** total_periods - 1.0) / period_rate)
            if timing.strip().lower() in ("begin", "beginning", "due"):
                fv *= (1.0 + period_rate)
        return round(fv, 2)

    elif mode in ("continuous", "continuously"):
        # Annualized contribution rate = pmt * 12 over t years
        annual_pmt = pmt * 12.0
        if abs(r) < 1e-12:
            fv = annual_pmt * t
        else:
            fv = annual_pmt * (math.exp(r * t) - 1.0) / r
        return round(fv, 2)

    else:
        raise ValueError("Compounding mode must be 'monthly' or 'continuous'.")


# 2. Calculate monthly mortgage payment
def calculate_monthly_mortgage(principal, annual_rate, years):
    """
    Standard fixed-rate monthly mortgage payment:
      M = P * [r(1 + r)^n] / [(1 + r)^n - 1]
    annual_rate: decimal (e.g. 0.065) or percentage string (e.g. '6.5%')
    """
    p = float(principal)
    r_annual = float(str(annual_rate).replace("%", "").strip()) / 100.0 if "%" in str(annual_rate) else float(annual_rate)
    n = int(round(float(years) * 12))
    r_monthly = r_annual / 12.0

    if n <= 0:
        raise ValueError("Loan term in years must be greater than 0.")
    if abs(r_monthly) < 1e-12:
        payment = p / n
    else:
        factor = (1.0 + r_monthly) ** n
        payment = p * (r_monthly * factor) / (factor - 1.0)

    return round(payment, 2)


# 3. Estimate retirement investment balance
def estimate_retirement_balance(current_savings, monthly_contribution, annual_rate, years_to_grow, compounding="monthly"):
    """
    Estimates total retirement balance combining existing principal growth
    plus recurring monthly contributions.
    """
    p0 = float(current_savings)
    pmt = float(monthly_contribution)
    r = float(str(annual_rate).replace("%", "").strip()) / 100.0 if "%" in str(annual_rate) else float(annual_rate)
    t = float(years_to_grow)
    mode = compounding.strip().lower()

    if mode == "monthly":
        n = 12
        r_m = r / n
        periods = n * t
        principal_fv = p0 * ((1.0 + r_m) ** periods)
        contrib_fv = calculate_annuity(pmt, r, t, compounding="monthly", timing="end")
        total = principal_fv + contrib_fv
    elif mode in ("continuous", "continuously"):
        principal_fv = p0 * math.exp(r * t)
        contrib_fv = calculate_annuity(pmt, r, t, compounding="continuous")
        total = principal_fv + contrib_fv
    else:
        raise ValueError("Compounding mode must be 'monthly' or 'continuous'.")

    return {
        "principal_future_value": round(principal_fv, 2),
        "contributions_future_value": round(contrib_fv, 2),
        "estimated_balance": round(total, 2),
    }


# 4. Determine how long until an amount doubles, given the rate
def time_to_double(annual_rate, compounding="continuous"):
    """
    Calculates years required for an investment to double at annual_rate:
      - continuous: t = ln(2) / r
      - monthly: (1 + r/12)^(12*t) = 2  =>  t = ln(2) / (12 * ln(1 + r/12))
    Also returns the Rule of 72 approximation for reference.
    """
    r = float(str(annual_rate).replace("%", "").strip()) / 100.0 if "%" in str(annual_rate) else float(annual_rate)
    if r <= 0:
        raise ValueError("Interest/growth rate must be positive for an amount to double.")

    mode = compounding.strip().lower()
    if mode in ("continuous", "continuously"):
        years = math.log(2.0) / r
    elif mode == "monthly":
        r_m = r / 12.0
        years = math.log(2.0) / (12.0 * math.log(1.0 + r_m))
    else:
        raise ValueError("Compounding mode must be 'continuous' or 'monthly'.")

    rule_of_72 = 72.0 / (r * 100.0)
    return {
        "years_exact": round(years, 4),
        "months_exact": round(years * 12.0, 2),
        "rule_of_72_approx_years": round(rule_of_72, 4),
    }


# 5. Solve logarithmic equations
def solve_log_equation(equation_str, base=None):
    """
    Solves an equation involving logarithms for x.
    Supports:
      - 'log(x) = 3' (natural log by default, or custom base if passed)
      - 'log(2*x + 1, 10) = 2' or 'log10(x) + log10(x - 3) = 1'
      - expressions without '=' are set equal to 0
    """
    x = Symbol("x", positive=True)
    text = equation_str.strip().replace("^", "**")

    local_dict = {"x": x, "e": sp.E}
    if base is not None:
        b_val = sympify(base)
        # Override log(u) to use specified base
        local_dict["log"] = lambda u, b=b_val: log(u, b)

    if "=" in text and "==" not in text:
        lhs_str, rhs_str = text.split("=", 1)
        eq = Eq(sympify(lhs_str, locals=local_dict), sympify(rhs_str, locals=local_dict))
    else:
        eq = Eq(sympify(text, locals=local_dict), 0)

    sols = solve(eq, x)
    # Filter to real solutions when solving standard log equations
    real_sols = [sp.simplify(s) for s in sols if s.is_real or not s.is_imaginary]
    numeric_sols = [float(s.evalf()) for s in real_sols]
    return {
        "symbolic": real_sols,
        "numeric": numeric_sols,
    }


# 6. Convert to (and from) scientific notation
def scientific_notation(value):
    """
    Converts:
      - A standard number or decimal string (e.g. 4500000 or 0.00042) -> scientific notation string & mantissa/exponent
      - A scientific notation string (e.g. '3.5e6', '3.5 x 10^6', '3.5*10**-4') -> standard decimal/float
    """
    raw = str(value).strip()
    normalized = (
        raw.replace("×", "e")
        .replace("x", "e")
        .replace("*", "")
        .replace("10^", "")
        .replace("10**", "")
        .replace(" ", "")
    )

    # Handle patterns like "3.5e6" directly via float
    try:
        num = float(normalized)
    except ValueError:
        raise ValueError(f"Could not parse '{value}' as a number or scientific notation.")

    sci_str = f"{num:.6e}"
    mantissa_str, exp_str = sci_str.split("e")
    mantissa = float(mantissa_str)
    exponent = int(exp_str)

    # Format standard form cleanly without unnecessary trailing zeros
    if abs(num) < 1e-4 or abs(num) >= 1e7:
        standard_str = f"{num:f}".rstrip("0").rstrip(".") if "." in f"{num:f}" else f"{num:f}"
    else:
        standard_str = f"{num:g}"

    return {
        "standard_form": standard_str,
        "scientific_notation": f"{mantissa:g} x 10^{exponent}",
        "e_notation": f"{mantissa:g}e{exponent}",
        "mantissa": mantissa,
        "exponent": exponent,
    }


# Interactive CLI / Colab Runner
def run_financial_calculator():
    menu = """
=== Python Financial Calculator ===
1. Calculate annuity (monthly or continuous growth)
2. Calculate monthly mortgage payment
3. Estimate retirement investment balance
4. Time until amount doubles (given rate)
5. Solve logarithmic equation
6. Convert to / from scientific notation
q. Quit
"""
    while True:
        print(menu)
        choice = input("Select an option (1-6 or q): ").strip().lower()

        if choice == "q":
            print("Goodbye!")
            break

        try:
            if choice == "1":
                pmt = float(input("Monthly payment ($): "))
                rate = input("Annual interest rate (e.g. 0.06 or 6%): ").strip()
                years = float(input("Number of years: "))
                comp = input("Growth type ('monthly' or 'continuous'): ").strip().lower()
                fv = calculate_annuity(pmt, rate, years, compounding=comp)
                print(f"Future Value of Annuity ({comp}): ${fv:,.2f}")

            elif choice == "2":
                principal = float(input("Loan principal ($): "))
                rate = input("Annual interest rate (e.g. 0.065 or 6.5%): ").strip()
                years = float(input("Loan term (years): "))
                pmt = calculate_monthly_mortgage(principal, rate, years)
                print(f"Monthly Mortgage Payment: ${pmt:,.2f}")

            elif choice == "3":
                savings = float(input("Current retirement savings ($): "))
                monthly_add = float(input("Monthly contribution ($): "))
                rate = input("Expected annual return (e.g. 0.07 or 7%): ").strip()
                years = float(input("Years until retirement: "))
                comp = input("Compounding ('monthly' or 'continuous'): ").strip().lower()
                res = estimate_retirement_balance(savings, monthly_add, rate, years, compounding=comp)
                print(
                    f"Estimated Balance: ${res['estimated_balance']:,.2f} "
                    f"(Principal growth: ${res['principal_future_value']:,.2f} + "
                    f"Contributions: ${res['contributions_future_value']:,.2f})"
                )

            elif choice == "4":
                rate = input("Annual rate (e.g. 0.08 or 8%): ").strip()
                comp = input("Compounding ('continuous' or 'monthly'): ").strip().lower()
                res = time_to_double(rate, compounding=comp)
                print(
                    f"Time to double ({comp}): {res['years_exact']} years "
                    f"({res['months_exact']} months) | Rule of 72 approx: {res['rule_of_72_approx_years']} yrs"
                )

            elif choice == "5":
                eq_in = input("Enter log equation (e.g. log(x) = 3 or log(2*x, 10) = 2): ")
                base_in = input("Optional base for log(x) (press Enter for natural log e): ").strip()
                base_val = base_in if base_in else None
                res = solve_log_equation(eq_in, base=base_val)
                print(f"Solutions: symbolic={res['symbolic']} | numeric={res['numeric']}")

            elif choice == "6":
                val_in = input("Enter a number or scientific notation (e.g. 125000 or 4.2e-5): ").strip()
                res = scientific_notation(val_in)
                print(
                    f"Standard: {res['standard_form']} | "
                    f"Scientific: {res['scientific_notation']} | "
                    f"E-notation: {res['e_notation']}"
                )

            else:
                print("Invalid choice. Enter 1-6 or q.")

        except Exception as err:
            print(f"Error: {err}")


# Uncomment below to launch the interactive menu in Colab:
# run_financial_calculator()