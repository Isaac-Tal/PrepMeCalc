"""Permutations & Combinations. Expected values come from Python's exact integers."""
from math import comb, factorial, perm

from ti.harness import Case

P, C, F, R = "NPR: ORDERED", "NCR: UNORDERED", "FACTORIAL N!", "N^R: REPEATS"

CASES = [
    Case("permutation", [P, 10, 3], {"N NPR R=": 720}, hides=["EXACT", "ROUNDED"]),
    Case("combination", [C, 10, 3], {"N NCR R=": 120}),
    Case("poker hands", [C, 52, 5], {"N NCR R=": 2598960}),
    Case("factorial", [F, 7], {"N! IS": 5040}),
    Case("repeats allowed", [R, 10, 4], {"N^R=": 10000}),
    Case("all digits shown", [F, 15], {"N! IS": [1307674368000, "1307674368000"]}, ["EXACT ANSWER"]),
    Case("large permutation in full", [P, 20, 9], {"N NPR R=": [60949324800, "60949324800"]}),
    Case("large combination in full", [C, 45, 20], {"N NCR R=": [3169870830126, "3169870830126"]}),
    Case("large power in full", [R, 7, 15], {"N^R=": [7 ** 15, "4747561509943"]}),
    Case("rounded result", [F, 20], {"N! IS": factorial(20)}, ["(ROUNDED)"], ["EXACT"]),
    Case("run again", [P, 5, 2, "AGAIN", C, 5, 2, "MAIN MENU"], {"N NPR R=": 20, "N NCR R=": 10}),
    Case("leave from the first menu", [F, 3, "AGAIN", "MAIN MENU"], {"N! IS": 6}, kind="edge"),
    Case("choose none", [C, 8, 0], {"N NCR R=": 1}, kind="edge"),
    Case("choose all", [C, 8, 8], {"N NCR R=": 1}, kind="edge"),
    Case("arrange none of none", [P, 0, 0], {"N NPR R=": 1}, kind="edge"),
    Case("zero factorial", [F, 0], {"N! IS": 1}, kind="edge"),
    Case("largest factorial", [F, 69], {"N! IS": factorial(69)}, ["(ROUNDED)"], kind="edge"),
    Case("factorial too large", [F, 70], shows=["TOO LARGE FOR", "LARGEST IS 69!"], kind="edge"),
    Case("near the largest combination", [C, 330, 165], {"N NCR R=": comb(330, 165)}, kind="edge", max_steps=3000),
    Case("combination too large", [C, 1000, 500], shows=["TOO LARGE FOR"], hides=["69"], kind="edge", max_steps=3000),
    Case("choose almost all of many", [C, 1000000, 999998], {"N NCR R=": [499999500000, "499999500000"]}, kind="edge"),
    Case("near the largest permutation", [P, 100, 53], {"N NPR R=": perm(100, 53)}, kind="edge"),
    Case("permutation too large", [P, 100, 60], shows=["TOO LARGE FOR"], kind="edge"),
    Case("more chosen than items", [P, 3, 5], {"N NPR R=": 0}, ["R IS MORE THAN N"], kind="edge"),
    Case("more chosen than items, unordered", [C, 0, 2], {"N NCR R=": 0}, ["R IS MORE THAN N"], kind="edge"),
    Case("zero to the zero", [R, 0, 0], {"N^R=": 1}, kind="edge"),
    Case("nothing to choose from", [R, 0, 4], {"N^R=": 0}, kind="edge"),
    Case("one item repeated", [R, 1, 5000], {"N^R=": 1}, kind="edge"),
    Case("power too large", [R, 10, 100], shows=["TOO LARGE FOR"], kind="edge"),
    Case("huge input", [C, "1ᴇ10", 2], shows=["TOO LARGE FOR"], kind="invalid"),
    Case("decimal", [P, 5.5, 2], shows=["USE WHOLE"], kind="invalid"),
    Case("negative", [C, 5, -2], shows=["USE WHOLE"], kind="invalid"),
    Case("negative factorial", [F, -1], shows=["USE WHOLE"], kind="invalid"),
    Case("complex", [R, "3+𝑖", 2], shows=["USE WHOLE"], kind="invalid"),
]
