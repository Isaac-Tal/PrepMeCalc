"""Binomial Theorem. Expected values use exact integers and fractions."""
from math import comb

from ti.harness import Case

ALL, TERM, POWER = "FULL EXPANSION", "TERM NUMBER", "POWER OF X"


def label(n, k):
    part = lambda v, e: "" if e == 0 else v if e == 1 else f"{v}^{e}"
    return part("X", n - k) + part("Y", k) + " COEF="


def expansion(a, b, n):
    return {label(n, k): comb(n, k) * a ** (n - k) * b ** k for k in range(n + 1)}


CASES = [
    Case("cube", [ALL, 1, 1, 3], {"X^3 COEF=": 1, "X^2Y COEF=": 3, "XY^2 COEF=": 3, "Y^3 COEF=": 1},
         hides=["N CHOOSE", "ROUNDED"]),
    Case("(2X-3)^4", [ALL, 2, -3, 4], {"X^4 COEF=": 16, "X^3Y COEF=": -96, "X^2Y^2 COEF=": 216,
         "XY^3 COEF=": -216, "Y^4 COEF=": 81}),
    Case("two-digit exponents", [ALL, 1, 2, 12], expansion(1, 2, 12)),
    Case("first power", [ALL, 5, -7, 1], {"X COEF=": 5, "Y COEF=": -7}, kind="edge"),
    Case("fifth term of (X+2)^10", [TERM, 1, 2, 10, 5], {"X^6Y^4 COEF=": 3360, "N CHOOSE K=": 210}),
    Case("coefficient of X^3 in (2X+5)^7", [POWER, 2, 5, 7, 3], {"X^3Y^4 COEF=": 35 * 8 * 625, "N CHOOSE K=": 35}),
    Case("fraction", [POWER, "1/2", 3, 5, 4], {"X^4Y COEF=": 15 / 16, "EXACT COEF=": "15/16"}),
    Case("constant term", [POWER, 3, 2, 6, 0], {"Y^6 COEF=": 64, "N CHOOSE K=": 1}, kind="edge"),
    Case("last term number", [TERM, 1, -1, 5, 6], {"Y^5 COEF=": -1}, kind="edge"),
    Case("largest N", [TERM, 1, 1, 50, 26], {"X^25Y^25 COEF=": comb(50, 25)}, ["(ROUNDED)"], kind="edge"),
    Case("N of 0", [ALL, 1, 1, 0], shows=["1 TO 50"], kind="invalid"),
    Case("N not whole", [ALL, 1, 1, 2.5], shows=["1 TO 50"], kind="invalid"),
    Case("A is 0", [ALL, 0, 1, 2], shows=["REAL AND NOT 0"], kind="invalid"),
    Case("complex refused", [ALL, "𝑖", 1, 2], shows=["REAL AND NOT 0"], kind="invalid"),
    Case("term 0", [TERM, 1, 1, 4, 0], shows=["TERM MUST BE"], kind="invalid"),
    Case("term past the end", [TERM, 1, 1, 4, 6], shows=["TERM MUST BE"], kind="invalid"),
    Case("power too high", [POWER, 1, 1, 4, 5], shows=["POWER MUST BE"], kind="invalid"),
    Case("complex power", [POWER, 1, 1, 4, "𝑖"], shows=["POWER MUST BE"], kind="invalid"),
    Case("overflow", [ALL, 1000, 1000, 50], shows=["TERMS ARE TOO"], kind="invalid"),
    Case("run again", [TERM, 1, 1, 2, 2, "AGAIN", TERM, 1, 3, 2, 2, "MAIN MENU"], {"XY COEF=": [2, 6]}),
]
