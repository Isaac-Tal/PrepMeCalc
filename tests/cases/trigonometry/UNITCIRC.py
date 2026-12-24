"""Unit Circle Calculator. Expected values come from the standard unit circle or Python's math module."""
from math import cos, pi, radians, sin, sqrt, tan

from ti.harness import Case

X, Y, T = "X=COS=", "Y=SIN=", "TAN="
BIG = ["ANGLE MUST BE", "UNDER 100000"]
CASES = [
    Case("45 degrees", ["DEGREES", 45], {"COTERMINAL=": 45, "REFERENCE=": 45, "QUADRANT=": 1, X: sqrt(2) / 2,
         Y: sqrt(2) / 2, T: 1, "MULTIPLE OF π=": "1/4"}, ["X=COS= √(2)/2", "Y=SIN= √(2)/2", "TAN= 1"]),
    Case("negative 210 degrees", ["DEGREES", -210], {"COTERMINAL=": 150, "REFERENCE=": 30, "QUADRANT=": 2,
         X: -sqrt(3) / 2, Y: 0.5, "MULTIPLE OF π=": "5/6"}, ["X=COS=-√(3)/2", "Y=SIN= 1/2", "TAN=-√(3)/3"]),
    Case("4π/3 radians", ["RADIANS", "4π/3"], {"COTERMINAL=": 4 * pi / 3, "REFERENCE=": pi / 3, "QUADRANT=": 3,
         X: -0.5, Y: -sqrt(3) / 2, "MULTIPLE OF π=": "4/3"}, ["X=COS=-1/2", "Y=SIN=-√(3)/2", "TAN= √(3)"]),
    Case("negative π/3 radians", ["RADIANS", "-π/3"], {"COTERMINAL=": 5 * pi / 3, "REFERENCE=": pi / 3,
         "QUADRANT=": 4}, ["X=COS= 1/2", "Y=SIN=-√(3)/2", "TAN=-√(3)"]),
    Case("ordinary degrees", ["DEGREES", 500], {"COTERMINAL=": 140, "REFERENCE=": 40, "QUADRANT=": 2,
         X: cos(radians(140)), Y: sin(radians(140)), T: tan(radians(140))}, hides=["EXACT"]),
    Case("ordinary radians", ["RADIANS", 10], {"COTERMINAL=": 10 - 2 * pi, "REFERENCE=": 10 - 3 * pi, "QUADRANT=": 3,
         X: cos(10), Y: sin(10), T: tan(10)}, hides=["EXACT"]),
    Case("75 degrees has no exact page", ["DEGREES", 75], {X: cos(radians(75)), Y: sin(radians(75))}, hides=["EXACT"]),
    Case("0 degrees", ["DEGREES", 0], {"COTERMINAL=": 0, "REFERENCE=": 0, X: 1, Y: 0, T: 0},
         ["ON AN AXIS", "X=COS= 1", "Y=SIN= 0", "TAN= 0"], ["QUADRANT"], kind="edge"),
    Case("90 degrees", ["DEGREES", 90], {"REFERENCE=": 90, X: 0, Y: 1},
         ["ON AN AXIS", "UNDEFINED", "X=COS= 0", "Y=SIN= 1", "TAN= UNDEF"], kind="edge"),
    Case("π radians", ["RADIANS", "π"], {"COTERMINAL=": pi, "REFERENCE=": 0, X: -1, Y: 0, T: 0},
         ["ON AN AXIS", "X=COS=-1"], kind="edge"),
    Case("one full turn", ["RADIANS", "2π"], {"COTERMINAL=": 0, "REFERENCE=": 0, X: 1, Y: 0}, kind="edge"),
    Case("270 degrees plus many turns", ["DEGREES", 72270], {"COTERMINAL=": 270, "REFERENCE=": 90, X: 0, Y: -1},
         ["UNDEFINED"], kind="edge"),
    Case("complex degrees refused", ["DEGREES", "2𝑖"], shows=["USE A REAL", "NUMBER"], kind="invalid"),
    Case("complex radians refused", ["RADIANS", "2𝑖"], shows=["USE A REAL", "NUMBER"], kind="invalid"),
    Case("huge degrees refused", ["DEGREES", 100000], shows=BIG, kind="invalid"),
    Case("huge radians refused", ["RADIANS", "-1ᴇ50"], shows=BIG, kind="invalid"),
    Case("run again", ["DEGREES", 60, "AGAIN", "RADIANS", "π/6", "MAIN MENU"], {X: [0.5, sqrt(3) / 2]}),
]
