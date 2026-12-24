"""Ratio Solver. Expected values were worked out by hand or from a formula here, not copied from the program."""
from ti.harness import Case

SIMPLE, SOLVE, SPLIT = "SIMPLIFY A:B", "SOLVE A:B=C:X", "SPLIT A TOTAL"
CASES = [
    Case("24 to 36", [SIMPLE, 24, 36], {"SIMPLEST A=": 2, "SIMPLEST B=": 3, "A/B=": 2 / 3}),
    Case("decimals", [SIMPLE, 0.75, 1.25], {"SIMPLEST A=": 3, "SIMPLEST B=": 5, "A/B=": 0.6}),
    Case("solve", [SOLVE, 3, 4, 15], {"X=": 20}, hides=["EXACT"]),
    Case("solve, exact", [SOLVE, 3, 5, 7], {"X=": 35 / 3, "EXACT ANSWER=": "35/3"}),
    Case("split 120 by 3 to 5", [SPLIT, 120, 3, 5, 0], {"SHARE 1=": 45, "SHARE 2=": 75}, hides=["EXACT"]),
    Case("angles 2 to 3 to 4", [SPLIT, 180, 2, 3, 4, 0], {"SHARE 1=": 40, "SHARE 2=": 60, "SHARE 3=": 80}),
    Case("split 100 by 1 to 2", [SPLIT, 100, 1, 2, 0], {"SHARE 1=": [100 / 3, "100/3"], "SHARE 2=": [200 / 3, "200/3"]},
         ["EXACT SHARES"]),
    Case("four parts, two pages", [SPLIT, 22, 1, 2, 3, 5, 0], {"SHARE 1=": 2, "SHARE 2=": 4, "SHARE 3=": 6,
         "SHARE 4=": 10}),
    Case("nine parts need no 0", [SPLIT, 10, *range(1, 10)], {f"SHARE {i}=": [10 * i / 45] * 2 if i % 9 == 0 else
         [10 * i / 45, f"{2 * i // (3 if i % 3 == 0 else 1)}/{9 // (3 if i % 3 == 0 else 1)}"] for i in range(1, 10)},
         kind="edge"),
    Case("cannot be whole", [SIMPLE, "√(2)", 2], {"A/B=": 2 ** .5 / 2}, ["CANNOT WRITE IN"], kind="edge"),
    Case("decimal parts", [SPLIT, 10, 0.5, 2, 0], {"SHARE 1=": 2, "SHARE 2=": 8}, kind="edge"),
    Case("large split has no exact page", [SPLIT, 1000000, 1, 2, 0], {"SHARE 1=": 1e6 / 3, "SHARE 2=": 2e6 / 3},
         hides=["EXACT"], kind="edge"),
    Case("zero term", [SIMPLE, 0, 4], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("negative term", [SOLVE, 1, -4, 2], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("one part", [SPLIT, 10, 3, 0], shows=["ENTER 2 TO 9"], kind="invalid"),
    Case("negative part", [SPLIT, 10, 3, -1], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("zero total", [SPLIT, 0], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("complex total", [SPLIT, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge total", [SPLIT, "1ᴇ40"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("complex part", [SPLIT, 5, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge part", [SPLIT, 5, "1ᴇ40"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("complex term", [SIMPLE, "𝑖", 2], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge term", [SIMPLE, "1ᴇ40", 2], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [SOLVE, 1, 2, 3, "AGAIN", SPLIT, 4, 1, 1, 0, "MAIN MENU"], {"X=": 6, "SHARE 1=": 2,
         "SHARE 2=": 2}),
]
