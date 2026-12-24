"""Regular Polygon Solver. A polygon is N isosceles triangles meeting at the center."""
from math import cos, pi, sin, sqrt

from ti.harness import Case


def result(n, r):
    """All sizes from the circumradius r."""
    return {"SIDE=": 2 * r * sin(pi / n), "APOTHEM=": r * cos(pi / n), "RADIUS=": r,
            "PERIMETER=": 2 * n * r * sin(pi / n), "AREA=": n * r * r * sin(2 * pi / n) / 2}


CASES = [
    Case("hexagon side 6", [6, "SIDE", 6], {**result(6, 6), "√(3) TIMES": 54}, ["EXACT AREA="]),
    Case("square from apothem", [4, "APOTHEM", 5], {"SIDE=": 10, "RADIUS=": 5 * sqrt(2), "PERIMETER=": 40, "AREA=": 100}),
    Case("pentagon from radius", [5, "RADIUS", 8], result(5, 8), hides=["EXACT"]),
    Case("octagon from perimeter", [8, "PERIMETER", 40], result(8, 2.5 / sin(pi / 8))),
    Case("octagon from area", [8, "AREA", 100], result(8, sqrt(25 / sin(pi / 4)))),
    Case("triangle with fraction", [3, "SIDE", 3], {**result(3, sqrt(3)), "√(3) TIMES": "9/4"}),
    Case("many sides", [1000, "RADIUS", 1], result(1000, 1), kind="edge"),
    Case("area without a simple radical", [6, "SIDE", "³√(2)"], result(6, 2 ** (1 / 3)), hides=["EXACT"], kind="edge"),
    Case("two sides", [2], shows=["SIDES MUST BE A"], kind="invalid"),
    Case("half a side", [5.5], shows=["SIDES MUST BE A"], kind="invalid"),
    Case("complex number of sides", ["5𝑖"], shows=["SIDES MUST BE A"], kind="invalid"),
    Case("negative side", [5, "SIDE", -2], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex area", [5, "AREA", "2𝑖"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("again, then leave", [4, "SIDE", 1, "AGAIN", 4, "SIDE", 2, "MAIN MENU"], {"AREA=": [1, 4]}),
]
