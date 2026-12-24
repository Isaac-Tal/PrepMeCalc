"""Polynomial Solver. Polynomials were expanded by hand from chosen roots."""
from math import sqrt

from ti.harness import Case

CASES = [
    Case("three whole roots", [3, 1, -6, 11, -6], {"X=": [1, 2, 3]}, ["REAL ROOTS"], ["COMPLEX"]),
    Case("cube roots of 8", [3, 1, 0, 0, -8], {"X=": [2, -1 - sqrt(3) * 1j, -1 + sqrt(3) * 1j]},
         ["REAL ROOTS", "COMPLEX PAIR"]),
    Case("leading coefficient and fractions", [3, 6, -5, -2, 1], {"X=": [-0.5, 1 / 3, 1]}),
    Case("four real roots on two pages", [4, 1, 0, -5, 0, 4], {"X=": [-2, -1, 1, 2]}, ["MORE REAL ROOTS"]),
    Case("no real roots", [4, 1, 0, 5, 0, 4], shows=["NO REAL ROOTS", "COMPLEX PAIR"], hides=["MORE"]),
    Case("irrational roots", [3, 1, -1, -2, 2], {"X=": [-sqrt(2), 1, sqrt(2)]}),
    Case("quadratic", [2, 1, -1, -1], {"X=": [(1 - sqrt(5)) / 2, (1 + sqrt(5)) / 2]}),
    Case("quintic without a formula", [5, 1, 0, 0, 0, -1, -1], shows=["REAL ROOTS", "COMPLEX PAIR"]),
    Case("double root", [3, 1, -4, 5, -2], {"X=": [1, 1, 2]}, kind="edge"),
    Case("fourth power", [4, 1, -12, 54, -108, 81], {"X=": [3, 3, 3, 3]}, kind="edge"),
    Case("double complex pair", [4, 1, -4, 14, -20, 25], {"X=": [1 - 2j, 1 + 2j, 1 - 2j, 1 + 2j]},
         ["NO REAL ROOTS"], kind="edge"),
    Case("roots at zero", [4, 2, -6, 0, 0, 0], {"X=": [0, 0, 0, 3]}, kind="edge"),
    Case("only the first term", [5, 7, 0, 0, 0, 0, 0], {"X=": [0] * 5}, kind="edge"),
    Case("degree 8, whole roots 1 to 8", [8, 1, -36, 546, -4536, 22449, -67284, 118124, -109584, 40320],
         {"X=": [1, 2, 3, 4, 5, 6, 7, 8]}, kind="edge", tol=1e-7),
    Case("eighth roots of unity", [8, 1, 0, 0, 0, 0, 0, 0, 0, -1], shows=["REAL ROOTS", "COMPLEX PAIR"], kind="edge"),
    Case("very different sizes", [3, 1, -1001.001, 1002.001 - 0.0, -1],
         shows=["REAL ROOTS"], hides=["COMPLEX"], kind="edge"),
    Case("degree too large", [9], shows=["FROM 2 TO 8"], kind="invalid"),
    Case("degree not whole", [2.5], shows=["DEGREE MUST BE A"], kind="invalid"),
    Case("complex degree", ["3𝑖"], shows=["DEGREE MUST BE A"], kind="invalid"),
    Case("complex coefficient", [2, 1, "2𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("leading zero", [2, 0, 1, 1], shows=["CANNOT BE 0"], kind="invalid"),
    Case("sizes too far apart", [2, "1ᴇ⁻9", 100, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [2, 1, -3, 2, "AGAIN", 2, 1, 0, 1, "MAIN MENU"], {"X=": [1, 2, -1j, 1j]}),
]
