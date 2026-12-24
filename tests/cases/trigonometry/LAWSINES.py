"""Law of Sines. Expected values come from known triangles or the law of sines in Python."""
from math import asin, degrees, radians, sin, sqrt

from ti.harness import Case

LABELS = ("ANGLE A=", "ANGLE B=", "ANGLE C=", "SIDE A=", "SIDE B=", "SIDE C=", "AREA=", "PERIMETER=")


def triangle(a, b, side_a):
    """Every result from angles a and b and the side across from a."""
    c = 180 - a - b
    k = side_a / sin(radians(a))
    p, q, r = (k * sin(radians(t)) for t in (a, b, c))
    return dict(zip(LABELS, (a, b, c, p, q, r, p * q * sin(radians(c)) / 2, p + q + r)))


def two(first, second):
    return {label: [first[label], second[label]] for label in LABELS}


B1 = degrees(asin(10 * sin(radians(30)) / 6))
B2 = degrees(asin(9 * sin(radians(40)) / 7))
SHORT = ["NO SOLUTION", "SIDE A IS TOO"]
POSITIVE = ["ALL INPUTS MUST", "BE POSITIVE"]
SUM = ["ANGLES MUST ADD", "TO LESS THAN 180"]
CASES = [
    Case("AAS 30-60-90", ["AAS", 30, 60, 5], {"ANGLE A=": 30, "ANGLE B=": 60, "ANGLE C=": 90, "SIDE A=": 5,
         "SIDE B=": 5 * sqrt(3), "SIDE C=": 10, "AREA=": 12.5 * sqrt(3), "PERIMETER=": 15 + 5 * sqrt(3)},
         ["1 TRIANGLE"]),
    Case("AAS general", ["AAS", 48, 71.5, 12.3], triangle(48, 71.5, 12.3)),
    Case("AAS obtuse", ["AAS", 20, 130, 4], triangle(20, 130, 4)),
    Case("ASA 45-45-90", ["ASA", 45, 45, 10], {"ANGLE C=": 90, "SIDE A=": 5 * sqrt(2), "SIDE B=": 5 * sqrt(2),
         "SIDE C=": 10, "AREA=": 25, "PERIMETER=": 10 + 10 * sqrt(2)}),
    Case("ASA general", ["ASA", 35, 62, 8], triangle(35, 62, 8 * sin(radians(35)) / sin(radians(83)))),
    Case("SSA two triangles", ["SSA", 30, 6, 10], two(triangle(30, B1, 6), triangle(30, 180 - B1, 6)),
         ["2 TRIANGLES: 1ST", "2ND TRIANGLE"], ["1 TRIANGLE"]),
    Case("SSA two more triangles", ["SSA", 40, 7, 9], two(triangle(40, B2, 7), triangle(40, 180 - B2, 7))),
    Case("SSA one triangle, long side A", ["SSA", 40, 12, 9],
         triangle(40, degrees(asin(9 * sin(radians(40)) / 12)), 12), ["1 TRIANGLE"], ["2ND"]),
    Case("SSA obtuse angle", ["SSA", 120, 7, 5], {"ANGLE A=": 120, "SIDE C=": 3, "AREA=": 7.5 * sqrt(3) / 2,
         "PERIMETER=": 15}, ["1 TRIANGLE"], ["2ND"]),
    Case("SSA right angle", ["SSA", 90, 5, 4], {"SIDE C=": 3, "AREA=": 6}, ["1 TRIANGLE"]),
    Case("SSA side just reaches", ["SSA", 30, 5, 10], {"ANGLE B=": 90, "ANGLE C=": 60, "SIDE C=": 5 * sqrt(3)},
         ["1 TRIANGLE"], ["2ND"], kind="edge"),
    Case("SSA just reaches with a radical", ["SSA", 60, "√(3)", 2], {"ANGLE B=": 90, "ANGLE C=": 30, "SIDE C=": 1},
         ["1 TRIANGLE"], ["2ND"], kind="edge"),
    Case("SSA equal sides", ["SSA", 50, 8, 8], triangle(50, 50, 8), ["1 TRIANGLE"], ["2ND"], kind="edge"),
    Case("SSA side too short", ["SSA", 30, 4, 10], shows=SHORT, kind="edge"),
    Case("SSA obtuse with equal sides", ["SSA", 120, 5, 5], shows=SHORT, kind="edge"),
    Case("SSA obtuse with short side A", ["SSA", 120, 4, 4.2], shows=SHORT, kind="edge"),
    Case("SSA right with equal sides", ["SSA", 90, 5, 5], shows=SHORT, kind="edge"),
    Case("AAS angles add to 180", ["AAS", 100, 80, 5], shows=SUM, kind="invalid"),
    Case("ASA angles over 180", ["ASA", 120, 90, 5], shows=SUM, kind="invalid"),
    Case("SSA angle 180", ["SSA", 180, 5, 4], shows=SUM, kind="invalid"),
    Case("AAS negative side", ["AAS", 30, 60, -5], shows=POSITIVE, kind="invalid"),
    Case("ASA zero side", ["ASA", 30, 60, 0], shows=POSITIVE, kind="invalid"),
    Case("SSA zero angle", ["SSA", 0, 5, 4], shows=POSITIVE, kind="invalid"),
    Case("SSA complex side", ["SSA", 30, "5𝑖", 4], shows=POSITIVE, kind="invalid"),
    Case("AAS complex side", ["AAS", 30, 60, "5𝑖"], shows=POSITIVE, kind="invalid"),
    Case("huge side", ["AAS", 30, 60, "1ᴇ80"], shows=POSITIVE, kind="invalid"),
    Case("run again", ["SSA", 30, 4, 10, "AGAIN", "AAS", 30, 60, 5, "MAIN MENU"], {"SIDE C=": 10}, SHORT),
]
