"""Circle Toolkit. Expected values come from the circle formulas, not from the program."""
from math import pi, sqrt

from ti.harness import Case

CASES = [
    Case("radius 5", ["RADIUS", 5], {"RADIUS=": 5, "DIAMETER=": 10, "CIRCUMFERENCE=": 10 * pi, "AREA=": 25 * pi,
         "CIRCUMF=π TIMES": 10, "AREA=π TIMES": 25}),
    Case("diameter 7", ["DIAMETER", 7], {"RADIUS=": 3.5, "AREA=": 12.25 * pi, "CIRCUMF=π TIMES": 7,
         "AREA=π TIMES": "49/4"}),
    Case("circumference typed with π", ["CIRCUMFERENCE", "12π"], {"RADIUS=": 6, "DIAMETER=": 12,
         "CIRCUMFERENCE=": 12 * pi, "AREA=": 36 * pi, "AREA=π TIMES": 36, "CIRCUMF=π TIMES": 12}),
    Case("circumference without π", ["CIRCUMFERENCE", 10], {"RADIUS=": 5 / pi, "CIRCUMFERENCE=": 10,
         "AREA=": 25 / pi}, hides=["TIMES"]),
    Case("area typed with π", ["AREA", "50π"], {"RADIUS=": sqrt(50), "AREA=": 50 * pi, "AREA=π TIMES": 50},
         hides=["CIRCUMF=π"]),
    Case("plain area", ["AREA", 20], {"RADIUS=": sqrt(20 / pi), "AREA=": 20}, hides=["TIMES"]),
    Case("fraction radius", ["RADIUS", "2/3"], {"CIRCUMF=π TIMES": "4/3", "AREA=π TIMES": "4/9"}),
    Case("very large radius", ["RADIUS", "1ᴇ20"], {"AREA=": pi * 1e40}, kind="edge"),
    Case("very small area", ["AREA", "1ᴇ⁻20"], {"RADIUS=": sqrt(1e-20 / pi)}, kind="edge"),
    Case("zero", ["RADIUS", 0], shows=["SIZES MUST BE"], kind="invalid"),
    Case("negative area", ["AREA", -4], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex", ["DIAMETER", "2𝑖"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("too large", ["CIRCUMFERENCE", "1ᴇ60"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("again, then leave", ["RADIUS", 1, "AGAIN", "MAIN MENU"], {"RADIUS=": 1}),
]
