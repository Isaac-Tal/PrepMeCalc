"""Trig Graph Analyzer. Expected values were worked out by hand from the textbook formulas."""
from math import pi

from ti.harness import Case

S, T = "SINE OR COSINE", "TANGENT"
PLUS, FACTORED = "A*F(BX+C)+D", "A*F(B(X-C))+D"
R, G = "RADIANS", "DEGREES"
FLAT = ["A AND B CANNOT", "IS A FLAT LINE"]
SIZE = ["NUMBERS ARE TOO", "LARGE OR TOO"]
CASES = [
    Case("3sin(2x-π/3)+1", [S, PLUS, R, 3, 2, "-π/3", 1], {"AMPLITUDE=": 3, "PERIOD=": pi, "PHASE SHIFT=": pi / 6,
         "VERTICAL SHIFT=": 1, "MAXIMUM=": 4, "MINIMUM=": -2, "PERIOD/π=": 1, "PHASE SHIFT/π=": "1/6"},
         ["(RIGHT)"], ["FLIPPED"]),
    Case("factored form", [S, FACTORED, R, -0.5, 3, "-π/4", -2], {"AMPLITUDE=": 0.5, "PERIOD=": 2 * pi / 3,
         "PHASE SHIFT=": -pi / 4, "VERTICAL SHIFT=": -2, "MAXIMUM=": -1.5, "MINIMUM=": -2.5, "PERIOD/π=": "2/3",
         "PHASE SHIFT/π=": "-1/4"}, ["(LEFT)", "A<0: FLIPPED"]),
    Case("degrees", [S, PLUS, G, 5, 4, 60, 0], {"AMPLITUDE=": 5, "PERIOD=": 90, "PHASE SHIFT=": -15, "MAXIMUM=": 5,
         "MINIMUM=": -5}, ["(LEFT)"], ["EXACT", "/π"]),
    Case("period from π", [S, PLUS, R, 2, "π/6", 0, 10], {"PERIOD=": 12, "PHASE SHIFT=": 0, "MAXIMUM=": 12,
         "MINIMUM=": 8, "PERIOD/π=": 12 / pi}, hides=["(LEFT)", "(RIGHT)", "PHASE SHIFT/π"]),
    Case("tangent in radians", [T, FACTORED, R, 2, 0.5, "π/4", 3], {"PERIOD=": 2 * pi, "PHASE SHIFT=": pi / 4,
         "VERTICAL SHIFT=": 3, "ASYMPTOTE X=": 5 * pi / 4, "PERIOD/π=": 2, "PHASE SHIFT/π=": "1/4"},
         ["NO AMPLITUDE"], ["MAXIMUM", "MINIMUM", "AMPLITUDE="]),
    Case("tangent in degrees", [T, PLUS, G, -1, 3, 30, 0], {"PERIOD=": 60, "PHASE SHIFT=": -10, "ASYMPTOTE X=": 20},
         ["A<0: FLIPPED"], ["EXACT"]),
    Case("shift that is not a fraction of π", [S, PLUS, R, 1, 2, 3, 0], {"PHASE SHIFT=": -1.5, "PERIOD/π=": 1},
         hides=["PHASE SHIFT/π"]),
    Case("negative B", [S, PLUS, R, 1, -2, "π/2", 0], {"PERIOD=": pi, "PHASE SHIFT=": pi / 4, "PHASE SHIFT/π=": "1/4"},
         ["(RIGHT)"], kind="edge"),
    Case("plain sine", [S, FACTORED, G, 1, 1, 0, 0], {"AMPLITUDE=": 1, "PERIOD=": 360, "PHASE SHIFT=": 0,
         "VERTICAL SHIFT=": 0}, hides=["(LEFT)", "(RIGHT)"], kind="edge"),
    Case("A=0", [S, PLUS, R, 0, 2, 1, 1], shows=FLAT, kind="invalid"),
    Case("B=0", [T, PLUS, R, 2, 0, 1, 1], shows=FLAT, kind="invalid"),
    Case("complex number refused", [S, PLUS, R, 2, 1, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number refused", [S, PLUS, R, 2, 1, "1ᴇ70", 1], shows=SIZE, kind="invalid"),
    Case("tiny B refused", [S, PLUS, R, 2, "1ᴇ⁻70", 1, 1], shows=SIZE, kind="invalid"),
    Case("run again", [S, PLUS, G, 1, 2, 0, 0, "AGAIN", T, FACTORED, G, 1, 2, 0, 0, "MAIN MENU"],
         {"PERIOD=": [180, 90]}),
]
