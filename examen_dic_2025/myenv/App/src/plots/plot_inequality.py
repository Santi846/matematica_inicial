import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

def plot_sign(expr, x_symbol, x_min=-10, x_max=10, title=""):
    f = sp.lambdify(x_symbol, expr, "numpy")
    xs = np.linspace(x_min, x_max, 2000)
    ys = f(xs)

    fig, ax = plt.subplots()
    ax.axhline(0)
    ax.plot(xs, ys)
    ax.set_title(title)
    ax.set_xlabel("x")
    ax.set_ylabel("value")
    ax.grid(True)
    return fig
