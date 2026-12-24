"""Vector Toolkit. Expected values come from the textbook formulas in Python."""
from math import acos, atan2, degrees, pi, sqrt

from ti.harness import Case

ONE2, ONE3, TWO2, TWO3 = "ONE 2D VECTOR", "ONE 3D VECTOR", "TWO 2D VECTORS", "TWO 3D VECTORS"

CASES = [
    Case("3-4-5", [ONE2, 3, 4], {"MAGNITUDE=": 5, "DEGREES=": degrees(atan2(4, 3)), "RADIANS=": atan2(4, 3),
         "UNIT VECTOR=": [[0.6, 0.8]]}, hides=["SQUARE ROOT"]),
    Case("third quadrant", [ONE2, -1, -1], {"MAGNITUDE=": sqrt(2), "SQUARE ROOT OF=": 2, "DEGREES=": 225,
         "RADIANS=": 5 * pi / 4, "UNIT VECTOR=": [[-sqrt(0.5), -sqrt(0.5)]]}),
    Case("fourth quadrant", [ONE2, 1, "⁻√(3)"], {"MAGNITUDE=": 2, "DEGREES=": 300}),
    Case("along the negative axis", [ONE2, -2.5, 0], {"MAGNITUDE=": 2.5, "DEGREES=": 180}, kind="edge"),
    Case("3D", [ONE3, 2, -1, 2], {"MAGNITUDE=": 3, "X AXIS=": degrees(acos(2 / 3)),
         "Y AXIS=": degrees(acos(-1 / 3)), "Z AXIS=": degrees(acos(2 / 3)),
         "UNIT VECTOR=": [[2 / 3, -1 / 3, 2 / 3]]}),
    Case("3D along an axis", [ONE3, 0, 0, 7], {"X AXIS=": 90, "Y AXIS=": 90, "Z AXIS=": 0}, kind="edge"),
    Case("zero vector", [ONE2, 0, 0], {"MAGNITUDE=": 0}, ["NO DIRECTION"], kind="edge"),
    Case("two 2D", [TWO2, 1, 2, 3, -1], {"DOT PRODUCT=": 1, "SIZE OF U=": sqrt(5), "SIZE OF V=": sqrt(10),
         "DEGREES=": degrees(acos(1 / sqrt(50))), "RADIANS=": acos(1 / sqrt(50)), "U+V=": [[4, 1]],
         "U-V=": [[-2, 3]]}, hides=["CROSS"]),
    Case("two 3D", [TWO3, 1, 2, 3, 4, 5, 6], {"DOT PRODUCT=": 32, "DEGREES=": degrees(acos(32 / sqrt(14 * 77))),
         "CROSS PRODUCT=": [[-3, 6, -3]], "U+V=": [[5, 7, 9]], "U-V=": [[-3, -3, -3]]}),
    Case("perpendicular", [TWO2, 2, 3, -3, 2], {"DOT PRODUCT=": 0, "DEGREES=": 90}, ["PERPENDICULAR"]),
    Case("perpendicular decimals", [TWO2, 0.1, 0.3, 0.3, -0.1], {"DOT PRODUCT=": 0, "DEGREES=": 90},
         ["PERPENDICULAR"], kind="edge"),
    Case("same direction", [TWO3, "1/3", "2/3", 1, 1, 2, 3], {"DEGREES=": 0, "CROSS PRODUCT=": [[0, 0, 0]]},
         ["SAME DIRECTION"], kind="edge"),
    Case("opposite", [TWO2, 1, 1, -2, -2], {"DEGREES=": 180, "RADIANS=": pi}, ["OPPOSITE WAYS"], kind="edge"),
    Case("very small angle", [TWO2, 1, 0, 1, "1ᴇ⁻6"], {"RADIANS=": 1e-6}, hides=["SAME DIR"], kind="edge"),
    Case("angle with a zero vector", [TWO2, 0, 0, 1, 2], {"DOT PRODUCT=": 0, "U+V=": [[1, 2]]},
         ["A ZERO VECTOR"], ["PERPENDICULAR"], kind="edge"),
    Case("complex refused", [ONE2, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("too large", [TWO2, "1ᴇ60", 1, 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("too small", [ONE2, "1ᴇ⁻60", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [ONE2, 6, 8, "AGAIN", ONE2, 5, 12, "MAIN MENU"], {"MAGNITUDE=": [10, 13]}),
]
