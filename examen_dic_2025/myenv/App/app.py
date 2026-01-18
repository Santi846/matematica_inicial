# app.py
import streamlit as st
import sympy as sp
from sympy import latex
from src.solvers.inequalities import solve_ex1, x
from src.plots.plot_inequality import plot_sign

st.title("Math Exam Solver (MVP)")

if st.button("Resolver Ejercicio 1"):
    out = solve_ex1()

    st.subheader("(a)(i)")
    st.latex(latex(out["ineq1"]))
    st.write("A =", out["A"])

    # gráfica g(x)
    g = sp.Abs(4 - x) - (10 - 2*x)
    st.write("Graficando g(x) = |4-x| - (10-2x) (solución: g(x) > 0)")
    st.pyplot(plot_sign(g, x, x_min=-5, x_max=15, title="Inecuación (i): g(x)"))

    st.subheader("(a)(ii)")
    st.latex(latex(out["ineq2"]))
    st.write("B =", out["B"])

    # gráfica h(x) usando log
    h = (x**2 + 3)*sp.log(sp.Rational(5,2)) - (2*x)*sp.log(sp.Rational(25,4))
    st.write("Graficando h(x) (equivalente en log): h(x) > 0")
    st.pyplot(plot_sign(h, x, x_min=-5, x_max=8, title="Inecuación (ii): h(x)"))

    st.subheader("(b)")
    st.write("A^c =", out["Ac"])
    st.write("B ∩ A^c =", out["B_inter_Ac"])
