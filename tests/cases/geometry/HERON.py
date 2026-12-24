"""Heron's Formula. Expected areas are from known triangles or from Python."""
from math import sqrt

from ti.harness import Case


def result(a, b, c, text=None):
    s = (a + b + c) / 2
    k = sqrt(s * (s - a) * (s - b) * (s - c))
    out = {"SEMIPERIMETER=": s, "PERIMETER=": 2 * s, "AREA=": k, "HEIGHT TO A=": 2 * k / a, "HEIGHT TO B=": 2 * k / b,
           "HEIGHT TO C=": 2 * k / c}
    return {**out, "EXACT AREA=": text} if text else out


CASES = [
    Case("13-14-15", [13, 14, 15], {"SEMIPERIMETER=": 21, "AREA=": 84, "HEIGHT TO B=": 12}, hides=["EXACT"]),
    Case("whole number times a radical", [5, 6, 7], result(5, 6, 7, "6√(6)")),
    Case("denominator 4", [1, 1, 1], result(1, 1, 1, "√(3)/4")),
    Case("number, radical and denominator", [2, 3, 4], result(2, 3, 4, "3√(15)/4")),
    Case("another denominator 4", [2, 2, 3], result(2, 2, 3, "3√(7)/4")),
    Case("radical alone", [2, 2, 2], result(2, 2, 2, "√(3)")),
    Case("decimal sides", [2.5, 3.5, 4.2], result(2.5, 3.5, 4.2), hides=["EXACT"]),
    Case("larger prime factors", [19, 21, 23], result(19, 21, 23, "105√(51)/4")),
    Case("too large for the exact form", [100, 101, 102], result(100, 101, 102), hides=["EXACT"], kind="edge"),
    Case("very thin", [1000, 1000, 1], result(1000, 1000, 1), kind="edge"),
    Case("flat triangle", [1, 2, 3], shows=["NOT A TRIANGLE:"], kind="edge"),
    Case("flat triangle with thirds", ["1/3", "2/3", 1], shows=["NOT A TRIANGLE:"], kind="edge"),
    Case("impossible sides", [1, 2, 10], shows=["NOT A TRIANGLE:"], kind="invalid"),
    Case("zero side", [0, 2, 2], shows=["SIZES MUST BE"], kind="invalid"),
    Case("negative side", [3, -4, 5], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex side", [3, "4𝑖", 5], shows=["SIZES MUST BE"], kind="invalid"),
    Case("again, then leave", [3, 4, 5, "AGAIN", 6, 8, 10, "MAIN MENU"], {"AREA=": [6, 24]}),
]
