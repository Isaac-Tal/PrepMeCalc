"""Exponential Regression. Expected values come from exact models or from the formulas below."""
from math import exp, log, sqrt

from ti.harness import Case

# {1,2,3} and {2,3,8}: the slope of ln(Y) is ln(8/2)/2 = ln 2, and the mean of ln(Y) is ln(48)/3.
A = exp(log(48) / 3 - 2 * log(2))
SYY = sum((log(y) - log(48) / 3) ** 2 for y in (2, 3, 8))
R = 2 * log(2) / sqrt(2 * SYY)
GROWTH = "GROWTH PER X (%)"

CASES = [
    Case("doubling", ["{0,1,2,3}", "{3,6,12,24}"], {"A=": 3, "B=": 2, GROWTH: 100, "R=": 1, "R²=": 1}),
    Case("decay", ["{0,1,2}", "{100,50,25}"], {"A=": 100, "B=": 0.5, GROWTH: -50, "R=": -1}),
    Case("scattered points", ["{1,2,3}", "{2,3,8}"], {"A=": A, "B=": 2, "R=": R, "R²=": R * R}),
    Case("predict Y inside the data", ["{0,1,2,3}", "{3,6,12,24}", "PREDICT Y", 1.5], {"PREDICTED Y=": 3 * 2 ** 1.5},
         hides=["OUTSIDE"]),
    Case("predict Y outside the data", ["{0,1,2,3}", "{3,6,12,24}", "PREDICT Y", 5], {"PREDICTED Y=": 96},
         ["X IS OUTSIDE"]),
    Case("predict X", ["{0,1,2,3}", "{3,6,12,24}", "PREDICT X", 6, "PREDICT X", 48, "MAIN MENU"],
         {"PREDICTED X=": [1, 4]}, ["X IS OUTSIDE"]),
    Case("5 percent growth", ["{0,2}", "{200,220.5}"], {"A=": 200, "B=": 1.05, GROWTH: 5}),
    Case("A is 1", ["{1,2,3}", "{3,9,27}"], {"A=": 1, "B=": 3}, kind="edge"),
    Case("model is never 0 or negative", ["{0,1}", "{1,2}", "PREDICT X", 0, "PREDICT X", -4], {"B=": 2},
         ["NO SOLUTION"], ["PREDICTED"], kind="edge"),
    Case("constant", ["{1,2,3}", "{4,4,4}", "PREDICT X", 4, "PREDICT X", 5, "PREDICT Y", 2],
         {"A=": 4, "B=": 1, GROWTH: 0, "PREDICTED Y=": 4},
         ["R IS UNDEFINED:", "INFINITELY MANY", "NO SOLUTION"], ["R="], kind="edge"),
    Case("constant 1", ["{1,2}", "{1,1}"], {"A=": 1, "B=": 1}, ["R IS UNDEFINED:"], kind="edge"),
    Case("years with fast growth", ["{2020,2021,2022}", "{1,2,4}"], shows=["A OR B IS OUT OF"], kind="edge"),
    Case("prediction too large", ["{0,1}", "{1,2}", "PREDICT Y", 9999, "PREDICT Y", 3], {"PREDICTED Y=": 8},
         ["USE REAL NUMBERS"], kind="edge"),
    Case("zero Y", ["{1,2}", "{0,3}"], shows=["EVERY Y MUST BE"], kind="invalid"),
    Case("negative Y", ["{1,2}", "{4,-3}"], shows=["EVERY Y MUST BE"], kind="invalid"),
    Case("vertical", ["{2,2}", "{1,2}"], shows=["ALL X ARE EQUAL", "NO SOLUTION"], kind="invalid"),
    Case("one point", ["{2}", "{1}"], shows=["NEED 2 OR MORE"], kind="invalid"),
    Case("different lengths", ["{2,3}", "{1}"], shows=["LISTS NEED THE"], kind="invalid"),
    Case("complex data", ["{2,3}", "{1,𝑖}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex predictions", ["{0,1}", "{1,2}", "PREDICT Y", "𝑖", "PREDICT X", "𝑖"], {"B=": 2},
         ["USE REAL NUMBERS"], ["PREDICTED"], kind="invalid"),
    Case("run again", ["{0,1}", "{1,2}", "AGAIN", "{0,1}", "{1,3}", "MAIN MENU"], {"B=": [2, 3]}),
]
