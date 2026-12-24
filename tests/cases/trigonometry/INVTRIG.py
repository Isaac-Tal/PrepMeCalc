"""Inverse Trigonometry. Expected values come from the special-angle table or Python's math module."""
from math import acos, asin, atan, degrees, pi

from ti.harness import Case


def answer(principal, *all_angles):
    out = {"DEGREES=": principal, "RADIANS=": principal * pi / 180}
    for i, angle in enumerate(all_angles, 1):
        out[f"ANGLE {i}="] = angle
        out[f"ANGLE {i}/π="] = angle / 180
    return out


INSIDE = ["NO SOLUTION", "FROM -1 TO 1"]
OUTSIDE = ["NO SOLUTION", "-1 OR LESS, OR"]
CASES = [
    Case("sin 1/2", ["SIN", "1/2"], {**answer(30, 30, 150), "ANGLE 1/π=": "1/6", "ANGLE 2/π=": "5/6"},
         ["INVERSE SIN", "ADD 360N FOR ALL"]),
    Case("negative sine", ["SIN", "-√(3)/2"], {**answer(-60, 240, 300), "ANGLE 1/π=": "4/3", "ANGLE 2/π=": "5/3"}),
    Case("cos -√2/2", ["COS", "-√(2)/2"], {**answer(135, 135, 225), "ANGLE 1/π=": "3/4", "ANGLE 2/π=": "5/4"},
         ["INVERSE COS"]),
    Case("tan 1", ["TAN", 1], {**answer(45, 45, 225), "ANGLE 2/π=": "5/4"}, ["INVERSE TAN"]),
    Case("negative tangent", ["TAN", "-√(3)"], answer(-60, 120, 300)),
    Case("csc 2", ["CSC", 2], answer(30, 30, 150), ["INVERSE CSC"]),
    Case("sec -2", ["SEC", -2], answer(120, 120, 240), ["INVERSE SEC"]),
    Case("cot -1", ["COT", -1], answer(135, 135, 315), ["INVERSE COT"]),
    Case("ordinary sine", ["SIN", 0.3], answer(degrees(asin(0.3)), degrees(asin(0.3)), 180 - degrees(asin(0.3)))),
    Case("ordinary cosine", ["COS", 0.85], answer(degrees(acos(0.85)), degrees(acos(0.85)), 360 - degrees(acos(0.85)))),
    Case("ordinary tangent", ["TAN", 2.4], answer(degrees(atan(2.4)), degrees(atan(2.4)), 180 + degrees(atan(2.4)))),
    Case("sin 1 has one angle", ["SIN", 1], answer(90, 90), hides=["ANGLE 2"], kind="edge"),
    Case("sin -1 has one angle", ["SIN", -1], answer(-90, 270), hides=["ANGLE 2"], kind="edge"),
    Case("cos 1 has one angle", ["COS", 1], answer(0, 0), hides=["ANGLE 2"], kind="edge"),
    Case("sec -1 has one angle", ["SEC", -1], answer(180, 180), hides=["ANGLE 2"], kind="edge"),
    Case("sin 0", ["SIN", 0], answer(0, 0, 180), kind="edge"),
    Case("cos 0", ["COS", 0], answer(90, 90, 270), kind="edge"),
    Case("tan 0", ["TAN", 0], answer(0, 0, 180), kind="edge"),
    Case("cot 0", ["COT", 0], answer(90, 90, 270), kind="edge"),
    Case("rounding just above 1", ["SIN", "1.0000000000001"], answer(90, 90), kind="edge"),
    Case("rounding just inside 1", ["CSC", ".9999999999999"], answer(90, 90), kind="edge"),
    Case("sine above 1", ["SIN", 1.5], shows=INSIDE, kind="invalid"),
    Case("cosine below -1", ["COS", -1.001], shows=INSIDE, kind="invalid"),
    Case("cosecant 0", ["CSC", 0], shows=OUTSIDE, kind="invalid"),
    Case("secant inside -1 to 1", ["SEC", -0.5], shows=OUTSIDE, kind="invalid"),
    Case("complex value refused", ["TAN", "𝑖"], shows=["USE A REAL", "NUMBER"], kind="invalid"),
    Case("run again", ["SIN", 0.5, "AGAIN", "COS", 0.5, "MAIN MENU"], {"DEGREES=": [30, 60]}),
]
