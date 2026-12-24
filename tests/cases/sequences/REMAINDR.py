"""Remainder Calculator. Expected values were worked out by hand or with Python's exact integers."""
from ti.harness import Case

D, P = "DIVIDE A BY B", "POWER A^K BY B"

CASES = [
    Case("simple division", [D, 47, 5], {"QUOTIENT=": 9, "REMAINDER=": 2, "DECIMAL A/B=": 9.4}, hides=["DIVIDES"]),
    Case("divides evenly", [D, 91, 7], {"QUOTIENT=": 13, "REMAINDER=": 0}, ["B DIVIDES A"]),
    Case("smaller than the divisor", [D, 3, 8], {"QUOTIENT=": 0, "REMAINDER=": 3}),
    Case("negative number", [D, -17, 5], {"QUOTIENT=": -4, "REMAINDER=": 3, "DECIMAL A/B=": -3.4}),
    Case("negative divisor", [D, 17, -5, "AGAIN", D, -17, -5], {"QUOTIENT=": [-3, 4], "REMAINDER=": [2, 3]}),
    Case("zero divided", [D, 0, 9], {"QUOTIENT=": 0, "REMAINDER=": 0}, kind="edge"),
    Case("largest numbers", [D, 9999999999, 9999999998, "AGAIN", D, 9999999998, 9999999999, "AGAIN", D, 9999999999, 7],
         {"QUOTIENT=": [1, 0, 1428571428], "REMAINDER=": [1, 9999999998, 3]}, kind="edge"),
    Case("last digit of a power", [P, 7, 222, 10], {"REMAINDER=": 9}),
    Case("power", [P, 2, 100, 7], {"REMAINDER=": 2}),
    Case("power of a negative number", [P, -2, 3, 5], {"REMAINDER=": 2}),
    Case("large power", [P, 9999999999, 9999999999, 999983],
         {"REMAINDER=": pow(9999999999, 9999999999, 999983)}, kind="edge"),
    Case("largest divisor", [P, 999999, 3, 1000000], {"REMAINDER=": 999999}, kind="edge"),
    Case("divide by 1 and power of 0", [P, 5, 3, 1, "AGAIN", P, 0, 4, 9], {"REMAINDER=": [0, 0]}, kind="edge"),
    Case("division by zero", [D, 5, 0, "AGAIN", P, 5, 2, 0], shows=["CANNOT DIVIDE BY"], kind="invalid"),
    Case("decimals refused", [D, 5.5, 2, "AGAIN", P, 5, 2.5, 3], shows=["USE WHOLE"], hides=["REMAINDER="],
         kind="invalid"),
    Case("too large refused", [D, 10000000000, 3, "AGAIN", P, "1ᴇ99", 2, 3], shows=["MOST 10 DIGITS"],
         hides=["REMAINDER="], kind="invalid"),
    Case("power limits", [P, 5, 0, 3, "AGAIN", P, 5, 2, -3, "AGAIN", P, 5, 2, 1000001], shows=["USE K FROM 1 UP"],
         hides=["REMAINDER="], kind="invalid"),
    Case("complex refused", [D, "𝑖", 3, "AGAIN", P, 2, "𝑖", 3], shows=["USE WHOLE"], kind="invalid"),
    Case("run again, then main menu", [D, 9, 4, "AGAIN", D, 10, 4, "MAIN MENU"], {"REMAINDER=": [1, 2]}),
]
