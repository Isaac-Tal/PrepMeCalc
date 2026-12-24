"""Coordinate Area. Expected values were worked out by hand or with the formulas shown, not copied from the program."""
from math import sqrt

from ti.harness import Case

CASES = [
    Case("right triangle", [3, 0, 0, 4, 0, 0, 3], {"AREA=": 6, "PERIMETER=": 12}),
    Case("triangle, clockwise", [3, 1, 1, 2, 5, 6, 2], {"AREA=": 9.5, "PERIMETER=": sqrt(17) + 5 + sqrt(26)}),
    Case("rectangle", [4, -1, -2, 4, -2, 4, 1, -1, 1], {"AREA=": 15, "PERIMETER=": 16}),
    Case("pentagon", [5, 0, 0, 4, 0, 5, 3, 2, 6, -1, 3], {"AREA=": 24,
         "PERIMETER=": 4 + 2 * sqrt(10) + 2 * sqrt(18)}),
    Case("L shape", [6, 0, 0, 4, 0, 4, 1, 1, 1, 1, 3, 0, 3], {"AREA=": 6, "PERIMETER=": 14}),
    Case("far from the origin", [3, 1000001, 1000001, 1000004, 1000001, 1000001, 1000005],
         {"AREA=": 6, "PERIMETER=": 12}),
    Case("twelve corners", [12, 1, 0, 2, 0, 2, 1, 3, 1, 3, 2, 2, 2, 2, 3, 1, 3, 1, 2, 0, 2, 0, 1, 1, 1],
         {"AREA=": 5, "PERIMETER=": 12}, kind="edge"),
    Case("three points on a line", [3, 0, 0, 1, 2, 3, 6], shows=["AREA IS 0"], hides=["AREA="], kind="edge"),
    Case("points on a line with thirds", [3, "1/3", "1/7", "2/3", "2/7", "4/3", "4/7"], shows=["AREA IS 0"], kind="edge"),
    Case("extra corner on a side", [4, 0, 0, 2, 0, 4, 0, 0, 3], {"AREA=": 6, "PERIMETER=": 12}, kind="edge"),
    Case("bow tie", [4, 0, 0, 4, 4, 4, 0, 0, 4], shows=["SIDES CROSS"], hides=["AREA="], kind="invalid"),
    Case("star", [5, 0, 3, 2, -3, -3, 1, 3, 1, -2, -3], shows=["SIDES CROSS"], hides=["AREA="], kind="invalid"),
    Case("last side crosses", [5, 0, 0, 4, 0, 4, 4, 2, -2, 0, 4], shows=["SIDES CROSS"], kind="invalid"),
    Case("too few corners", [2], shows=["ENTER A WHOLE"], kind="invalid"),
    Case("too many corners", [13], shows=["ENTER A WHOLE"], kind="invalid"),
    Case("fractional corner count", [3.5], shows=["ENTER A WHOLE"], kind="invalid"),
    Case("complex corner count", ["3𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex number refused", [3, 0, 0, "𝑖", 0, 1, 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number refused", [3, 0, 0, "1ᴇ20", 0, 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny number refused", [3, 0, 0, "1ᴇ⁻20", 0, 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [3, 0, 0, 2, 0, 0, 2, "AGAIN", 4, 0, 0, 3, 0, 3, 3, 0, 3, "MAIN MENU"], {"AREA=": [2, 9]}),
]
