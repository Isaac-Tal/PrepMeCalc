"""Transformation Toolkit. Expected values were worked out by hand or with the formulas shown, not copied from the program."""
from math import sqrt

from ti.harness import Case

CASES = [
    Case("translate", ["TRANSLATE", 3, -5, 1, 2], {"NEW X=": 4, "NEW Y=": -3}),
    Case("whole triangle", ["TRANSLATE", -1, 2, 0, 0, "NEXT POINT", 4, 0, "NEXT POINT", 0, 3],
         {"NEW X=": [-1, 3, -1], "NEW Y=": [2, 2, 5]}),
    Case("reflect over the X-axis", ["REFLECT", "X-AXIS", 3, 4], {"NEW X=": 3, "NEW Y=": -4}),
    Case("reflect over the Y-axis", ["REFLECT", "Y-AXIS", 3, 4], {"NEW X=": -3, "NEW Y=": 4}),
    Case("reflect over Y=X", ["REFLECT", "LINE Y=X", 3, 4], {"NEW X=": 4, "NEW Y=": 3}),
    Case("reflect over Y=⁻X", ["REFLECT", "LINE Y=⁻X", 3, 4], {"NEW X=": -4, "NEW Y=": -3}),
    Case("reflect over a vertical line", ["REFLECT", "LINE X=A", 5, 3, 4], {"NEW X=": 7, "NEW Y=": 4}),
    Case("reflect over a horizontal line", ["REFLECT", "LINE Y=B", -1, 3, 4], {"NEW X=": 3, "NEW Y=": -6}),
    Case("reflect over a slanted line", ["REFLECT", "LINE Y=MX+B", 2, 1, 5, 1], {"NEW X=": -3, "NEW Y=": 5}),
    Case("rotate 90 counterclockwise", ["ROTATE", "90 CCW", 0, 0, 3, 4], {"NEW X=": -4, "NEW Y=": 3}),
    Case("rotate 90 clockwise", ["ROTATE", "90 CW", 0, 0, 3, 4], {"NEW X=": 4, "NEW Y=": -3}),
    Case("rotate 180 about a center", ["ROTATE", "180", 1, 2, 3, 4], {"NEW X=": -1, "NEW Y=": 0}),
    Case("rotate 90 about a center", ["ROTATE", "90 CCW", 1, 1, 4, 3], {"NEW X=": -1, "NEW Y=": 4}),
    Case("rotate 60", ["ROTATE", "OTHER ANGLE", 60, 0, 0, 2, 0], {"NEW X=": 1, "NEW Y=": sqrt(3)}),
    Case("rotate 45 clockwise", ["ROTATE", "OTHER ANGLE", -45, 0, 0, 1, 1], {"NEW X=": sqrt(2), "NEW Y=": 0}),
    Case("dilate from the origin", ["DILATE", 3, 0, 0, 2, -5], {"NEW X=": 6, "NEW Y=": -15}),
    Case("dilate from a center", ["DILATE", "1/2", 2, 4, 8, 0], {"NEW X=": 5, "NEW Y=": 2}),
    Case("negative scale factor", ["DILATE", -2, 1, 1, 2, 3], {"NEW X=": -1, "NEW Y=": -3}, kind="edge"),
    Case("more than a full turn", ["ROTATE", "OTHER ANGLE", 810, 0, 0, 3, 4], {"NEW X=": -4, "NEW Y=": 3}, kind="edge"),
    Case("zero translation", ["TRANSLATE", 0, 0, 7, 8], {"NEW X=": 7, "NEW Y=": 8}, kind="edge"),
    Case("point on the mirror line", ["REFLECT", "LINE Y=MX+B", "1/3", 1, 3, 2], {"NEW X=": 3, "NEW Y=": 2}, kind="edge"),
    Case("steep mirror line", ["REFLECT", "LINE Y=MX+B", "1ᴇ14", 0, 3, 4], {"NEW X=": -3, "NEW Y=": 4}, kind="edge"),
    Case("scale factor of zero", ["DILATE", 0, 1, 1], shows=["SCALE FACTOR", "CAN'T BE 0"], kind="invalid"),
    Case("complex point refused", ["TRANSLATE", 1, 1, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex number refused", ["TRANSLATE", "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number refused", ["ROTATE", "OTHER ANGLE", "1ᴇ40", 0, 0], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny number refused", ["DILATE", "1ᴇ⁻40", 0, 0], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", ["TRANSLATE", 1, 1, 0, 0, "AGAIN", "REFLECT", "X-AXIS", 1, 1, "MAIN MENU"], {"NEW X=": [1, 1], "NEW Y=": [1, -1]}),
]
