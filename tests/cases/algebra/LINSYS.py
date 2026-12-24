"""System of Equations. Solutions were chosen first and the equations built from them, or solved by hand."""
from ti.harness import Case

E2, E3 = "2 EQUATIONS", "3 EQUATIONS"
CASES = [
    Case("two equations", [E2, 2, 3, 8, 1, -1, -1], {"X=": 1, "Y=": 2}, ["1 SOLUTION"], ["EXACT", "Z="]),
    Case("two equations, fractions", [E2, 2, 3, 1, 4, -5, 7], {"X=": [13 / 11, "13/11"], "Y=": [-5 / 11, "-5/11"]},
         ["EXACT SOLUTION"]),
    Case("two equations, decimals", [E2, 0.5, 0.25, 2, 1.5, -1, 0.75], {"X=": 2.5, "Y=": 3}, hides=["EXACT"]),
    Case("three equations", [E3, 1, 1, 1, 6, 0, 2, 5, -4, 2, 5, -1, 27], {"X=": 5, "Y=": 3, "Z=": -2}, ["1 SOLUTION"]),
    Case("three equations, fractions", [E3, 2, 1, 1, 1, 1, 3, 1, 2, 1, 1, 4, 3],
         {"X=": [-1 / 17, "-1/17"], "Y=": [8 / 17, "8/17"], "Z=": [11 / 17, "11/17"]}),
    Case("zero first coefficient", [E2, 0, 2, 6, 5, 1, 13], {"X=": 2, "Y=": 3}),
    Case("three equations need row swaps", [E3, 0, 0, 3, 9, 0, 2, 0, 4, 5, 0, 0, 5], {"X=": 1, "Y=": 2, "Z=": 3}),
    Case("parallel lines", [E2, 1, 2, 3, 2, 4, 7], shows=["NO SOLUTION"], hides=["INFINITELY"], kind="edge"),
    Case("same line", [E2, 1, 2, 3, 2, 4, 6], shows=["INFINITELY MANY"], hides=["NO SOLUTION"], kind="edge"),
    Case("same line written with thirds", [E2, "1/3", "2/3", 1, 1, 2, 3], shows=["INFINITELY MANY"], kind="edge"),
    Case("three planes, no common point", [E3, 1, 1, 1, 1, 1, 2, 3, 2, 2, 3, 4, 5], shows=["NO SOLUTION"], kind="edge"),
    Case("three planes, common line", [E3, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], shows=["INFINITELY MANY"],
         kind="edge"),
    Case("three equal planes", [E3, 1, 1, 1, 2, 3, 3, 3, 6, 7, 7, 7, 14], shows=["INFINITELY MANY"], kind="edge"),
    Case("three parallel planes", [E3, 1, 1, 1, 2, 3, 3, 3, 6, 7, 7, 7, 15], shows=["NO SOLUTION"], kind="edge"),
    Case("dependent rows with awkward numbers", [E3, -3, -4, -2, -2, -5, -7, -1, 3, -11, -15, -5, 0],
         shows=["NO SOLUTION"], kind="edge"),
    Case("nearly parallel but not quite", [E2, 1, 1, 2, 1, 1.000001, 2.000001], {"X=": 1, "Y=": 1}, kind="edge"),
    Case("all zeros", [E2, 0, 0, 0, 0, 0, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("zeros equal a number", [E2, 0, 0, 5, 1, 1, 2], shows=["NO SOLUTION"], kind="edge"),
    Case("complex number", [E2, 1, "𝑖", 1, 1, 1, 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number", [E2, 1, "1ᴇ40", 1, 1, 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [E2, 1, 1, 3, 1, -1, 1, "AGAIN", E3, 1, 0, 0, 4, 0, 1, 0, 5, 0, 0, 1, 6, "MAIN MENU"],
         {"X=": [2, 4], "Y=": [1, 5], "Z=": 6}),
]
