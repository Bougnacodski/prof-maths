#!/usr/bin/env python3
"""Vérifie avec SymPy les calculs usuels d'une copie ou d'une correction.

Usage :
  verifier.py derivee   <f> <f' proposée>        [--var x]
  verifier.py primitive <f> <F proposée>         [--var x]
  verifier.py limite    <f> <point> <limite proposée>  [--var x]   (point : 0, oo, -oo, 1/2…)
  verifier.py dl        <f> <point> <ordre> <partie régulière proposée> [--var x]
  verifier.py egalite   <expr1> <expr2>          [--var x]
  verifier.py matrice   <matrice>                 (déterminant, rang, valeurs propres)

Les expressions suivent la syntaxe SymPy : x**2, sin(x), exp(x), log(x), sqrt(x), oo.
Sortie : OK, FAUX (avec la valeur calculée) ou INDÉTERMINÉ si SymPy ne conclut pas.
Code de retour : 0 si OK ou informatif, 1 si FAUX, 2 si INDÉTERMINÉ ou erreur.
"""

import argparse
import sys

try:
    import sympy as sp
except ImportError:
    sys.exit("SymPy est requis : pip install sympy")


def lire(expr: str, var: sp.Symbol) -> sp.Expr:
    try:
        return sp.sympify(expr, locals={var.name: var})
    except (sp.SympifyError, SyntaxError) as e:
        sys.exit(f"Expression illisible : {expr!r} ({e})")


def nul(expr: sp.Expr):
    """True si expr est identiquement nulle, False si non nulle, None si indéterminé."""
    s = sp.simplify(expr)
    if s == 0:
        return True
    egal = s.equals(0)
    return egal


def conclure(ok, attendu=None) -> int:
    if ok is True:
        print("OK")
        return 0
    if ok is False:
        print("FAUX" + (f" — valeur calculée : {attendu}" if attendu is not None else ""))
        return 1
    print("INDÉTERMINÉ — SymPy ne conclut pas ; vérifier à la main"
          + (f" (valeur calculée : {attendu})" if attendu is not None else ""))
    return 2


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("operation", choices=["derivee", "primitive", "limite", "dl", "egalite", "matrice"])
    p.add_argument("args", nargs="+")
    p.add_argument("--var", default="x", help="variable (défaut : x)")
    a = p.parse_args()
    x = sp.Symbol(a.var, real=True)
    op, args = a.operation, a.args

    besoins = {"derivee": 2, "primitive": 2, "limite": 3, "dl": 4, "egalite": 2, "matrice": 1}
    if len(args) != besoins[op]:
        p.error(f"{op} attend {besoins[op]} argument(s), reçu {len(args)}")

    if op == "derivee":
        f, g = lire(args[0], x), lire(args[1], x)
        vraie = sp.diff(f, x)
        return conclure(nul(vraie - g), sp.simplify(vraie))

    if op == "primitive":
        f, F = lire(args[0], x), lire(args[1], x)
        # F convient si F' = f (à constante près)
        return conclure(nul(sp.diff(F, x) - f), sp.integrate(f, x))

    if op == "limite":
        f, a0, l = lire(args[0], x), lire(args[1], x), lire(args[2], x)
        vraie = sp.limit(f, x, a0)
        if vraie.has(sp.oo, -sp.oo, sp.zoo, sp.nan) or l.has(sp.oo, -sp.oo):
            return conclure(vraie == l, vraie)
        return conclure(nul(vraie - l), vraie)

    if op == "dl":
        f, a0, n, prop = lire(args[0], x), lire(args[1], x), int(args[2]), lire(args[3], x)
        vraie = sp.series(f, x, a0, n + 1).removeO()
        return conclure(nul(sp.expand(vraie - prop)), sp.expand(vraie))

    if op == "egalite":
        e1, e2 = lire(args[0], x), lire(args[1], x)
        return conclure(nul(e1 - e2))

    if op == "matrice":
        try:
            M = sp.Matrix(sp.sympify(args[0]))
        except Exception as e:  # noqa: BLE001
            sys.exit(f"Matrice illisible : {args[0]!r} ({e})")
        print(f"déterminant : {sp.simplify(M.det()) if M.is_square else 'non carrée'}")
        print(f"rang : {M.rank()}")
        if M.is_square:
            lam = sp.Symbol("lambda")
            print(f"polynôme caractéristique : {sp.factor(M.charpoly(lam).as_expr())}")
            print("valeurs propres (multiplicité) : "
                  + ", ".join(f"{v} ({m})" for v, m in M.eigenvals().items()))
            print(f"diagonalisable sur C : {M.is_diagonalizable()}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
