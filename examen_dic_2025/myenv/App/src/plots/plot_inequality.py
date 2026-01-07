# src/plots/plot_inequality.py
import numpy as np
import sympy as sp
import matplotlib.pyplot as plt

def plot_sign(expr, x_symbol, x_min=-10, x_max=10, title=""):
    f = sp.lambdify(x_symbol, expr, "numpy")
    xs = np.linspace(x_min, x_max, 2000)
    ys = f(xs)

    plt.figure()
    plt.axhline(0)
    plt.plot(xs, ys)
    plt.title(title)
    plt.xlabel("x")
    plt.ylabel("value")
    plt.grid(True)
    plt.show()
