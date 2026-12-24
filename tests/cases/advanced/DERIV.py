"""Numerical Derivatives. Expected values come from the calculus rules, worked out by hand.

Trig uses the radian mark so that the answer is the same in either angle mode.
"""
from math import cos, exp, log

from ti.harness import Case

F = "F'(X) IS ABOUT="
near = dict(tol=1e-6)
NONE = ["NO DERIVATIVE"]

CASES = [
    Case("square", ["X²", 3], {"F(X)=": 9, F: 6}, ["INCREASING"], **near),
    Case("polynomial", ["X^3-4X+1", -2], {"F(X)=": 1, F: 8}, **near),
    Case("sine", ["sin(Xʳ)", 1], {F: cos(1)}, **near),
    Case("exponential", ["𝑒^(2X)", 1], {F: 2 * exp(2)}, **near),
    Case("reciprocal", ["1/X", 2], {F: -0.25}, ["DECREASING"], **near),
    Case("natural log close to 0", ["ln(X)", 0.001], {"F(X)=": log(0.001), F: 1000}, **near),
    Case("square root", ["√(X)", 4], {F: 0.25}, **near),
    Case("quotient", ["X/(X²+1)", 2], {F: -3 / 25}, **near),
    Case("constant", ["7", 2], {"F(X)=": 7, F: 0}, ["FLAT HERE"], kind="edge"),
    Case("minimum", ["X²-6X", 3], {F: 0}, ["FLAT HERE"], kind="edge"),
    Case("inflection", ["X^3", 0], {F: 0}, ["FLAT HERE"], kind="edge"),
    Case("large X", ["X^3", 1000], {F: 3e6}, kind="edge", **near),
    Case("corner", ["abs(X-2)", 2], {"LEFT SLOPE=": -1, "RIGHT SLOPE=": 1}, ["CORNER, NO SLOPE"], [F], kind="edge"),
    Case("corner on a curve", ["abs(X²-1)", 1], {"LEFT SLOPE=": -2, "RIGHT SLOPE=": 2}, kind="edge"),
    Case("smooth beside a corner", ["Xabs(X)", 0], {F: 0}, ["FLAT HERE"], ["CORNER"], kind="edge"),
    Case("vertical tangent", ["³√(X)", 0], shows=NONE, hides=[F], kind="edge"),
    Case("cusp", ["³√(X²)", 0], shows=NONE, hides=[F, "SLOPE="], kind="edge"),
    Case("jump", ["int(X)", 2], shows=NONE, hides=[F, "SLOPE="], kind="edge"),
    Case("complex refused", ["X²", "𝑖"], shows=["X MUST BE REAL"], kind="invalid"),
    Case("too large", ["X²", "1ᴇ30"], shows=["X IS TOO LARGE"], kind="invalid"),
    Case("run again", ["X²", 1, "AGAIN", "5X", 1, "MAIN MENU"], {F: [2, 5]}, **near),
]
