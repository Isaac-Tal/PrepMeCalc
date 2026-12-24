"""Trigonometry Toolkit. Expected values come from Python's math module or the standard special-angle table."""
from math import cos, radians, sin, sqrt, tan

from ti.harness import Case


def six(x):
    """All six functions of x radians."""
    return {"SIN=": sin(x), "COS=": cos(x), "TAN=": tan(x), "CSC=": 1 / sin(x), "SEC=": 1 / cos(x),
            "COT=": 1 / tan(x)}


U = "UNDEFINED"
BIG = ["ANGLE MUST BE", "UNDER 100000"]
CASES = [
    Case("30 degrees", ["DEGREES", 30], {"SIN=": 0.5, "COS=": sqrt(3) / 2, "TAN=": 1 / sqrt(3), "CSC=": 2,
         "SEC=": 2 / sqrt(3), "COT=": sqrt(3)},
         ["EXACT VALUES", "SIN= 1/2", "COS= √(3)/2", "TAN= √(3)/3", "CSC= 2", "SEC= 2√(3)/3", "COT= √(3)"]),
    Case("5π/6 radians", ["RADIANS", "5π/6"], {"SIN=": 0.5, "COS=": -sqrt(3) / 2},
         ["SIN= 1/2", "COS=-√(3)/2", "TAN=-√(3)/3", "CSC= 2", "SEC=-2√(3)/3", "COT=-√(3)"]),
    Case("225 degrees", ["DEGREES", 225], {"SIN=": -sqrt(2) / 2, "TAN=": 1},
         ["SIN=-√(2)/2", "COS=-√(2)/2", "TAN= 1", "CSC=-√(2)", "SEC=-√(2)", "COT= 1"]),
    Case("negative 60 degrees", ["DEGREES", -60], {"SIN=": -sqrt(3) / 2, "COS=": 0.5},
         ["SIN=-√(3)/2", "COS= 1/2", "TAN=-√(3)", "CSC=-2√(3)/3", "SEC= 2", "COT=-√(3)/3"]),
    Case("ordinary degrees", ["DEGREES", 37.5], six(radians(37.5)), hides=["EXACT"]),
    Case("ordinary radians", ["RADIANS", 2], six(2), hides=["EXACT"]),
    Case("15 degrees has no exact page", ["DEGREES", 15], six(radians(15)), hides=["EXACT"]),
    Case("5π/12 radians", ["RADIANS", "5π/12"], six(radians(75)), hides=["EXACT"]),
    Case("0 degrees", ["DEGREES", 0], {"SIN=": 0, "COS=": 1, "TAN=": 0, "SEC=": 1},
         [U, "SIN= 0", "COS= 1", "TAN= 0", "CSC= UNDEF", "SEC= 1", "COT= UNDEF"], kind="edge"),
    Case("90 degrees", ["DEGREES", 90], {"SIN=": 1, "COS=": 0, "CSC=": 1, "COT=": 0},
         [U, "SIN= 1", "COS= 0", "TAN= UNDEF", "CSC= 1", "SEC= UNDEF", "COT= 0"], kind="edge"),
    Case("0 radians", ["RADIANS", 0], {"SIN=": 0, "COS=": 1, "TAN=": 0, "SEC=": 1}, [U, "CSC= UNDEF"], kind="edge"),
    Case("large multiple of π", ["RADIANS", "1001π"], {"SIN=": 0, "COS=": -1, "TAN=": 0, "SEC=": -1},
         [U, "COS=-1", "COT= UNDEF"], kind="edge"),
    Case("several turns", ["DEGREES", 99990], {"SIN=": -1, "COS=": 0, "CSC=": -1, "COT=": 0},
         [U, "SIN=-1", "TAN= UNDEF"], kind="edge"),
    Case("near but not at 90 degrees", ["DEGREES", 89.99999], {**six(radians(89.99999)), "COS=": sin(radians(0.00001)),
         "TAN=": 1 / tan(radians(0.00001)), "SEC=": 1 / sin(radians(0.00001)), "COT=": tan(radians(0.00001))},
         hides=[U, "EXACT"], tol=1e-6, kind="edge"),
    Case("complex degrees refused", ["DEGREES", "2𝑖"], shows=["USE A REAL", "NUMBER"], kind="invalid"),
    Case("complex radians refused", ["RADIANS", "1+𝑖"], shows=["USE A REAL", "NUMBER"], kind="invalid"),
    Case("huge degrees refused", ["DEGREES", "1ᴇ30"], shows=BIG, kind="invalid"),
    Case("huge radians refused", ["RADIANS", -100000], shows=BIG, kind="invalid"),
    Case("run again", ["DEGREES", 60, "AGAIN", "RADIANS", "π/4", "MAIN MENU"],
         {"SIN=": [sqrt(3) / 2, sqrt(2) / 2]}, ["TAN= √(3)", "TAN= 1"]),
]
