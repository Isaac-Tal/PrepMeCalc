"""Conic Sections. Expected values were worked out by hand."""
from math import pi, sqrt

from ti.harness import Case

CIR, ELL, HYP, PAR, GEN = "CIRCLE", "ELLIPSE", "HYPERBOLA", "PARABOLA", "GENERAL FORM"
UD, LR = "UP OR DOWN", "LEFT OR RIGHT"

CASES = [
    Case("circle", [CIR, 2, -3, 5], {"CENTER X=": 2, "CENTER Y=": -3, "RADIUS=": 5, "AREA=": 25 * pi,
         "CIRCUMFERENCE=": 10 * pi}, ["CIRCLE"], ["EXACT"]),
    Case("wide ellipse", [ELL, 1, 2, 25, 9], {"CENTER X=": 1, "CENTER Y=": 2, "ECCENTRICITY=": 0.8, "A=": 5, "B=": 3,
         "C=": 4, "X=": [-4, -3], "AND X=": [6, 5], "Y=": [2, 2], "AREA=": 15 * pi}, ["ELLIPSE"], ["EXACT"]),
    Case("tall ellipse", [ELL, 0, 0, 4, 9], {"A=": 3, "B=": 2, "C=": sqrt(5), "A²=": 9, "B²=": 4, "C²=": 5,
         "Y=": [-3, -sqrt(5)], "AND Y=": [3, sqrt(5)], "X=": [0, 0]}),
    Case("sideways hyperbola", [HYP, 0, 0, 9, -16], {"ECCENTRICITY=": 5 / 3, "A=": 3, "B=": 4, "C=": 5, "X=": [-3, -5],
         "AND X=": [3, 5], "Y=": [0, 0], "SLOPE=": 4 / 3, "AND SLOPE=": -4 / 3}, ["HYPERBOLA"], ["AREA"]),
    Case("upright hyperbola", [HYP, 1, -1, -4, 1], {"A=": 1, "B=": 2, "C=": sqrt(5), "Y=": [-2, -1 - sqrt(5)],
         "AND Y=": [0, -1 + sqrt(5)], "X=": [1, 1], "SLOPE=": 0.5, "AND SLOPE=": -0.5}),
    Case("parabola up", [PAR, UD, "1/8", 3, -1], {"VERTEX X=": 3, "VERTEX Y=": -1, "FOCUS X=": 3, "FOCUS Y=": 1,
         "DIRECTRIX Y=": -3, "AXIS X=": 3, "LATUS RECTUM=": 8}, ["OPENS UP"]),
    Case("parabola down", [PAR, UD, -1, 0, 0], {"FOCUS Y=": -0.25, "DIRECTRIX Y=": 0.25}, ["OPENS DOWN"]),
    Case("parabola left", [PAR, LR, -0.25, 2, 1], {"VERTEX X=": 2, "VERTEX Y=": 1, "FOCUS X=": 1, "FOCUS Y=": 1,
         "DIRECTRIX X=": 3, "AXIS Y=": 1, "LATUS RECTUM=": 4}, ["OPENS LEFT"]),
    Case("general circle", [GEN, 1, 1, -4, 6, -7], {"CENTER X=": 2, "CENTER Y=": -3, "RADIUS=": sqrt(20),
         "EXACT RADIUS²=": 20}),
    Case("general ellipse", [GEN, 4, 9, -8, 36, 4], {"CENTER X=": 1, "CENTER Y=": -2, "A=": 3, "B=": 2,
         "C²=": 5}, ["ELLIPSE"]),
    Case("general hyperbola", [GEN, 9, -4, -18, -16, -43], {"CENTER X=": 1, "CENTER Y=": -2, "A=": 2, "B=": 3,
         "SLOPE=": 1.5}, ["HYPERBOLA"]),
    # X²-4X-8Y+12=0 is (X-2)²=8(Y-1).
    Case("general parabola up", [GEN, 1, 0, -4, -8, 12], {"VERTEX X=": 2, "VERTEX Y=": 1, "FOCUS X=": 2,
         "FOCUS Y=": 3, "DIRECTRIX Y=": -1}, ["OPENS UP"]),
    # Y²+2Y-4X-7=0 is (Y+1)²=4(X+2).
    Case("general parabola right", [GEN, 0, 1, -4, 2, -7], {"VERTEX X=": -2, "VERTEX Y=": -1, "FOCUS X=": -1,
         "FOCUS Y=": -1, "DIRECTRIX X=": -3, "AXIS Y=": -1}, ["OPENS RIGHT"]),
    Case("single point", [GEN, 1, 1, -2, -4, 5], {"X=": 1, "Y=": 2}, ["ONE POINT ONLY"], kind="edge"),
    Case("single point with decimals", [GEN, 0.1, 0.1, -0.06, 0, 0.009], {"X=": 0.3, "Y=": 0}, ["ONE POINT ONLY"],
         kind="edge"),
    Case("crossing lines", [GEN, 1, -1, -2, 0, 1], {"X=": 1, "Y=": 0}, ["TWO LINES THAT"], kind="edge"),
    Case("no points", [GEN, 1, 1, 0, 0, 4], shows=["NO REAL POINTS"], kind="edge"),
    Case("parallel vertical lines", [GEN, 1, 0, -5, 0, 6], {"X=": 2, "AND": 3}, ["PARALLEL LINES"], kind="edge"),
    Case("parallel horizontal lines", [GEN, 0, 2, 0, 0, -8], {"Y=": -2, "AND": 2}, ["PARALLEL LINES"], kind="edge"),
    Case("one line", [GEN, 1, 0, -6, 0, 9], {"X=": 3}, ["ONE LINE"], ["AND"], kind="edge"),
    Case("lines that are not real", [GEN, 1, 0, 0, 0, 1], shows=["NO REAL POINTS"], kind="edge"),
    Case("ellipse with equal numbers is a circle", [ELL, 0, 0, 7, 7], {"RADIUS=": sqrt(7), "EXACT RADIUS²=": 7},
         ["CIRCLE"], kind="edge"),
    Case("both negative", [HYP, 0, 0, -4, -9], shows=["NO REAL POINTS"], kind="edge"),
    Case("radius 0", [CIR, 0, 0, 0], shows=["NOT A CONIC:"], kind="invalid"),
    Case("zero under a square", [ELL, 0, 0, 0, 4], shows=["NOT A CONIC:"], kind="invalid"),
    Case("flat parabola", [PAR, UD, 0, 1, 1], shows=["NOT A CONIC:"], kind="invalid"),
    Case("no squared terms", [GEN, 0, 0, 1, 1, 1], shows=["NOT A CONIC:"], kind="invalid"),
    Case("complex refused", [CIR, 0, 0, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex refused in an ellipse", [ELL, "𝑖", 0, 1, 2], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex refused in a parabola", [PAR, LR, "𝑖", 0, 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex refused in general form", [GEN, "𝑖", 0, 1, 2, 3], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("too large", [CIR, 0, 0, "1ᴇ40"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("too large in general form", [GEN, "1ᴇ40", 1, 0, 0, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [CIR, 0, 0, 1, "AGAIN", CIR, 0, 0, 2, "MAIN MENU"], {"RADIUS=": [1, 2]}),
]
