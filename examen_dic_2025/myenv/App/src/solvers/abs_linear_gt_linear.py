import sympy as sp
from sympy import S
from src.core.types import Step, SolutionTrace

x = sp.Symbol("x", real=True)

def _is_linear(expr):
    # lineal en x: grado 1
    try:
        return sp.Poly(expr, x).degree() <= 1
    except sp.PolynomialError:
        return False

def solve_abs_linear_gt_linear(ineq) -> SolutionTrace:
    # Espera algo como Abs(u) > v
    if not isinstance(ineq, sp.StrictGreaterThan):
        raise ValueError("Solo se soporta el operador '>' (StrictGreaterThan).")

    left = ineq.lhs
    right = ineq.rhs

    if not (left.func == sp.Abs):
        raise ValueError("El lado izquierdo debe ser Abs(u). Ej: Abs(4-x) > 10-2*x")

    u = left.args[0]
    v = right

    if not _is_linear(u) or not _is_linear(v):
        raise ValueError("MVP: solo soporta u(x) y v(x) lineales (ax+b).")

    steps = []

    # Paso 0: mostrar inecuación original
    steps.append(Step(
        title="Planteo",
        latex=sp.latex(ineq),
        text="Partimos de la inecuación ingresada."
    ))

    # Advertencia didáctica
    if v.has(x):
        steps.append(Step(
            title="Aclaración importante",
            text="La propiedad |u| > a ⇔ (u > a) ∪ (u < -a) se usa cuando 'a' es constante. "
                 "Aquí el lado derecho depende de x, así que conviene separar por el signo de u(x).",
            note="Esto no significa que la propiedad sea “falsa”, sino que la separación útil aquí es por el signo del interior del absoluto."
        ))

    # (1) Hallar raíz de u(x)=0
    root_solutions = sp.solveset(sp.Eq(u, 0), x, domain=S.Reals)
    # para lineal debería ser un punto
    steps.append(Step(
        title="1) Hallar el punto donde cambia el signo dentro del valor absoluto",
        latex=sp.latex(sp.Eq(u, 0)) + r"\;\Longrightarrow\; x \in " + sp.latex(root_solutions),
        text="Ese punto separa los casos u(x) ≥ 0 y u(x) < 0."
    ))

    # Determinar el punto crítico (si es único)
    crit_points = list(root_solutions) if isinstance(root_solutions, sp.FiniteSet) else []
    if len(crit_points) != 1:
        raise ValueError("No se pudo determinar un único punto de cambio de signo para u(x).")
    a = crit_points[0]

    # Definición de casos: u>=0 y u<0
    case1_cond = sp.Ge(u, 0)   # u(x) >= 0
    case2_cond = sp.Lt(u, 0)   # u(x) < 0

    steps.append(Step(
        title="2) Separación en casos según el signo de u(x)",
        latex=sp.latex(case1_cond) + r"\quad \text{y}\quad " + sp.latex(case2_cond),
        text="Si u(x) ≥ 0 entonces |u(x)| = u(x). Si u(x) < 0 entonces |u(x)| = -u(x)."
    ))

    # Caso 1: |u|=u
    ineq_case1 = sp.StrictGreaterThan(u, v)
    sol1_raw = sp.solveset(ineq_case1, x, domain=S.Reals)

    # Intersecar con la condición del caso
    sol1 = sp.Intersection(sol1_raw, sp.solveset(case1_cond, x, domain=S.Reals))

    steps.append(Step(
        title="3) Caso 1: u(x) ≥ 0 ⇒ |u(x)| = u(x)",
        latex=sp.latex(ineq_case1) + r"\;\Longrightarrow\; x \in " + sp.latex(sol1_raw),
        text=f"Ahora imponemos además la condición del caso (u(x) ≥ 0) para que sea coherente."
    ))
    steps.append(Step(
        title="4) Revisión de coherencia (Caso 1)",
        latex=r"x \in " + sp.latex(sol1),
        text="Intersección de la solución del caso con la condición del caso."
    ))

    # Caso 2: |u|=-u
    ineq_case2 = sp.StrictGreaterThan(-u, v)
    sol2_raw = sp.solveset(ineq_case2, x, domain=S.Reals)
    sol2 = sp.Intersection(sol2_raw, sp.solveset(case2_cond, x, domain=S.Reals))

    steps.append(Step(
        title="3) Caso 2: u(x) < 0 ⇒ |u(x)| = -u(x)",
        latex=sp.latex(ineq_case2) + r"\;\Longrightarrow\; x \in " + sp.latex(sol2_raw),
        text="Volvemos a imponer la condición del caso (u(x) < 0)."
    ))
    steps.append(Step(
        title="4) Revisión de coherencia (Caso 2)",
        latex=r"x \in " + sp.latex(sol2),
        text="Intersección de la solución del caso con la condición del caso."
    ))

    final_sol = sp.Union(sol1, sol2)

    steps.append(Step(
        title="Conclusión",
        latex=r"\text{Solución}:\quad x \in " + sp.latex(final_sol),
        text="Unimos las soluciones válidas de ambos casos."
    ))

    return SolutionTrace(
        steps=steps,
        result_latex=sp.latex(final_sol),
        result_text=str(final_sol),
    )
