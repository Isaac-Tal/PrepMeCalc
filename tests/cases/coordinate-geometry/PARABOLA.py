"""Parabola Toolkit. Expected values were worked out by hand or with the formulas shown, not copied from the program."""
from math import sqrt

from ti.harness import Case

CASES = [
    Case("standard form", ["Y=AX²+BX+C", 1, -4, 3], {"VERTEX X=": 2, "VERTEX Y=": -1, "AXIS X=": 2, "FOCUS X=": 2,
         "FOCUS Y=": -0.75, "DIRECTRIX Y=": -1.25, "Y-INTERCEPT=": 3, "X-INTERCEPTS=": 1, "H=": 2, "K=": -1},
         ["OPENS UP", "Y=A(X-H)²+K"], ["OPENS DOWN"]),
    Case("opens down", ["Y=AX²+BX+C", -2, 4, 6], {"VERTEX X=": 1, "VERTEX Y=": 8, "FOCUS Y=": 7.875, "DIRECTRIX Y=": 8.125,
         "Y-INTERCEPT=": 6, "X-INTERCEPTS=": -1}, ["OPENS DOWN", "3"]),
    Case("irrational intercepts", ["Y=AX²+BX+C", 1, 2, -4], {"VERTEX Y=": -5, "X-INTERCEPTS=": -1 - sqrt(5)}, ["1.236067977"]),
    Case("vertex form", ["Y=A(X-H)²+K", 0.5, -3, -2], {"VERTEX X=": -3, "FOCUS Y=": -1.5, "DIRECTRIX Y=": -2.5, "Y-INTERCEPT=": 2.5,
         "X-INTERCEPTS=": -5, "A=": 0.5, "B=": 3, "C=": 2.5}, ["Y=AX²+BX+C", "-1"]),
    Case("vertex and point", ["VERTEX+POINT", 1, 5, 3, -3], {"A=": -2, "B=": 4, "C=": 3, "FOCUS Y=": 4.875,
         "X-INTERCEPTS=": 1 - sqrt(2.5)}, ["OPENS DOWN"]),
    Case("no X-intercepts", ["Y=AX²+BX+C", 1, 0, 4], {"VERTEX Y=": 4, "FOCUS Y=": 4.25, "DIRECTRIX Y=": 3.75}, ["NO X-INTERCEPTS"]),
    Case("vertex on the X-axis", ["Y=AX²+BX+C", 1, -6, 9], {"VERTEX Y=": 0, "X-INTERCEPT=": 3}, hides=["INTERCEPTS"], kind="edge"),
    Case("vertex on the X-axis with thirds", ["Y=AX²+BX+C", "1/3", "2/3", "1/3"], {"VERTEX Y=": 0, "X-INTERCEPT=": -1}, kind="edge"),
    Case("focus at the origin", ["Y=AX²+BX+C", 3, 0, "-1/12"], {"FOCUS Y=": 0, "DIRECTRIX Y=": -1 / 6}, kind="edge"),
    Case("directrix on the X-axis", ["Y=A(X-H)²+K", "3/7", 0, "7/12"], {"DIRECTRIX Y=": 0, "FOCUS Y=": 7 / 6}, kind="edge"),
    Case("goes through the origin", ["Y=A(X-H)²+K", 1, "1/3", "-1/9"], {"Y-INTERCEPT=": 0, "X-INTERCEPTS=": 0}, kind="edge"),
    Case("intercepts of very different size", ["Y=AX²+BX+C", 1, 1e8, 1], {"X-INTERCEPTS=": -99999999.99999999}, ["-1E-8"],
         kind="edge"),
    Case("not a parabola", ["Y=AX²+BX+C", 0, 1, 1], shows=["NOT A PARABOLA", "A CAN'T BE 0"], kind="invalid"),
    Case("not a parabola in vertex form", ["Y=A(X-H)²+K", 0, 1, 1], shows=["NOT A PARABOLA"], kind="invalid"),
    Case("point beside the vertex", ["VERTEX+POINT", 1, 2, 5, 2], shows=["POINT CAN'T HAVE"], kind="invalid"),
    Case("point above the vertex", ["VERTEX+POINT", 1, 2, 1, 6], shows=["POINT CAN'T HAVE"], kind="invalid"),
    Case("complex number refused", ["Y=A(X-H)²+K", 1, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number refused", ["Y=AX²+BX+C", 1, "1ᴇ50", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny number refused", ["VERTEX+POINT", 0, 0, "1ᴇ⁻50", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", ["Y=AX²+BX+C", 1, 0, 0, "AGAIN", "Y=AX²+BX+C", 1, 0, 1, "MAIN MENU"], {"VERTEX Y=": [0, 1]}),
]
