"""Newton's Method. Expected roots come from algebra or from Python's math module."""
from math import exp, log, pi, sqrt

from ti.harness import Case

A, F = "ROOT IS ABOUT=", "F(ROOT)="
FEW = "ONLY A FEW GOOD"

CASES = [
    Case("square root of 2", ["X²-2", 1], {A: sqrt(2)}, ["EVERY ESTIMATE="], [FEW]),
    Case("other root", ["X²-2", -1], {A: -sqrt(2)}),
    Case("cubic", ["X^3-X-2", 1.5], {A: 1.5213797068045676}),
    Case("exponential", ["𝑒^(X)-5", 1], {A: log(5)}),
    Case("cos X = X", ["cos(Xʳ)-X", 1], {A: 0.7390851332151607}),
    Case("natural log", ["ln(X)-1", 2], {A: exp(1)}),
    Case("sine", ["sin(Xʳ)", 3], {A: pi}),
    Case("line takes one step", ["2X-8", 1], {A: 4, F: 0}),
    Case("guess is already the root", ["X²-9", 3], {A: 3, F: 0, "STEPS=": 0}, kind="edge"),
    Case("root at 0", ["X^3+X", 1], {A: 0}, kind="edge"),
    Case("repeated root", ["(X-1)²", 3], {A: 1}, tol=1e-4, kind="edge"),
    Case("flat step does not overflow", ["𝑒^(X)-2", -5], {A: log(2)}, kind="edge"),
    Case("slope of 0", ["X²-4", 0], {"SLOPE IS 0 AT X=": 0}, ["TRY ANOTHER"], [A], kind="edge"),
    Case("no real root", ["X²+1", 0.7], shows=["NO ROOT FOUND."], hides=[A], kind="edge"),
    Case("runs away", ["1/X", 1], shows=["NO ROOT FOUND."], hides=[A], kind="edge"),
    Case("swings out from a vertical tangent", ["³√(X)", 1], shows=["NO ROOT FOUND."], hides=[A], kind="edge"),
    Case("still settling after 50 steps", ["X³-X", 99999999], {A: 1}, ["ONLY A FEW GOOD"], tol=1e-4, kind="edge"),
    Case("complex refused", ["X²-2", "𝑖"], shows=["USE A REAL GUESS"], kind="invalid"),
    Case("huge guess", ["X²-2", "1ᴇ50"], shows=["USE A REAL GUESS"], kind="invalid"),
    Case("run again", ["X-1", 5, "AGAIN", "X-2", 5, "MAIN MENU"], {A: [1, 2]}),
]
