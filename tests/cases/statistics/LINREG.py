"""Linear Regression. Expected values were worked out by hand from the least-squares formulas."""
from math import sqrt

from ti.harness import Case

CASES = [
    Case("perfect line", ["{1,2,3,4}", "{3,5,7,9}"], {"SLOPE A=": 2, "INTERCEPT B=": 1, "R=": 1, "R²=": 1}),
    # mean 3 and 4; Sxx=10, Syy=6, Sxy=6
    Case("scattered points", ["{1,2,3,4,5}", "{2,4,5,4,5}"], {"SLOPE A=": 0.6, "INTERCEPT B=": 2.2,
         "R=": 6 / sqrt(60), "R²=": 0.6}),
    Case("falling line", ["{0,2,4}", "{10,6,2}"], {"SLOPE A=": -2, "INTERCEPT B=": 10, "R=": -1}),
    Case("predict Y inside the data", ["{1,2,3,4,5}", "{2,4,5,4,5}", "PREDICT Y", 3.5], {"PREDICTED Y=": 4.3},
         hides=["OUTSIDE"]),
    Case("predict Y outside the data", ["{1,2,3,4,5}", "{2,4,5,4,5}", "PREDICT Y", 10], {"PREDICTED Y=": 8.2},
         ["X IS OUTSIDE"]),
    Case("predict X, then more", ["{1,2,3,4}", "{3,5,7,9}", "PREDICT X", 6, "PREDICT X", 101, "PREDICT Y", -1,
         "MAIN MENU"], {"PREDICTED X=": [2.5, 50], "PREDICTED Y=": -1}, ["X IS OUTSIDE"]),
    # mean x 4/3, mean y 2; Sxx=14/3, Sxy=3, Syy=2
    Case("fractions", ["{0,1,3}", "{1,2,3}"], {"SLOPE A=": 9 / 14, "INTERCEPT B=": 8 / 7,
         "R=": 3 / sqrt(28 / 3)}),
    Case("line through the origin", ["{.1,.2,.3}", "{.3,.6,.9}"], {"SLOPE A=": 3, "INTERCEPT B=": 0}, kind="edge"),
    Case("years", ["{2020,2021,2022}", "{5,7,9}"], {"SLOPE A=": 2, "INTERCEPT B=": -4035}, kind="edge"),
    Case("no correlation", ["{-1,0,1}", "{1,0,1}"], {"SLOPE A=": 0, "INTERCEPT B=": 2 / 3, "R=": 0}, kind="edge"),
    Case("flat line", ["{1,2,3}", "{4,4,4}", "PREDICT X", 4, "PREDICT X", 5, "PREDICT Y", 2],
         {"SLOPE A=": 0, "INTERCEPT B=": 4, "PREDICTED Y=": 4},
         ["R IS UNDEFINED:", "INFINITELY MANY", "NO SOLUTION"], ["R="], kind="edge"),
    Case("two points", ["{1,3}", "{5,1}"], {"SLOPE A=": -2, "INTERCEPT B=": 7, "R=": -1}, kind="edge"),
    Case("vertical", ["{2,2,2}", "{1,2,3}"], shows=["ALL X ARE EQUAL", "NO SOLUTION"], kind="invalid"),
    Case("vertical with repeating decimals", ["{1/7,1/7,1/7}", "{1,2,3}"], shows=["ALL X ARE EQUAL"], kind="invalid"),
    Case("one point", ["{2}", "{1}"], shows=["NEED 2 OR MORE"], kind="invalid"),
    Case("different lengths", ["{2,3}", "{1}"], shows=["LISTS NEED THE"], kind="invalid"),
    Case("complex X list", ["{2,𝑖}", "{1,2}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex Y list", ["{2,3}", "{1,𝑖}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge data", ["{2,1ᴇ70}", "{1,2}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("bad predictions return to the menu", ["{1,2}", "{1,2}", "PREDICT Y", "𝑖", "PREDICT X", "1ᴇ20", "PREDICT Y",
         2], {"PREDICTED Y=": 2}, ["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", ["{1,2}", "{1,2}", "AGAIN", "{1,2}", "{4,4}", "AGAIN", "{1}", "{1}", "MAIN MENU"],
         {"SLOPE A=": [1, 0]}, ["NEED 2 OR MORE"]),
]
