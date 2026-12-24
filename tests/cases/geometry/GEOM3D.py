"""3D Geometry Toolkit. Expected values come from adding up faces or from the standard formulas."""
from math import pi, sqrt, tan

from ti.harness import Case


def result(volume, lateral, base_area):
    return {"VOLUME=": volume, "LATERAL AREA=": lateral, "TOTAL AREA=": lateral + base_area}


R3 = sqrt(3)
BAD, COUNT = ["SIZES MUST BE"], ["SIDES MUST BE A"]
HEX = 6 * 4 / tan(pi / 6)  # hexagon with side 4: six triangles, 4 * (2/tan(30°)) / 2 each
CASES = [
    Case("cube", ["CUBE", 3], {**result(27, 36, 18), "SPACE DIAGONAL=": 3 * R3}),
    Case("rectangular prism", ["RECT PRISM", 3, 4, 12], {**result(144, 168, 24), "SPACE DIAGONAL=": 13}),
    Case("triangular prism", ["TRIANG PRISM", 3, 4, 5, 10], result(60, 120, 12), hides=["DIAGONAL"]),
    Case("hexagonal prism", ["REGULAR PRISM", 6, 4, 5], result(5 * HEX, 120, 2 * HEX)),
    Case("cylinder", ["CYLINDER", 3, 5], {**result(45 * pi, 30 * pi, 18 * pi), "VOLUME=π TIMES": 45,
         "LAT.=π TIMES": 30, "TOTAL=π TIMES": 48}),
    Case("cone", ["CONE", 3, 4], {**result(12 * pi, 15 * pi, 9 * pi), "SLANT HEIGHT=": 5, "VOLUME=π TIMES": 12,
         "LAT.=π TIMES": 15, "TOTAL=π TIMES": 24}),
    Case("cone with a radical slant", ["CONE", 2, 5], {**result(20 * pi / 3, 2 * pi * sqrt(29), 4 * pi),
         "SLANT HEIGHT=": sqrt(29), "VOLUME=π TIMES": "20/3"}, hides=["LAT.", "TOTAL=π"]),
    Case("sphere", ["MORE", "SPHERE", 5], {"VOLUME=": 500 * pi / 3, "TOTAL AREA=": 100 * pi, "VOLUME=π TIMES": "500/3",
         "TOTAL=π TIMES": 100}, hides=["LAT"]),
    Case("hemisphere", ["MORE", "HEMISPHERE", 3], {**result(18 * pi, 18 * pi, 9 * pi), "VOLUME=π TIMES": 18,
         "LAT.=π TIMES": 18, "TOTAL=π TIMES": 27}),
    Case("square pyramid", ["MORE", "SQ PYRAMID", 6, 4], {**result(48, 60, 36), "SLANT HEIGHT=": 5}),
    Case("rectangular pyramid", ["MORE", "RECT PYRAMID", 10, 18, 12],
         {**result(720, 10 * 15 + 18 * 13, 180), "ON LENGTH SIDE=": 15, "ON WIDTH SIDE=": 13}, ["SLANT HEIGHTS"]),
    Case("regular tetrahedron", ["MORE", "TRIANG PYRAMID", 6, "6√(2/3)"],
         {**result(18 * sqrt(2), 27 * R3, 9 * R3), "SLANT HEIGHT=": 3 * R3}),
    Case("frustum", ["MORE", "CONE FRUSTUM", 6, 3, 4], {**result(84 * pi, 45 * pi, 45 * pi), "SLANT HEIGHT=": 5,
         "VOLUME=π TIMES": 84, "LAT.=π TIMES": 45, "TOTAL=π TIMES": 90}),
    Case("frustum with equal radii is a cylinder", ["MORE", "CONE FRUSTUM", 2, 2, 7],
         {**result(28 * pi, 28 * pi, 8 * pi), "SLANT HEIGHT=": 7}, kind="edge"),
    Case("frustum entered small end first", ["MORE", "CONE FRUSTUM", 3, 6, 4], {"VOLUME=": 84 * pi, "SLANT HEIGHT=": 5},
         kind="edge"),
    Case("largest cube", ["CUBE", "1ᴇ20"], {"VOLUME=": 1e60}, kind="edge"),
    Case("radius without an exact form", ["MORE", "SPHERE", "³√(2)"], {"VOLUME=": 8 * pi / 3,
         "TOTAL AREA=": 4 * pi * 2 ** (2 / 3), "VOLUME=π TIMES": "8/3"}, hides=["TOTAL=π"], kind="edge"),
    Case("nothing exact to show", ["CYLINDER", 1.2345, "√(2)"], result(pi * 1.2345 ** 2 * sqrt(2),
         2.469 * pi * sqrt(2), 2 * pi * 1.2345 ** 2), hides=["TIMES"], kind="edge"),
    Case("menu goes back", ["MORE", "BACK", "CUBE", 1], {"VOLUME=": 1}, kind="edge"),
    Case("impossible base triangle", ["TRIANG PRISM", 1, 2, 3, 5], shows=["THOSE BASE SIDES"], kind="invalid"),
    Case("two short sides", ["TRIANG PRISM", 1, 1, 9, 5], shows=["THOSE BASE SIDES"], kind="invalid"),
    Case("base with two sides", ["REGULAR PRISM", 2, 4, 5], shows=COUNT, kind="invalid"),
    Case("fraction of a side", ["REGULAR PRISM", 5.5, 4, 5], shows=COUNT, kind="invalid"),
    Case("zero height", ["CONE", 3, 0], shows=BAD, kind="invalid"),
    Case("negative edge", ["CUBE", -1], shows=BAD, kind="invalid"),
    Case("complex radius", ["MORE", "SPHERE", "𝑖"], shows=BAD, kind="invalid"),
    Case("again, then leave", ["CUBE", 2, "AGAIN", "CUBE", 1, "MAIN MENU"], {"VOLUME=": [8, 1]}),
]
