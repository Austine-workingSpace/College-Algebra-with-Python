# Math Games

[Back to the project overview](../README.md)

This folder contains three practice games covering coordinates, algebra, and
quadratic functions. Start the game hub from the repository root:

```bash
python math_games/main.py
```

## Games

- **Scatter Plot Coordinate Game:** identify the coordinates of randomly
  generated integer points. Easy and hard modes use different graph bounds,
  point counts, and answer tolerances.
- **Algebra Practice Game:** solve randomly generated one-step or two-step
  equations. Choose a difficulty and the number of questions.
- **Projectile Wall Game:** choose coefficients for a quadratic trajectory
  and try to clear a randomly placed wall. Level 1 provides sliders; Level 2
  asks for the coefficients `a`, `b`, and `c` in `y = a*x^2 + b*x + c`.

## Code organization

[`main.py`](./main.py) contains one function for each activity:

- `scatter_plot_game()` plots points and checks coordinate guesses.
- `algebra_practice_game()` generates questions with known integer answers.
- `projectile_game()` runs the coefficient or slider challenge.
- `run_math_games()` displays the game-selection menu.

The games use Python's `random` module to generate challenges. NumPy and
Matplotlib support plots, and `ipywidgets` supplies the projectile sliders.

## Running and dependencies

The menu starts when `main.py` is run directly. The slider version of the
projectile game uses notebook widgets and is intended for Jupyter or Google
Colab. Other game modes use terminal prompts; plotting still requires a
working Matplotlib display backend.

Install dependencies using the steps in the
[project overview](../README.md).

