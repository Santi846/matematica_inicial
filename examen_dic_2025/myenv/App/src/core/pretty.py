# src/core/pretty.py
import re

def pretty_user_latex(user_str: str) -> str:
    """
    Convierte un input estilo Sympy (por ej: 'Abs(4-x) > 10 - 2*x')
    a una representación LaTeX amigable para el usuario:
      - Abs(...) -> |...|
      - quita '*'
      - mantiene orden del usuario (no canoniza como Sympy)
    Limitación MVP: Abs(...) no soporta paréntesis anidados complejos dentro.
    """
    s = (user_str or "").strip()

    # Abs( ... ) -> | ... |
    # MVP: captura el contenido dentro de Abs() si no hay paréntesis anidados
    s = re.sub(r"Abs\(([^()]*)\)", r"|\1|", s)

    # Quitar multiplicación explícita: 2*x -> 2x
    s = s.replace("*", "")

    # Mejorar espaciado de operadores comunes (para verse lindo en latex)
    # Ojo: el orden importa (>= antes que >, <= antes que <)
    s = s.replace(">=", r" \ge ")
    s = s.replace("<=", r" \le ")
    s = s.replace(">",  r" > ")
    s = s.replace("<",  r" < ")

    # Normalizar espacios múltiples
    s = re.sub(r"\s+", " ", s).strip()

    # Importante: st.latex espera una expresión LaTeX, pero esto funciona bien
    # porque estamos usando barras | |, operadores, etc.
    return s
