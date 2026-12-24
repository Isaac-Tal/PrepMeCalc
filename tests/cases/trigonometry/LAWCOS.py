"""Law of Cosines. Expected values come from known triangles or Python's law of cosines and Heron's formula."""
from math import acos, cos, degrees, radians, sqrt

from ti.harness import Case


def sides(a, b, c):
    """Every result from three sides."""
    s = (a + b + c) / 2
    angle = lambda x, y, z: degrees(acos((y * y + z * z - x * x) / (2 * y * z)))
    return {"SIDE A=": a, "SIDE B=": b, "SIDE C=": c, "ANGLE A=": angle(a, b, c), "ANGLE B=": angle(b, a, c),
            "ANGLE C=": angle(c, a, b), "AREA=": sqrt(s * (s - a) * (s - b) * (s - c)), "PERIMETER=": a + b + c}


def third(a, b, c):
    return sqrt(a * a + b * b - 2 * a * b * cos(radians(c)))


NONE = ["NO SOLUTION", "THE LONGEST SIDE"]
POSITIVE = ["ALL INPUTS MUST", "BE POSITIVE"]
CASES = [
    Case("SSS 3-4-5", ["SSS", 3, 4, 5], {**sides(3, 4, 5), "ANGLE C=": 90, "AREA=": 6}),
    Case("SSS 5-7-8 has a 60 degree angle", ["SSS", 5, 7, 8], {**sides(5, 7, 8), "ANGLE B=": 60}),
    Case("SSS obtuse at C", ["SSS", 3, 5, 7], {**sides(3, 5, 7), "ANGLE C=": 120}),
    Case("SSS obtuse at A", ["SSS", 7, 5, 3], {**sides(7, 5, 3), "ANGLE A=": 120}),
    Case("SSS obtuse at B", ["SSS", 5, 7, 3], {**sides(5, 7, 3), "ANGLE B=": 120}),
    Case("SSS decimals", ["SSS", 6.2, 9.1, 11.7], sides(6.2, 9.1, 11.7)),
    Case("SAS 60 degrees", ["SAS", 5, 8, 60], {**sides(5, 8, 7), "ANGLE C=": 60}),
    Case("SAS right angle", ["SAS", 5, 12, 90], {**sides(5, 12, 13), "ANGLE C=": 90, "AREA=": 30}),
    Case("SAS obtuse at C", ["SAS", 3, 5, 120], {**sides(3, 5, 7), "ANGLE C=": 120}),
    Case("SAS obtuse at A", ["SAS", 10, 4, 25], {**sides(10, 4, third(10, 4, 25)), "ANGLE C=": 25}),
    Case("SAS obtuse at B", ["SAS", 4, 10, 25], {**sides(4, 10, third(4, 10, 25)), "ANGLE C=": 25}),
    Case("SSS equilateral", ["SSS", 2, 2, 2], {"ANGLE A=": 60, "ANGLE B=": 60, "ANGLE C=": 60, "AREA=": sqrt(3)},
         kind="edge"),
    Case("SAS very thin", ["SAS", 1, 1, 0.0001], {"SIDE C=": radians(0.0001), "ANGLE A=": 89.99995,
         "ANGLE B=": 89.99995}, kind="edge"),
    Case("SSS flat", ["SSS", 1, 2, 3], shows=NONE, kind="edge"),
    Case("SSS flat with fractions", ["SSS", "1/3", "1/3", "2/3"], shows=NONE, kind="edge"),
    Case("SSS impossible", ["SSS", 2, 9, 3], shows=NONE, kind="invalid"),
    Case("SAS angle 180", ["SAS", 2, 9, 180], shows=["ANGLE C MUST BE", "LESS THAN 180"], kind="invalid"),
    Case("SAS zero side", ["SAS", 0, 9, 50], shows=POSITIVE, kind="invalid"),
    Case("SSS negative side", ["SSS", 3, -4, 5], shows=POSITIVE, kind="invalid"),
    Case("SAS complex side", ["SAS", 3, "4𝑖", 50], shows=POSITIVE, kind="invalid"),
    Case("SSS complex side", ["SSS", 3, "4𝑖", 5], shows=POSITIVE, kind="invalid"),
    Case("SSS huge side", ["SSS", "1ᴇ60", "1ᴇ60", "1ᴇ60"], shows=POSITIVE, kind="invalid"),
    Case("run again", ["SSS", 3, 4, 5, "AGAIN", "SAS", 5, 12, 90, "MAIN MENU"], {"SIDE C=": [5, 13]}),
]
