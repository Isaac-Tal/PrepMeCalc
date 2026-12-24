"""Riemann Sums. Expected values are the sums worked out by hand or term by term in Python."""
from math import pi, sin, sqrt

from ti.harness import Case

L, R, M, T, ALL = "LEFT", "RIGHT", "MIDPOINT", "TRAPEZOID", "ALL FOUR"
LS, RS, MS, TS = "LEFT SUM=", "RIGHT SUM=", "MIDPOINT SUM=", "TRAPEZOID SUM="


def total(f, a, b, n, shift):
    h = (b - a) / n
    return h * sum(f(a + (k + shift) * h) for k in range(n))


CASES = [
    Case("all four for X²", [ALL, "X²", 0, 4, 4], {"WIDTH=": 1, LS: 14, RS: 30, MS: 21, TS: 22}),
    Case("left only", [L, "X²", 0, 4, 4], {"WIDTH=": 1, LS: 14}, hides=[RS, MS, TS]),
    Case("right only", [R, "2X+1", 1, 3, 4], {"WIDTH=": 0.5, RS: 11}, hides=[LS, MS, TS]),
    Case("midpoint only", [M, "X²", 0, 2, 2], {MS: 2.5}, hides=[LS, RS, TS]),
    Case("trapezoid only", [T, "1/X", 1, 2, 2], {TS: 17 / 24}, hides=[LS, RS, MS]),
    Case("sine", [ALL, "sin(Xʳ)", 0, "π", 6], {LS: total(sin, 0, pi, 6, 0), RS: total(sin, 0, pi, 6, 1),
         MS: total(sin, 0, pi, 6, 0.5), TS: total(sin, 0, pi, 6, 0)}),
    Case("one strip", [ALL, "X", 2, 6, 1], {LS: 8, RS: 24, MS: 16, TS: 16}, kind="edge"),
    Case("left sum skips an undefined right end", [L, "1/(X-2)", 0, 2, 4], {LS: -25 / 12}, kind="edge"),
    Case("right sum skips an undefined left end", [R, "1/X", 0, 1, 2], {RS: 1.5}, kind="edge"),
    Case("midpoints skip both ends", [M, "1/X", 0, 1, 2], {MS: 8 / 3}, kind="edge"),
    Case("last point stays in the domain", [T, "√(1-X²)", 0, 1, 3], {TS: (0.5 + sqrt(8) / 3 + sqrt(5) / 3) / 3},
         kind="edge"),
    Case("backwards interval", [L, "X²", 4, 0, 4], {"WIDTH=": -1, LS: -30}, kind="edge"),
    Case("100 strips", [ALL, "X", 0, 1, 100], {LS: 0.495, RS: 0.505, MS: 0.5, TS: 0.5}, kind="edge"),
    Case("no strips", [L, "X", 0, 1, 0], shows=["1 TO 100"], kind="invalid"),
    Case("part of a strip", [L, "X", 0, 1, 2.5], shows=["1 TO 100"], kind="invalid"),
    Case("complex N", [L, "X", 0, 1, "𝑖"], shows=["1 TO 100"], kind="invalid"),
    Case("complex limit", [L, "X", "𝑖", 1, 2], shows=["REAL NUMBERS"], kind="invalid"),
    Case("run again", [L, "X", 0, 1, 1, "AGAIN", R, "X", 0, 1, 1, "MAIN MENU"], {LS: 0, RS: 1}),
]
