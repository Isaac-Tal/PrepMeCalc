"""Slope Calculator. Expected values were worked out by hand or with the formulas shown, not copied from the program."""
from ti.harness import Case

CASES = [
    Case("whole slope", [1, 2, 4, 11], {"SLOPE=": 3, "RISE=": 9, "RUN=": 3}, hides=["EXACT"]),
    Case("fraction slope", [-3, 5, 3, 1], {"SLOPE=": -2 / 3, "RISE=": -4, "RUN=": 6, "EXACT SLOPE=": "-2/3"}),
    Case("points right to left", [6, 1, -2, 7], {"SLOPE=": -0.75, "RUN=": -8, "EXACT SLOPE=": "-3/4"}),
    Case("decimal points", [0.5, 1.25, 2, 2], {"SLOPE=": 0.5, "EXACT SLOPE=": "1/2"}),
    Case("fraction points", ["1/3", "1/2", "5/6", "3/4"], {"SLOPE=": 0.5, "EXACT SLOPE=": "1/2"}),
    Case("large whole numbers", [0, 0, 700, 99999], {"SLOPE=": 99999 / 700, "EXACT SLOPE=": "99999/700"}),
    Case("horizontal", [-2, 4, 9, 4], {"SLOPE=": 0, "RISE=": 0}, ["HORIZONTAL LINE"], ["EXACT"], kind="edge"),
    Case("vertical", [3, 1, 3, 8], {"X=": 3}, ["SLOPE UNDEFINED", "VERTICAL LINE"], ["SLOPE="], kind="edge"),
    Case("same point", [3, 1, 3, 1], shows=["SAME POINT TWICE", "NO SINGLE LINE"], hides=["VERTICAL"], kind="edge"),
    Case("too many decimals for an exact answer", [0, 0, 1, 1.23456789], {"SLOPE=": 1.23456789}, hides=["EXACT"],
         kind="edge"),
    Case("denominator over 9999", [0, 0, 10007, 1], {"SLOPE=": 1 / 10007}, hides=["EXACT"], kind="edge"),
    Case("complex number refused", ["2𝑖", 1, 2, 3], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number refused", [1, 2, 3, "1ᴇ20"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny number refused", [0, 0, "1ᴇ⁻20", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [0, 0, 1, 5, "AGAIN", 0, 0, 2, 4, "MAIN MENU"], {"SLOPE=": [5, 2]}),
]
