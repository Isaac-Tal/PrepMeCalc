"""Limits. Expected values are standard limits known exactly."""
from math import e

from ti.harness import Case

TWO, LEFT, RIGHT, INF, NEG = "X TO A NUMBER", "LEFT SIDE", "RIGHT SIDE", "X TO INFINITY", "X TO ⁻INFINITY"
L, FL, FR = "LIMIT IS ABOUT=", "FROM THE LEFT=", "FROM THE RIGHT="
near = dict(tol=1e-6)

CASES = [
    Case("removable hole", [TWO, "(X²-9)/(X-3)", 3], {FL: 6, FR: 6, L: 6}, **near),
    Case("sin(X)/X", [TWO, "sin(Xʳ)/X", 0], {L: 1}, **near),
    Case("(1-cos X)/X²", [TWO, "(1-cos(Xʳ))/X²", 0], {L: 0.5}, **near),
    Case("rationalize", [TWO, "(√(X+4)-2)/X", 0], {L: 0.25}, **near),
    Case("rational at infinity", [INF, "(3X²+1)/(2X²-5X)"], {L: 1.5}, **near),
    Case("e", [INF, "(1+1/X)^X"], {L: e}, **near),
    Case("decay", [INF, "X𝑒^(⁻X)"], {L: 0}),
    Case("minus infinity", [NEG, "(2X-1)/abs(X)"], {L: -2}, **near),
    Case("hole at a large number", [TWO, "(X²-250000)/(X-500)", 500], {L: 1000}, **near),
    Case("jump", [TWO, "abs(X)/X", 0], {FL: -1, FR: 1}, ["SIDES DIFFER:"], [L], kind="edge"),
    Case("same infinity on both sides", [TWO, "1/X²", 0], {FL: "INFINITY", FR: "INFINITY", L: "INFINITY"},
         kind="edge"),
    Case("opposite infinities", [TWO, "1/(X-2)", 2], {FL: "-INFINITY", FR: "INFINITY"}, ["SIDES DIFFER:"],
         kind="edge"),
    Case("one side infinite", [TWO, "𝑒^(1/X)", 0], {FL: 0, FR: "INFINITY"}, ["SIDES DIFFER:"], kind="edge"),
    Case("square root from the right", [RIGHT, "√(X)", 0], {L: 0}, kind="edge"),
    Case("X ln X", [RIGHT, "Xln(X)", 0], {L: 0}, kind="edge"),
    Case("slow infinity", [RIGHT, "ln(X)", 0], {L: "-INFINITY"}, kind="edge"),
    Case("floor from the left", [LEFT, "int(X)", 3], {L: 2}, kind="edge"),
    Case("polynomial growth", [NEG, "X^3"], {L: "-INFINITY"}, kind="edge"),
    Case("square root growth", [INF, "√(X)"], {L: "INFINITY"}, kind="edge"),
    Case("slow decay", [INF, "ln(X)/X"], {L: 0}, kind="edge"),
    Case("wild oscillation", [TWO, "sin((1/X)ʳ)", 0], {FL: "NOT CLEAR", FR: "NOT CLEAR"}, ["NO CLEAR LIMIT"],
         kind="edge"),
    Case("oscillation at infinity", [INF, "cos(Xʳ)"], {L: "NOT CLEAR"}, kind="edge"),
    Case("too slow to tell", [RIGHT, "1/ln(X)", 0], {L: "NOT CLEAR"}, kind="edge"),
    Case("complex refused", [TWO, "X", "𝑖"], shows=["USE A REAL"], kind="invalid"),
    Case("too large", [TWO, "X", "1ᴇ20"], shows=["USE A REAL"], kind="invalid"),
    Case("run again", [LEFT, "X+1", 1, "AGAIN", LEFT, "X+2", 1, "MAIN MENU"], {L: [2, 3]}),
]
