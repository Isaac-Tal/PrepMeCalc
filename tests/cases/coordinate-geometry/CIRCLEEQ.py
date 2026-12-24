"""Circle Equation Solver. Expected values were worked out by hand or with the formulas shown, not copied from the program."""
from math import sqrt

from ti.harness import Case

CASES = [
    Case("general form", ["GENERAL FORM", 1, -6, 4, -12], {"CENTER X=": 3, "CENTER Y=": -2, "RADIUS=": 5, "RADIUS²=": 25,
         "STANDARD FORM": "(X-3)²+(Y+2)²=25", "D=": -6, "E=": 4, "F=": -12}),
    Case("general form with a leading coefficient", ["GENERAL FORM", 2, 4, -6, -1], {"CENTER X=": -1, "CENTER Y=": 1.5,
         "RADIUS=": sqrt(3.75), "RADIUS²=": 3.75, "STANDARD FORM": "(X+1)²+(Y-3/2)²=15/4", "D=": 2, "E=": -3, "F=": -0.5}),
    Case("center and radius", ["CENTER+RADIUS", -4, 7, 3], {"RADIUS²=": 9, "STANDARD FORM": "(X+4)²+(Y-7)²=9",
         "D=": 8, "E=": -14, "F=": 56}),
    Case("center and point", ["CENTER+POINT", 1, 2, 4, 3], {"RADIUS=": sqrt(10), "RADIUS²=": 10,
         "STANDARD FORM": "(X-1)²+(Y-2)²=10", "F=": -5}),
    Case("ends of a diameter", ["DIAMETER ENDS", -2, 1, 4, 9], {"CENTER X=": 1, "CENTER Y=": 5, "RADIUS=": 5,
         "STANDARD FORM": "(X-1)²+(Y-5)²=25", "F=": 1}),
    Case("centered at the origin", ["CENTER+RADIUS", 0, 0, "1/3"], {"RADIUS=": 1 / 3, "STANDARD FORM": "X²+Y²=1/9", "D=": 0,
         "E=": 0, "F=": -1 / 9}, kind="edge"),
    Case("center on an axis", ["CENTER+RADIUS", 0, -2, 2], {"STANDARD FORM": "X²+(Y+2)²=4", "F=": 0}, kind="edge"),
    Case("no exact form", ["CENTER+RADIUS", 1.23456, 0, 1], {"CENTER X=": 1.23456, "RADIUS²=": 1, "F=": 1.23456 ** 2 - 1},
         hides=["STANDARD"], kind="edge"),
    Case("too long for the screen", ["CENTER+RADIUS", 1234567, -7654321, 12345], {"RADIUS²=": 12345 ** 2},
         hides=["STANDARD"], kind="edge"),
    Case("single point", ["GENERAL FORM", 1, 2, -4, 5], {"X=": -1, "Y=": 2}, ["RADIUS IS 0", "SINGLE POINT"], kind="edge"),
    Case("single point with thirds", ["GENERAL FORM", 1, "2/3", 0, "1/9"], {"X=": -1 / 3, "Y=": 0}, ["SINGLE POINT"], kind="edge"),
    Case("point equals center", ["CENTER+POINT", 1, 2, 1, 2], shows=["SINGLE POINT"], kind="edge"),
    Case("no real circle", ["GENERAL FORM", 1, 0, 0, 4], {"RADIUS²=": -4}, ["NO REAL CIRCLE"], ["CENTER"], kind="edge"),
    Case("not a circle", ["GENERAL FORM", 0, 1, 1, 1], shows=["NOT A CIRCLE", "A CAN'T BE 0"], kind="invalid"),
    Case("negative radius", ["CENTER+RADIUS", 1, 1, -3], shows=["RADIUS MUST BE", "MORE THAN 0"], kind="invalid"),
    Case("zero radius", ["CENTER+RADIUS", 1, 1, 0], shows=["RADIUS MUST BE"], kind="invalid"),
    Case("complex number refused", ["CENTER+POINT", 1, 1, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number refused", ["DIAMETER ENDS", 1, 1, "1ᴇ20", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny number refused", ["GENERAL FORM", "1ᴇ⁻20", 1, 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", ["CENTER+RADIUS", 1, 1, 1, "AGAIN", "CENTER+RADIUS", 1, 1, 2, "MAIN MENU"], {"RADIUS=": [1, 2]}),
]
