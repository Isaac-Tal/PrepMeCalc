"""Distance Calculator. Expected values were worked out by hand or with the formulas shown, not copied from the program."""
from math import sqrt

from ti.harness import Case

CASES = [
    Case("3-4-5", [1, 2, 4, 6], {"DISTANCE=": 5, "DISTANCE²=": 25}, hides=["EXACT"]),
    Case("simplified radical", [-1, 3, 5, -3], {"DISTANCE=": 6 * sqrt(2), "DISTANCE²=": 72, "EXACT DISTANCE=": "6√(2)"}),
    Case("radical that cannot be simplified", [0, 0, 2, 3], {"DISTANCE=": sqrt(13), "EXACT DISTANCE=": "√(13)"}),
    Case("composite radicand", [0, 0, 9, 3], {"DISTANCE=": sqrt(90), "EXACT DISTANCE=": "3√(10)"}),
    Case("halves", [0.5, 0, 0, 0.5], {"DISTANCE=": sqrt(0.5), "EXACT DISTANCE=": "√(2)/2"}),
    Case("thirds", ["1/3", "2/3", 1, "7/3"], {"DISTANCE=": sqrt(29) / 3, "EXACT DISTANCE=": "√(29)/3"}),
    Case("fraction answer", [0, 0, "3/7", "4/7"], {"DISTANCE=": 5 / 7, "EXACT DISTANCE=": "5/7"}),
    Case("coefficient and denominator", ["1/3", 0, "7/3", "2/3"],
         {"DISTANCE=": 2 * sqrt(10) / 3, "EXACT DISTANCE=": "2√(10)/3"}),
    Case("same point", [2, 7, 2, 7], {"DISTANCE=": 0}, ["SAME POINT"], ["EXACT"], kind="edge"),
    Case("vertical segment", [2, -7, 2, 8], {"DISTANCE=": 15}, hides=["EXACT"], kind="edge"),
    Case("large prime under the root", [0, 0, 9998, 1], {"DISTANCE=": sqrt(99960005)}, ["EXACT DISTANCE="], kind="edge"),
    Case("too large to simplify", [0, 0, 20001, 1], {"DISTANCE=": sqrt(400040002)}, hides=["EXACT"], kind="edge"),
    Case("complex number refused", [1, 1, 1, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number refused", ["1ᴇ20", 0, 0, 0], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny number refused", [0, "1ᴇ⁻20", 0, 0], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [0, 0, 3, 4, "AGAIN", 0, 0, 5, 12, "MAIN MENU"], {"DISTANCE=": [5, 13]}),
]
