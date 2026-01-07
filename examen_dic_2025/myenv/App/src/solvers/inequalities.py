# src/solvers/inequalities.py
import sympy as sp
from sympy import Interval, Union, Intersection, Complement, S

x = sp.Symbol('x', real=True)

def solve_ex1():
    # (i) |4 - x| > 10 - 2x
    ineq1 = sp.Abs(4 - x) > (10 - 2*x)
    A = sp.solveset(ineq1, x, domain=S.Reals)

    # (ii) (5/2)^(x^2+3) > (25/4)^(2x)
    ineq2 = (sp.Rational(5,2))**(x**2 + 3) > (sp.Rational(25,4))**(2*x)
    B = sp.solveset(ineq2, x, domain=S.Reals)

    # Complemento de A en R
    Ac = Complement(S.Reals, A)

    # B ∩ A^c
    result = Intersection(B, Ac)

    return {
        "ineq1": ineq1,
        "ineq2": ineq2,
        "A": A,
        "B": B,
        "Ac": Ac,
        "B_inter_Ac": result,
    }
