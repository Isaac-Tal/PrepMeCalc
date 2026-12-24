"""Angle Solver. Complements total 90; supplements and the angles of a triangle total 180."""
from ti.harness import Case


def result(a, b, c):
    return {"ANGLE A=": a, "ANGLE B=": b, "ANGLE C=": c, "AT A=": 180 - a, "AT B=": 180 - b, "AT C=": 180 - c}


CASES = [
    Case("complement", ["COMPLEMENTARY", 35], {"COMPLEMENT=": 55}),
    Case("supplement", ["SUPPLEMENTARY", 112.5], {"SUPPLEMENT=": 67.5}),
    Case("acute triangle", ["TRIANGLE", 50, 60], result(50, 60, 70), ["ACUTE TRIANGLE"]),
    Case("obtuse triangle", ["TRIANGLE", 20, 40], result(20, 40, 120), ["OBTUSE TRIANGLE"]),
    Case("isosceles from the top angle", ["ISOSC: TOP", 40], result(40, 70, 70), ["ACUTE TRIANGLE"]),
    Case("isosceles from a base angle", ["ISOSC: BASE", 25], result(130, 25, 25), ["OBTUSE TRIANGLE"]),
    Case("ratio 2:3:4", ["RATIO A:B:C", 2, 3, 4], result(40, 60, 80), ["ACUTE TRIANGLE"]),
    Case("ratio of a right triangle", ["RATIO A:B:C", 1, 2, 3], result(30, 60, 90), ["RIGHT TRIANGLE"]),
    Case("right angle after rounding", ["RATIO A:B:C", "1/3", "2/3", 1], result(30, 60, 90), ["RIGHT TRIANGLE"],
         ["ACUTE", "OBTUSE"], kind="edge"),
    Case("tiny complement", ["COMPLEMENTARY", 89.999], {"COMPLEMENT=": 0.001}, kind="edge"),
    Case("complement of 90", ["COMPLEMENTARY", 90], shows=["AND BELOW 90"], kind="invalid"),
    Case("supplement of 200", ["SUPPLEMENTARY", 200], shows=["BELOW 180"], kind="invalid"),
    Case("negative angle", ["COMPLEMENTARY", -5], shows=["ANGLES MUST BE"], kind="invalid"),
    Case("complex angle", ["SUPPLEMENTARY", "3𝑖"], shows=["ANGLES MUST BE"], kind="invalid"),
    Case("triangle angles too large", ["TRIANGLE", 100, 80], shows=["BELOW 180"], kind="invalid"),
    Case("complex triangle angle", ["TRIANGLE", "10+𝑖", 80], shows=["ANGLES MUST BE"], kind="invalid"),
    Case("top angle of 180", ["ISOSC: TOP", 180], shows=["BELOW 180"], kind="invalid"),
    Case("base angle of 90", ["ISOSC: BASE", 90], shows=["AND BELOW 90"], kind="invalid"),
    Case("zero in the ratio", ["RATIO A:B:C", 0, 1, 2], shows=["PARTS MUST BE"], kind="invalid"),
    Case("complex ratio", ["RATIO A:B:C", 1, "𝑖", 2], shows=["PARTS MUST BE"], kind="invalid"),
    Case("again, then leave", ["COMPLEMENTARY", 1, "AGAIN", "MAIN MENU"], {"COMPLEMENT=": 89}),
]
