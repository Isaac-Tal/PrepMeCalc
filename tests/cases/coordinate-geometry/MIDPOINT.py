"""Midpoint Calculator. Expected values were worked out by hand or with the formulas shown, not copied from the program."""
from ti.harness import Case

CASES = [
    Case("midpoint", ["FIND MIDPOINT", 2, 3, 8, 7], {"MIDPOINT X=": 5, "MIDPOINT Y=": 5}),
    Case("midpoint with negatives", ["FIND MIDPOINT", -4, 9, 1, -2], {"MIDPOINT X=": -1.5, "MIDPOINT Y=": 3.5}),
    Case("midpoint of fractions", ["FIND MIDPOINT", "1/3", "1/2", "2/3", "1/4"], {"MIDPOINT X=": 0.5, "MIDPOINT Y=": 0.375}),
    Case("endpoint", ["FIND ENDPOINT", 2, 3, 5, 5], {"ENDPOINT X=": 8, "ENDPOINT Y=": 7}, hides=["MIDPOINT X"]),
    Case("endpoint with decimals", ["FIND ENDPOINT", -1.5, 0, 2.25, -4], {"ENDPOINT X=": 6, "ENDPOINT Y=": -8}),
    Case("endpoint at zero from thirds", ["FIND ENDPOINT", "2/3", "4/7", "1/3", "2/7"], {"ENDPOINT X=": 0, "ENDPOINT Y=": 0},
         kind="edge"),
    Case("same point", ["FIND MIDPOINT", 4, -4, 4, -4], {"MIDPOINT X=": 4, "MIDPOINT Y=": -4}, kind="edge"),
    Case("midpoint at the origin", ["FIND MIDPOINT", 4, -4, -4, 4], {"MIDPOINT X=": 0, "MIDPOINT Y=": 0}, kind="edge"),
    Case("complex number refused", ["FIND MIDPOINT", 1, "1+𝑖", 1, 2], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number refused", ["FIND MIDPOINT", "1ᴇ90", 0, 0, 0], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny number refused", ["FIND ENDPOINT", 0, "1ᴇ⁻90", 0, 0], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", ["FIND MIDPOINT", 0, 0, 2, 2, "AGAIN", "FIND ENDPOINT", 0, 0, 2, 2, "MAIN MENU"], {"MIDPOINT X=": 1, "ENDPOINT X=": 4}),
]
