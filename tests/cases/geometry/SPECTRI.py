"""Special Right Triangles. Sides are 1, 1, √2 and 1, √3, 2 times the shortest side."""
from math import sqrt

from ti.harness import Case

R2, R3 = sqrt(2), sqrt(3)


def half_square(a):
    return {"EACH LEG=": a, "AREA=": a * a / 2, "PERIMETER=": a * (2 + R2)}


def half_equilateral(a):
    return {"SHORT LEG=": a, "LONG LEG=": a * R3, "AREA=": a * a * R3 / 2, "PERIMETER=": a * (3 + R3)}


CASES = [
    Case("45-45-90 leg 5", ["45-45-90 LEG", 5], {**half_square(5), "HYPOTENUSE=": 5 * R2, "LEG=": 5,
         "HYP=√(2) TIMES": 5}, ["EXACT VALUES"]),
    Case("45-45-90 hypotenuse 10", ["45-45-90 HYP", 10], {**half_square(10 / R2), "HYPOTENUSE=": 10,
         "LEG=√(2) TIMES": 5, "HYP=": 10}),
    Case("45-45-90 hypotenuse 7√2", ["45-45-90 HYP", "7√(2)"], {**half_square(7), "HYPOTENUSE=": 7 * R2, "LEG=": 7,
         "HYP=√(2) TIMES": 7}),
    Case("30-60-90 short leg", ["30-60-90 SHORT", 4], {**half_equilateral(4), "HYPOTENUSE=": 8, "SHORT=": 4,
         "LONG=√(3) TIMES": 4, "HYP=": 8}),
    Case("30-60-90 long leg", ["30-60-90 LONG", 5], {**half_equilateral(5 / R3), "HYPOTENUSE=": 10 / R3,
         "SHORT=√(3) TIMES": "5/3", "LONG=": 5, "HYP=√(3) TIMES": "10/3"}),
    Case("30-60-90 hypotenuse", ["30-60-90 HYP", 9], {**half_equilateral(4.5), "HYPOTENUSE=": 9, "SHORT=": "9/2",
         "LONG=√(3) TIMES": "9/2", "HYP=": 9}),
    Case("30-60-90 long leg 6√3", ["30-60-90 LONG", "6√(3)"], {**half_equilateral(6), "SHORT=": 6,
         "LONG=√(3) TIMES": 6, "HYP=": 12}),
    Case("side that is neither kind", ["30-60-90 HYP", "√(7)"], {**half_equilateral(sqrt(7) / 2),
         "HYPOTENUSE=": sqrt(7)}, hides=["EXACT"], kind="edge"),
    Case("very large side", ["45-45-90 LEG", "1ᴇ20"], half_square(1e20), hides=["EXACT"], kind="edge"),
    Case("zero", ["45-45-90 LEG", 0], shows=["SIZES MUST BE"], kind="invalid"),
    Case("negative", ["30-60-90 HYP", -2], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex", ["30-60-90 SHORT", "1+𝑖"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("again, then leave", ["30-60-90 SHORT", 1, "AGAIN", "MAIN MENU"], {"HYPOTENUSE=": 2}),
]
