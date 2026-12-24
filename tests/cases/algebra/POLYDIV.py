"""Polynomial Division. Divisions worked out by hand; the expected products were multiplied back."""
from ti.harness import Case

S, P = "DIVIDE BY X-R", "BY POLYNOMIAL"
X = ["COEF OF X^%d=" % n for n in range(9)]
K, R = "CONSTANT=", "REMAINDER="
CASES = [
    Case("exact synthetic division", [S, 3, 1, -6, 11, -6, 2], {X[2]: 1, X[1]: -4, K: 3, R: 0},
         ["QUOTIENT", "THIS IS P(R)", "DIVIDES EVENLY,"]),
    Case("synthetic with remainder", [S, 2, 2, 3, -4, -1], {X[1]: 2, K: 1, R: -5}, hides=["DIVIDES"]),
    Case("missing terms", [S, 4, 1, 0, 0, 0, -10, 3], {X[3]: 1, X[2]: 3, X[1]: 9, K: 27, R: 71}),
    Case("quadratic divisor", [P, 3, 2, 1, -2, 0, 5, 1, 0, 1], {X[1]: [1, -1], K: [-2, 7]}, ["REMAINDER"], ["DIVIDES"]),
    Case("quadratic factor", [P, 4, 2, 1, 0, 0, 0, -16, 1, 0, 4], {X[2]: 1, X[1]: [0, 0], K: [-4, 0]},
         ["DIVIDES EVENLY,"]),
    Case("divisor 2X-1", [P, 2, 1, 4, 4, 1, 2, -1], {X[1]: 2, K: [3, 4]}),
    Case("degree 1 top", [S, 1, 3, 7, -2], {K: 3, R: 1}, kind="edge"),
    Case("same polynomial", [P, 2, 2, 3, 1, 5, 3, 1, 5], {K: [1, 0], X[1]: 0}, ["DIVIDES EVENLY,"], kind="edge"),
    Case("a root of one third still divides evenly", [S, 2, 3, 5, -2, "1/3"], {X[1]: 3, K: 6, R: 0},
         ["DIVIDES EVENLY,"], kind="edge"),
    Case("degree 8", [S, 8, 1, 0, 0, 0, 0, 0, 0, 0, -1, 1],
         {**{X[n]: 1 for n in range(1, 8)}, K: 1, R: 0}, kind="edge"),
    Case("bottom degree larger", [P, 1, 2], shows=["THE REMAINDER"], kind="edge"),
    Case("degree not whole", [S, 1.5], shows=["DEGREES MUST BE"], kind="invalid"),
    Case("degree 0", [P, 3, 0], shows=["DEGREES MUST BE"], kind="invalid"),
    Case("degree complex", [S, "𝑖"], shows=["DEGREES MUST BE"], kind="invalid"),
    Case("complex coefficient", [S, 1, 1, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex R", [S, 1, 1, 1, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("leading zero on top", [S, 1, 0, 1, 1], shows=["CANNOT BE 0"], kind="invalid"),
    Case("leading zero below", [P, 1, 1, 1, 1, 0, 1], shows=["CANNOT BE 0"], kind="invalid"),
    Case("huge number", [S, 1, 1, "1ᴇ60", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [S, 1, 1, 1, 1, "AGAIN", S, 1, 1, 1, -1, "MAIN MENU"], {K: [1, 1], R: [2, 0]}),
]
