import random
import numpy as np
import matplotlib.pyplot as plt
import ipywidgets as widgets
from IPython.display import display, clear_output


# ==========================================
# 1. SCATTER PLOT GAME
# ==========================================
def scatter_plot_game():
    print("=== Scatter Plot Coordinate Game ===")
    diff = input("Choose difficulty ('easy' or 'hard' for larger graph): ").strip().lower()
    if diff == "hard":
        bound = 20
        num_points = 4
        tol = 0.5
    else:
        bound = 10
        num_points = 3
        tol = 0.25

    # Generate distinct integer grid points inside [-bound, bound]
    candidates = [(x, y) for x in range(-bound, bound + 1) for y in range(-bound, bound + 1) if (x, y) != (0, 0)]
    target_points = random.sample(candidates, num_points)

    xs = [p[0] for p in target_points]
    ys = [p[1] for p in target_points]
    labels = [f"P{i+1}" for i in range(num_points)]

    plt.figure(figsize=(7, 7))
    plt.scatter(xs, ys, s=90, zorder=5)
    for lbl, px, py in zip(labels, xs, ys):
        plt.annotate(lbl, (px, py), textcoords="offset points", xytext=(6, 6), fontsize=11, fontweight="bold")

    step = 1 if bound <= 10 else 2
    plt.xticks(range(-bound, bound + 1, step))
    plt.yticks(range(-bound, bound + 1, step))
    plt.xlim(-bound - 1, bound + 1)
    plt.ylim(-bound - 1, bound + 1)
    plt.axhline(0, color="black", linewidth=1)
    plt.axvline(0, color="black", linewidth=1)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title(f"Find the (x, y) Coordinates ({diff.capitalize()} Mode)")
    plt.show()

    score = 0
    for lbl, (tx, ty) in zip(labels, target_points):
        raw = input(f"Enter coordinates for {lbl} as x,y (e.g. 3,-2): ").strip()
        try:
            parts = [float(v.strip()) for v in raw.replace("(", "").replace(")", "").split(",")]
            if len(parts) != 2:
                print(f"Invalid format. {lbl} was ({tx}, {ty}).")
                continue
            gx, gy = parts
            if abs(gx - tx) <= tol and abs(gy - ty) <= tol:
                print(f"Correct! {lbl} is ({tx}, {ty}).")
                score += 1
            else:
                print(f"Not quite. {lbl} is ({tx}, {ty}).")
        except ValueError:
            print(f"Could not read numbers. {lbl} was ({tx}, {ty}).")

    print(f"\nFinal Score: {score}/{num_points}")


# ==========================================
# 2. ALGEBRA PRACTICE GAME
# ==========================================
def algebra_practice_game():
    print("=== Algebra Practice Game (Solve for x) ===")
    diff = input("Choose difficulty ('easy' or 'hard' for larger numbers): ").strip().lower()
    if diff == "hard":
        val_min, val_max = -25, 25
        coef_choices = [c for c in range(-8, 9) if c not in (-1, 0, 1)]
    else:
        val_min, val_max = -10, 10
        coef_choices = [c for c in range(-5, 6) if c not in (-1, 0, 1)]

    try:
        num_questions = int(input("How many problems would you like to solve? (default 5): ").strip() or 5)
    except ValueError:
        num_questions = 5

    score = 0
    for q_num in range(1, num_questions + 1):
        x_ans = random.choice([n for n in range(val_min, val_max + 1) if n != 0])
        step_type = random.choice(["one", "two"])

        if step_type == "one":
            # Either x + b = c or a*x = c
            if random.choice([True, False]):
                b = random.choice([n for n in range(val_min, val_max + 1) if n != 0])
                c = x_ans + b
                sign_b = f"+ {b}" if b > 0 else f"- {abs(b)}"
                prompt = f"x {sign_b} = {c}"
            else:
                a = random.choice(coef_choices)
                c = a * x_ans
                prompt = f"{a}x = {c}"
        else:
            # Two-step: a*x + b = c
            a = random.choice(coef_choices)
            b = random.choice([n for n in range(val_min, val_max + 1) if n != 0])
            c = a * x_ans + b
            sign_b = f"+ {b}" if b > 0 else f"- {abs(b)}"
            prompt = f"{a}x {sign_b} = {c}"

        user_raw = input(f"\nProblem {q_num}/{num_questions} ({step_type}-step): Solve for x -> {prompt} : x = ").strip()
        try:
            guess = int(user_raw)
            if guess == x_ans:
                print("Correct!")
                score += 1
            else:
                print(f"Incorrect. x = {x_ans}")
        except ValueError:
            print(f"Please enter an integer. x = {x_ans}")

    print(f"\nAlgebra Score: {score}/{num_questions}")


# ==========================================
# 3. PROJECTILE GAME (LEVEL 1 SLIDERS + LEVEL 2 a, b, c INPUT)
# ==========================================
def projectile_game():
    print("=== Projectile Wall Game ===")
    level = input("Choose level ('1' for sliders, '2' for manual a, b, c without sliders): ").strip()

    # Random wall position and height (ensure clearable within reasonable parabola range)
    wall_x = round(random.uniform(3.0, 8.0), 1)
    wall_height = round(random.uniform(2.0, 7.0), 1)
    wall_width = 0.35

    def plot_projectile_scene(a_val, b_val, c_val, title_extra=""):
        x_vals = np.linspace(0, 12, 400)
        y_vals = a_val * (x_vals ** 2) + b_val * x_vals + c_val

        # Height of trajectory right at wall_x
        y_at_wall = a_val * (wall_x ** 2) + b_val * wall_x + c_val
        cleared = y_at_wall > wall_height

        plt.figure(figsize=(8, 5))
        plt.plot(x_vals, y_vals, linewidth=2.5, label=f"y = {a_val:.2f}x² + {b_val:.2f}x + {c_val:.2f}")

        # Draw wall
        plt.bar(
            wall_x,
            wall_height,
            width=wall_width,
            align="center",
            color="crimson",
            alpha=0.85,
            label=f"Wall (x={wall_x}, h={wall_height})",
        )

        status_color = "green" if cleared else "red"
        status_text = "CLEARED WALL!" if cleared else "HIT / BELOW WALL"
        plt.scatter([wall_x], [y_at_wall], color=status_color, zorder=6, s=70)
        plt.annotate(
            f"{status_text} (y={y_at_wall:.2f})",
            (wall_x, y_at_wall),
            textcoords="offset points",
            xytext=(10, 8),
            fontsize=10,
            fontweight="bold",
            color=status_color,
        )

        plt.axhline(0, color="black", linewidth=1)
        plt.axvline(0, color="black", linewidth=1)
        plt.xlim(0, 12)
        plt.ylim(-2, max(12, wall_height + 4, float(np.max(y_vals)) + 1))
        plt.grid(True, linestyle="--", alpha=0.5)
        plt.xlabel("Horizontal Distance (x)")
        plt.ylabel("Height (y)")
        plt.title(f"Projectile Trajectory {title_extra}")
        plt.legend(loc="upper right")
        plt.show()
        return cleared

    if level == "2":
        print(f"Level 2 Target: Wall at x = {wall_x} with height = {wall_height}.")
        print("Enter coefficients for y = a*x^2 + b*x + c (tip: use negative 'a' for downward arc, e.g. a=-0.5, b=4, c=0):")
        attempts = 0
        while True:
            attempts += 1
            try:
                a_in = float(input("Enter a: ").strip())
                b_in = float(input("Enter b: ").strip())
                c_in = float(input("Enter c: ").strip())
            except ValueError:
                print("Please enter valid numbers for a, b, and c.")
                continue

            won = plot_projectile_scene(a_in, b_in, c_in, f"| Attempt {attempts}")
            if won:
                print(f"Success! You cleared the wall in {attempts} attempt(s).")
                break
            again = input("Try another set of (a, b, c)? (y/n): ").strip().lower()
            if again != "y":
                break
    else:
        print(f"Level 1 Target: Move sliders to clear the wall at x = {wall_x}, height = {wall_height}.")
        a_slider = widgets.FloatSlider(value=-0.4, min=-2.0, max=0.5, step=0.05, description="a:")
        b_slider = widgets.FloatSlider(value=3.0, min=-5.0, max=10.0, step=0.25, description="b:")
        c_slider = widgets.FloatSlider(value=0.0, min=-2.0, max=6.0, step=0.25, description="c:")
        out = widgets.Output()

        def on_change(_=None):
            with out:
                clear_output(wait=True)
                plot_projectile_scene(a_slider.value, b_slider.value, c_slider.value, "| Slider Mode")

        a_slider.observe(on_change, names="value")
        b_slider.observe(on_change, names="value")
        c_slider.observe(on_change, names="value")

        display(widgets.VBox([a_slider, b_slider, c_slider, out]))
        on_change()


# ==========================================
# MAIN GAME LAUNCHER
# ==========================================
def run_math_games():
    while True:
        print("\n=== Python Math Games Hub ===")
        print("1. Scatter Plot Game")
        print("2. Algebra Practice Game")
        print("3. Projectile Game")
        print("q. Quit")
        choice = input("Choose a game (1-3 or q): ").strip().lower()

        if choice == "q":
            print("Thanks for playing!")
            break
        elif choice == "1":
            scatter_plot_game()
        elif choice == "2":
            algebra_practice_game()
        elif choice == "3":
            projectile_game()
        else:
            print("Please select 1, 2, 3, or q.")


# Uncomment below to start the game hub in Google Colab:
# run_math_games()