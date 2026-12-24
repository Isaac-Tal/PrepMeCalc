"""Arc & Sector Solver. Arc = radius x angle and area = radius² x angle / 2, with the angle in radians."""
from math import pi, sqrt

from ti.harness import Case


def result(r, t):
    return {"RADIUS=": r, "ANGLE (DEG)=": t * 180 / pi, "ANGLE (RAD)=": t, "ARC LENGTH=": r * t,
            "SECTOR AREA=": r * r * t / 2}


CASES = [
    Case("radius and degrees", ["RADIUS+ANGLE", "DEGREES", 6, 60],
         {**result(6, pi / 3), "ARC=π TIMES": 2, "AREA=π TIMES": 6}, ["EXACT VALUES"]),
    Case("radius and radians", ["RADIUS+ANGLE", "RADIANS", 5, 1.2], result(5, 1.2), hides=["EXACT"]),
    Case("radians typed with π", ["RADIUS+ANGLE", "RADIANS", 4, "3π/4"],
         {**result(4, 3 * pi / 4), "ARC=π TIMES": 3, "AREA=π TIMES": 6}),
    Case("exact fractions", ["RADIUS+ANGLE", "DEGREES", 5, 50],
         {**result(5, 5 * pi / 18), "ARC=π TIMES": "25/18", "AREA=π TIMES": "125/36"}),
    Case("radius and arc", ["RADIUS+ARC", 9, "3π"], {**result(9, pi / 3), "ARC=π TIMES": 3, "AREA=π TIMES": "27/2"}),
    Case("radius and area", ["RADIUS+AREA", 10, 75], result(10, 1.5)),
    Case("angle and arc", ["ANGLE+ARC", "DEGREES", 10, 45], result(40 / pi, pi / 4)),
    Case("angle in radians and arc", ["ANGLE+ARC", "RADIANS", 10, 2], result(5, 2)),
    Case("angle and area", ["ANGLE+AREA", "DEGREES", "24π", 60],
         {**result(12, pi / 3), "ARC=π TIMES": 4, "AREA=π TIMES": 24}),
    Case("angle in radians and area", ["ANGLE+AREA", "RADIANS", 7, 0.5], result(sqrt(28), 0.5)),
    Case("arc and area", ["ARC+AREA", 6, 12], result(4, 1.5)),
    Case("full circle", ["RADIUS+ANGLE", "DEGREES", 3, 360],
         {**result(3, 2 * pi), "ARC=π TIMES": 6, "AREA=π TIMES": 9}, kind="edge"),
    Case("full circle from the arc", ["RADIUS+ARC", 3, "6π"], {**result(3, 2 * pi), "ARC=π TIMES": 6,
         "AREA=π TIMES": 9}, kind="edge"),
    Case("only the area is a multiple of π", ["RADIUS+AREA", "√(2)", "π/4"],
         {**result(sqrt(2), pi / 4), "AREA=π TIMES": "1/4"}, hides=["ARC=π"], kind="edge"),
    Case("arc too long", ["RADIUS+ARC", 1, 7], shows=["NOT POSSIBLE:"], hides=["ANGLE (DEG)="], kind="invalid"),
    Case("angle over 360", ["RADIUS+ANGLE", "DEGREES", 1, 361], shows=["NOT POSSIBLE:"], kind="invalid"),
    Case("area too large", ["RADIUS+AREA", 1, 4], shows=["NOT POSSIBLE:"], kind="invalid"),
    Case("negative radius", ["RADIUS+ANGLE", "DEGREES", -1, 60], shows=["VALUES MUST BE"], kind="invalid"),
    Case("zero angle", ["ANGLE+ARC", "RADIANS", 3, 0], shows=["VALUES MUST BE"], kind="invalid"),
    Case("complex arc", ["ARC+AREA", "𝑖", 3], shows=["VALUES MUST BE"], kind="invalid"),
    Case("again, then leave", ["ARC+AREA", 6, 12, "AGAIN", "MAIN MENU"], {"RADIUS=": 4}),
]
