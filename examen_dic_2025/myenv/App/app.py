# app.py
import streamlit as st
import sympy as sp
from sympy import latex

from src.solvers.abs_linear_gt_linear import solve_abs_linear_gt_linear, x
from src.plots.plot_inequality import plot_sign
from src.core.pretty import pretty_user_latex


st.title("Math Exam Solver - Explicación paso a paso (MVP)")

user_str = st.text_input(
    "Ingresá una inecuación (sintaxis Sympy). Ej: Abs(4-x) > 10 - 2*x",
    value="Abs(4-x) > 10 - 2*x"
)

if st.button("Resolver (con pasos)"):
    try:
        # Parseo Sympy (para resolver)
        ineq = sp.sympify(user_str, locals={"x": x, "Abs": sp.Abs})

        # ✅ Mostrar lo que escribió el usuario (sin canonizar)
        st.subheader("Inecuación ingresada (como la escribiste)")
        st.latex(pretty_user_latex(user_str))

        # (opcional) Mostrar cómo lo interpreta Sympy
        st.subheader("Interpretación interna (Sympy)")
        st.latex(latex(ineq))

        # Resolver con pasos
        trace = solve_abs_linear_gt_linear(ineq)

        st.subheader("Pasos")
        for step in trace.steps:
            st.markdown(f"### {step.title}")
            if step.text:
                st.write(step.text)
            if step.latex:
                st.latex(step.latex)
            if step.note:
                st.info(step.note)

        st.subheader("Gráfica (signo)")
        # Graficar g(x) = |u(x)| - v(x)
        left = ineq.lhs  # Abs(u)
        u = left.args[0]
        v = ineq.rhs
        g = sp.Abs(u) - v

        st.pyplot(plot_sign(g, x, x_min=-5, x_max=15, title="g(x)=|u(x)|-v(x) (queremos g(x)>0)"))

    except Exception as e:
        st.error(str(e))
