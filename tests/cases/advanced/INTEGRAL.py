"""Numerical Integration. Expected values come from antiderivatives worked out by hand."""
from math import atan, e, log, pi

from ti.harness import Case

L, AV = "ABOUT=", "ROUGH ESTIMATE="

CASES = [
    Case("square", ["X²", 0, 3], {L: [9, 3]}),
    Case("cubic crossing zero", ["X^3-X", -1, 2], {L: [2.25, 0.75]}),
    Case("sine", ["sin(Xʳ)", 0, "π"], {L: [2, 2 / pi]}),
    Case("exponential", ["𝑒^(X)", 0, 1], {L: [e - 1, e - 1]}),
    Case("reciprocal", ["1/X", 1, 5], {L: [log(5), log(5) / 4]}),
    Case("arctangent", ["1/(1+X²)", -4, 4], {L: [2 * atan(4), atan(4) / 4]}),
    Case("limits reversed", ["X²", 3, 0], {L: [-9, 3]}, kind="edge"),
    Case("cancels to 0", ["X^3", -2, 2], {L: [0, 0]}, kind="edge"),
    Case("zero function", ["0", 1, 2], {L: [0, 0]}, kind="edge"),
    Case("same limits", ["1/X", 0, 0], {"INTEGRAL=": 0}, kind="edge"),
    Case("infinite area", ["1/X", 0, 1], shows=["DID NOT SETTLE:"], hides=["AVERAGE"], kind="edge"),
    Case("infinite areas that cancel", ["1/X", -1, 1], shows=["DID NOT SETTLE:"], hides=["AVERAGE"], kind="edge"),
    Case("gap at a whole number", ["1/(X-1)²", 0, 4], shows=["DID NOT SETTLE:"], kind="edge"),
    Case("slow but finite is only a rough estimate", ["1/√(X)", 0, 1], {AV: 2}, ["DID NOT SETTLE:"], tol=0.02,
         kind="edge"),
    Case("complex refused", ["X", "𝑖", 1], shows=["REAL NUMBERS"], kind="invalid"),
    Case("huge limit", ["X", 0, "1ᴇ50"], shows=["UNDER 1ᴇ9"], kind="invalid"),
    Case("run again", ["2X", 0, 1, "AGAIN", "2X", 0, 2, "MAIN MENU"], {L: [1, 1, 4, 2]}),
]
