"""Triangle Solver. Expected values are built from coordinates or known triangles, not from the program."""
from math import acos, asin, degrees, hypot, radians, sin, sqrt

from ti.harness import Case


def result(a, b, c):
    """Everything about the triangle with these sides, from the law of cosines and Heron's formula."""
    s = (a + b + c) / 2
    angle = lambda x, y, z: degrees(acos((y * y + z * z - x * x) / (2 * y * z)))
    return {"SIDE A=": a, "SIDE B=": b, "SIDE C=": c, "ANGLE A=": angle(a, b, c), "ANGLE B=": angle(b, a, c),
            "ANGLE C=": angle(c, a, b), "AREA=": sqrt(s * (s - a) * (s - b) * (s - c)), "PERIMETER=": 2 * s}


def both(one, two):
    return {k: [one[k], two[k]] for k in one}


# SSA with a=6, b=8, A=40: angle B is 58.99 or 121.01 degrees.
B1 = degrees(asin(8 * sin(radians(40)) / 6))
C1, C2 = (6 * sin(radians(140 - b)) / sin(radians(40)) for b in (B1, 180 - B1))

CASES = [
    Case("SSS 3-4-5", ["3 SIDES (SSS)", 3, 4, 5], result(3, 4, 5)),
    Case("SSS obtuse", ["3 SIDES (SSS)", 7, 5, 11], result(7, 5, 11)),
    Case("SSS equilateral", ["3 SIDES (SSS)", 2, 2, 2], {"ANGLE A=": 60, "ANGLE B=": 60, "ANGLE C=": 60,
         "AREA=": sqrt(3)}),
    Case("SAS 5, 8, 60 degrees gives 7", ["SAS", 5, 8, 60], result(5, 8, 7)),
    Case("SAS with angle A obtuse", ["SAS", 12, 5, 20],
         result(12, 5, hypot(5 - 12 * (1 - 2 * sin(radians(10)) ** 2), 12 * sin(radians(20))))),
    Case("ASA", ["ASA", 10, 45, 60], {"ANGLE C=": 75, "SIDE A=": 10 * sin(radians(45)) / sin(radians(75)),
         "SIDE B=": 10 * sin(radians(60)) / sin(radians(75)),
         "AREA=": 50 * sin(radians(45)) * sin(radians(60)) / sin(radians(75))}),
    Case("AAS 30-60-90", ["AAS", 5, 30, 60], result(5, 5 * sqrt(3), 10)),
    Case("SSA with two triangles", ["SSA", 6, 8, 40], both(result(6, 8, C1), result(6, 8, C2)),
         ["SOLUTION 1 OF 2", "SOLUTION 2 OF 2"]),
    Case("SSA with one triangle", ["SSA", 10, 6, 30], result(10, 6, 6 * sqrt(3) / 2 + sqrt(100 - 9)),
         hides=["SOLUTION"]),
    Case("SSA obtuse", ["SSA", 7, 5, 120], result(7, 5, 3)),
    Case("SSA right triangle", ["SSA", 5, 10, 30], result(5, 10, 5 * sqrt(3)), hides=["SOLUTION"], kind="edge"),
    Case("SSA right triangle with a rounded side", ["SSA", "√(3)", 2, 60], {"SIDE C=": 1, "ANGLE B=": 90,
         "ANGLE C=": 30}, hides=["SOLUTION"], kind="edge"),
    Case("SSA equal sides", ["SSA", 6, 6, 50], {"ANGLE B=": 50, "ANGLE C=": 80,
         "SIDE C=": 6 * sin(radians(80)) / sin(radians(50))}, hides=["SOLUTION"], kind="edge"),
    Case("SSA too short", ["SSA", 4, 10, 30], shows=["NO SOLUTION"], kind="edge"),
    Case("SSA obtuse without a triangle", ["SSA", 5, 7, 120], shows=["NO SOLUTION"], kind="edge"),
    Case("SSA right angle across from an equal side", ["SSA", 5, 5, 90], shows=["NO SOLUTION"], kind="edge"),
    Case("thin triangle", ["3 SIDES (SSS)", 100000, 100000, 1], {"ANGLE C=": degrees(2 * asin(1 / 200000)),
         "AREA=": 0.5 * sqrt(1e10 - 0.25)}, kind="edge", tol=1e-7),
    Case("SAS with equal sides", ["SAS", 9, 9, 90], result(9, 9, 9 * sqrt(2)), kind="edge"),
    Case("flat triangle", ["3 SIDES (SSS)", 1, 2, 3], shows=["NO SOLUTION"], kind="invalid"),
    Case("impossible sides", ["3 SIDES (SSS)", 1, 2, 9], shows=["NO SOLUTION"], kind="invalid"),
    Case("angles over 180", ["ASA", 5, 100, 80], shows=["ANGLES MUST BE"], kind="invalid"),
    Case("AAS angles over 180", ["AAS", 5, 100, 90], shows=["ANGLES MUST BE"], kind="invalid"),
    Case("angle of 180", ["SAS", 5, 5, 180], shows=["ANGLES MUST BE"], kind="invalid"),
    Case("SSA angle just under 180 is not confused by unused angles", ["SSA", 5, 3, 179.5],
         {"ANGLE A=": 179.5, "ANGLE B=": degrees(asin(0.6 * sin(radians(0.5))))}, kind="edge"),
    Case("negative side", ["3 SIDES (SSS)", -3, 4, 5], shows=["SIZES MUST BE"], kind="invalid"),
    Case("zero angle", ["SSA", 3, 4, 0], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex side", ["SAS", "3𝑖", 4, 60], shows=["SIZES MUST BE"], kind="invalid"),
    Case("again, then leave", ["AAS", 1, 45, 45, "AGAIN", "MAIN MENU"], {"SIDE C=": sqrt(2)}),
]
