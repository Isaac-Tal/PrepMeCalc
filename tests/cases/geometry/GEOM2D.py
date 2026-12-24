"""2D Geometry Toolkit. Expected values come from the standard area and perimeter formulas."""
from math import pi, sqrt, tan

from ti.harness import Case

R3 = sqrt(3)


def ellipse(a, b, steps=20000):
    """Perimeter by the midpoint rule on the true arc-length integral, not by the program's formula."""
    from math import cos, hypot, sin
    h = pi / 2 / steps
    return 4 * h * sum(hypot(a * sin((i + .5) * h), b * cos((i + .5) * h)) for i in range(steps))


BAD, SHAPE, COUNT = ["SIZES MUST BE"], ["THOSE SIZES DO"], ["SIDES MUST BE A"]
CASES = [
    Case("square", ["SQUARE", "DIMENSIONS", 6], {"AREA=": 36, "PERIMETER=": 24}),
    Case("square from area", ["SQUARE", "AREA", 50], {"SIDE=": sqrt(50), "PERIMETER=": 4 * sqrt(50)}),
    Case("square from perimeter", ["SQUARE", "PERIMETER", 50], {"SIDE=": 12.5, "AREA=": 156.25}),
    Case("rectangle", ["RECTANGLE", "DIMENSIONS", 12, 5], {"AREA=": 60, "PERIMETER=": 34, "DIAGONAL=": 13}),
    Case("rectangle from area", ["RECTANGLE", "AREA", 48, 8], {"WIDTH=": 6, "PERIMETER=": 28, "DIAGONAL=": 10}),
    Case("rectangle from perimeter", ["RECTANGLE", "PERIMETER", 28, 8], {"WIDTH=": 6, "AREA=": 48, "DIAGONAL=": 10}),
    Case("triangle", ["TRIANGLE", "DIMENSIONS", 10, 7], {"AREA=": 35}, hides=["PERIMETER"]),
    Case("triangle height", ["TRIANGLE", "AREA", 35, 10], {"HEIGHT=": 7}, hides=["PERIMETER"]),
    Case("triangle sides", ["TRIANGLE", "ALL SIDES", 13, 14, 15], {"AREA=": 84, "PERIMETER=": 42}),
    Case("equilateral", ["EQUILATERAL", "DIMENSIONS", 4], {"AREA=": 4 * R3, "PERIMETER=": 12}),
    Case("equilateral from area", ["EQUILATERAL", "AREA", "9√(3)"], {"SIDE=": 6, "PERIMETER=": 18}),
    Case("equilateral from perimeter", ["EQUILATERAL", "PERIMETER", 10], {"SIDE=": 10 / 3, "AREA=": 25 * R3 / 9}),
    Case("parallelogram", ["PARALLELOGRAM", "DIMENSIONS", 10, 4, 5], {"AREA=": 40, "PERIMETER=": 30}),
    Case("parallelogram height", ["PARALLELOGRAM", "AREA", 40, 10], {"HEIGHT=": 4}, hides=["PERIMETER"]),
    Case("parallelogram side", ["PARALLELOGRAM", "PERIMETER", 30, 10], {"SIDE 2=": 5}, hides=["AREA"]),
    Case("rhombus", ["RHOMBUS", "DIMENSIONS", 6, 8], {"SIDE=": 5, "AREA=": 24, "PERIMETER=": 20}),
    Case("rhombus from area", ["RHOMBUS", "AREA", 24, 6], {"DIAGONAL 2=": 8, "SIDE=": 5, "PERIMETER=": 20}),
    Case("rhombus from perimeter", ["RHOMBUS", "PERIMETER", 52, 10], {"DIAGONAL 2=": 24, "SIDE=": 13, "AREA=": 120}),
    Case("trapezoid", ["MORE", "TRAPEZOID", "DIMENSIONS", 6, 10, 4], {"AREA=": 32}, hides=["PERIMETER"]),
    Case("trapezoid height", ["MORE", "TRAPEZOID", "AREA", 32, 6, 10], {"HEIGHT=": 4}),
    Case("trapezoid sides", ["MORE", "TRAPEZOID", "ALL SIDES", 10, 16, 5, 5], {"HEIGHT=": 4, "AREA=": 52,
         "PERIMETER=": 36}),
    Case("trapezoid with unequal legs", ["MORE", "TRAPEZOID", "ALL SIDES", 25, 4, 13, 20], {"HEIGHT=": 12,
         "AREA=": 174, "PERIMETER=": 62}),
    Case("kite", ["MORE", "KITE", "DIMENSIONS", 9, 4], {"AREA=": 18}, hides=["PERIMETER"]),
    Case("kite diagonal", ["MORE", "KITE", "AREA", 18, 9], {"DIAGONAL 2=": 4}),
    Case("kite sides", ["MORE", "KITE", "ALL SIDES", 13, 20, 21], {"OTHER DIAGONAL=": 24, "AREA=": 252,
         "PERIMETER=": 66}),
    Case("circle", ["MORE", "CIRCLE", "DIMENSIONS", 3], {"AREA=": 9 * pi, "PERIMETER=": 6 * pi}),
    Case("circle from area", ["MORE", "CIRCLE", "AREA", "16π"], {"RADIUS=": 4, "PERIMETER=": 8 * pi}),
    Case("circle from perimeter", ["MORE", "CIRCLE", "PERIMETER", 5], {"RADIUS=": 2.5 / pi, "AREA=": 6.25 / pi}),
    Case("semicircle", ["MORE", "SEMICIRCLE", "DIMENSIONS", 2], {"AREA=": 2 * pi, "PERIMETER=": 2 * pi + 4}),
    Case("semicircle from perimeter", ["MORE", "SEMICIRCLE", "PERIMETER", 20], {"RADIUS=": 20 / (pi + 2),
         "AREA=": 200 * pi / (pi + 2) ** 2}),
    Case("ellipse", ["MORE", "ELLIPSE", "DIMENSIONS", 5, 3], {"AREA=": 15 * pi, "PERIMETER=": ellipse(5, 3)},
         ["(PERIM. APPROX.)"], tol=1e-7),
    Case("ellipse from area", ["MORE", "ELLIPSE", "AREA", "12π", 4], {"SEMI-AXIS 2=": 3, "PERIMETER=": ellipse(4, 3)},
         tol=1e-7),
    Case("regular octagon", ["MORE", "REGULAR POLY", 8, "DIMENSIONS", 5], {"AREA=": 50 / tan(pi / 8), "PERIMETER=": 40}),
    Case("regular pentagon from area", ["MORE", "REGULAR POLY", 5, "AREA", 100],
         {"SIDE=": sqrt(80 * tan(pi / 5)), "PERIMETER=": 5 * sqrt(80 * tan(pi / 5))}),
    Case("menu goes back", ["MORE", "BACK", "SQUARE", "DIMENSIONS", 1], {"AREA=": 1}, kind="edge"),
    Case("ellipse that is a circle", ["MORE", "ELLIPSE", "DIMENSIONS", 2, 2], {"PERIMETER=": 4 * pi}, kind="edge"),
    Case("parallelogram that is a rectangle", ["PARALLELOGRAM", "DIMENSIONS", 7, 3, 3], {"AREA=": 21, "PERIMETER=": 20},
         kind="edge"),
    Case("largest and smallest sizes", ["RECTANGLE", "DIMENSIONS", "1ᴇ20", "1ᴇ⁻20"], {"AREA=": 1}, kind="edge"),
    Case("very large triangle", ["TRIANGLE", "ALL SIDES", "1ᴇ20", "1ᴇ20", "1ᴇ20"], {"AREA=": R3 / 4 * 1e40},
         kind="edge"),
    Case("width would be zero", ["RECTANGLE", "PERIMETER", 20, 10], shows=SHAPE, kind="invalid"),
    Case("height longer than the side", ["PARALLELOGRAM", "DIMENSIONS", 10, 6, 5], shows=SHAPE, kind="invalid"),
    Case("diagonal too long", ["RHOMBUS", "PERIMETER", 20, 10], shows=SHAPE, kind="invalid"),
    Case("impossible triangle", ["TRIANGLE", "ALL SIDES", 1, 2, 3], shows=SHAPE, kind="invalid"),
    Case("equal trapezoid bases do not fix the height", ["MORE", "TRAPEZOID", "ALL SIDES", 5, 5, 3, 3], shows=SHAPE,
         kind="invalid"),
    Case("impossible kite", ["MORE", "KITE", "ALL SIDES", 3, 4, 9], shows=SHAPE, kind="invalid"),
    Case("negative side", ["SQUARE", "DIMENSIONS", -2], shows=BAD, kind="invalid"),
    Case("zero area", ["MORE", "CIRCLE", "AREA", 0], shows=BAD, kind="invalid"),
    Case("complex length", ["RECTANGLE", "DIMENSIONS", "3𝑖", 2], shows=BAD, kind="invalid"),
    Case("two-sided polygon", ["MORE", "REGULAR POLY", 2], shows=COUNT, kind="invalid"),
    Case("fraction of a side", ["MORE", "REGULAR POLY", 3.5], shows=COUNT, kind="invalid"),
    Case("complex number of sides", ["MORE", "REGULAR POLY", "4𝑖"], shows=COUNT, kind="invalid"),
    Case("again, then leave", ["SQUARE", "DIMENSIONS", 1, "AGAIN", "RHOMBUS", "AREA", 24, 6, "MAIN MENU"],
         {"PERIMETER=": [4, 20]}),
]
