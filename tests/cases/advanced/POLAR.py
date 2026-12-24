"""Polar Coordinates. Expected values come from hand-known angles and Python's math module."""
from math import atan2, cos, degrees, pi, sin, sqrt

from ti.harness import Case

REC, DEG, RAD = "RECT TO POLAR", "POLAR, DEGREES", "POLAR, RADIANS"

CASES = [
    Case("first quadrant", [REC, 1, 1], {"R=": [sqrt(2), -sqrt(2)], "DEGREES=": [45, 225], "RADIANS=": pi / 4,
         "R²=": 2, "ANGLE/π=": "1/4"}),
    Case("second quadrant", [REC, "⁻√(3)", 1], {"R=": [2, -2], "DEGREES=": [150, 330], "ANGLE/π=": "5/6"}),
    Case("fourth quadrant", [REC, 3, -4], {"R=": [5, -5], "DEGREES=": [360 - degrees(atan2(4, 3)),
         180 - degrees(atan2(4, 3))]}, hides=["EXACT"]),
    Case("exact radius only", [REC, 0.5, 1], {"R=": [sqrt(1.25), -sqrt(1.25)], "R²=": "5/4"}, hides=["ANGLE/π"]),
    Case("negative X axis", [REC, -3, 0], {"R=": [3, -3], "DEGREES=": [180, 0], "ANGLE/π=": 1}, kind="edge"),
    Case("negative Y axis", [REC, 0, -2], {"DEGREES=": [270, 90], "ANGLE/π=": "3/2"}, kind="edge"),
    Case("origin", [REC, 0, 0], {"R=": 0}, ["ANY ANGLE WORKS"], kind="edge"),
    Case("squares would overflow", [REC, "3ᴇ60", "4ᴇ60"], {"R=": [5e60, -5e60]}, kind="edge"),
    Case("squares would underflow", [REC, "3ᴇ⁻60", "4ᴇ⁻60"], {"DEGREES=": [degrees(atan2(4, 3)),
         180 + degrees(atan2(4, 3))]}, ["SAME POINT"], kind="edge"),
    Case("degrees to rectangular", [DEG, 2, 30], {"X=": sqrt(3), "Y=": 1}),
    Case("radians to rectangular", [RAD, 4, "2π/3"], {"X=": -2, "Y=": 2 * sqrt(3)}),
    Case("negative radius", [DEG, -2, 60], {"X=": -1, "Y=": -sqrt(3)}),
    Case("negative angle", [RAD, 3, -1], {"X=": 3 * cos(1), "Y=": -3 * sin(1)}),
    Case("right angle gives a clean 0", [DEG, 5, 90], {"X=": 0, "Y=": 5}, kind="edge"),
    Case("half turn gives a clean 0", [RAD, 5, "π"], {"X=": -5, "Y=": 0}, kind="edge"),
    Case("tiny angle is kept", [RAD, 1, "1ᴇ⁻12"], {"X=": 1, "Y=": 1e-12}, kind="edge"),
    Case("complex refused", [REC, "2𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex angle refused", [RAD, 1, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge angle", [DEG, 1, "1ᴇ20"], shows=["NUMBER TOO LARGE"], kind="invalid"),
    Case("run again", [DEG, 1, 0, "AGAIN", DEG, 1, 180, "MAIN MENU"], {"X=": [1, -1], "Y=": [0, 0]}),
]
