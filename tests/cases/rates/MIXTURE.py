"""Mixture Solver. Expected values were worked out by hand or from a formula here, not copied from the program."""
from ti.harness import Case

PCT, PRICE = "PERCENT MIX", "PRICE MIX"
MIX, ADD, SPLIT = "FINAL MIX", "ADD TO REACH", "SPLIT A TOTAL"
CASES = [
    Case("two solutions", [PCT, MIX, 10, 20, 30, 40, 0], {"MIX PERCENT=": 35, "TOTAL AMOUNT=": 40, "PURE AMOUNT=": 14},
         hides=["EXACT"]),
    Case("three solutions, exact", [PCT, MIX, 1, 10, 1, 20, 1, 40, 0], {"MIX PERCENT=": 70 / 3, "PURE AMOUNT=": 0.7,
         "EXACT ANSWER=": "70/3"}),
    Case("coffee blend", [PRICE, MIX, 3, 12, 5, 8, 0], {"PRICE PER UNIT=": 9.5, "TOTAL AMOUNT=": 8, "TOTAL COST=": 76}),
    Case("add 50% to 20%", [PCT, ADD, 10, 20, 50, 30], {"ADD OF VALUE 2=": 5, "NEW TOTAL=": 15}),
    Case("add water", [PCT, ADD, 6, 25, 0, 10], {"ADD OF VALUE 2=": 9, "NEW TOTAL=": 15}),
    Case("split a total", [PCT, SPLIT, 40, 10, 30, 25], {"AMOUNT 1=": 10, "AMOUNT 2=": 30}),
    Case("split a price, exact", [PRICE, SPLIT, 10, 2, 5, 3], {"AMOUNT 1=": 20 / 3, "AMOUNT 2=": 10 / 3,
         "EXACT ANSWER=": "20/3"}),
    Case("pure ingredients", [PCT, MIX, 2, 0, 3, 100, 0], {"MIX PERCENT=": 60, "PURE AMOUNT=": 3}, kind="edge"),
    Case("already at the target", [PCT, ADD, 10, 20, 50, 20], {"ADD OF VALUE 2=": 0, "NEW TOTAL=": 10}, kind="edge"),
    Case("target equals the second value", [PCT, ADD, 10, 20, 50, 50], shows=["NO SOLUTION"], kind="edge"),
    Case("all the same", [PCT, ADD, 10, 20, 20, 20], shows=["INFINITELY MANY"], kind="edge"),
    Case("target out of reach", [PCT, ADD, 10, 20, 50, 60], shows=["NO SOLUTION", "BE BETWEEN THE"], kind="edge"),
    Case("split all to one side", [PCT, SPLIT, 40, 10, 30, 10], {"AMOUNT 1=": 40, "AMOUNT 2=": 0}, kind="edge"),
    Case("split above both", [PCT, SPLIT, 40, 10, 30, 35], shows=["NO SOLUTION"], kind="edge"),
    Case("split below both", [PCT, SPLIT, 40, 10, 30, 5], shows=["NO SOLUTION"], kind="edge"),
    Case("split of equal values", [PCT, SPLIT, 40, 10, 10, 10], shows=["INFINITELY MANY"], kind="edge"),
    Case("split of equal values, other target", [PCT, SPLIT, 40, 10, 10, 20], shows=["NO SOLUTION"], kind="edge"),
    Case("nothing mixed", [PCT, MIX, 0], shows=["ENTER AT LEAST"], kind="invalid"),
    Case("over 100 percent", [PCT, MIX, 5, 110], shows=["AMOUNTS MUST BE"], kind="invalid"),
    Case("target over 100", [PCT, ADD, 5, 10, 20, 110], shows=["AMOUNTS MUST BE"], kind="invalid"),
    Case("negative amount", [PCT, MIX, -5, 10], shows=["AMOUNTS MUST BE"], kind="invalid"),
    Case("no total", [PRICE, SPLIT, 0, 1, 2, 1.5], shows=["AMOUNTS MUST BE"], kind="invalid"),
    Case("complex amount", [PCT, MIX, "5𝑖", 10], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex target", [PCT, ADD, 1, 2, 3, "5𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge amount", [PCT, MIX, "1ᴇ40", 10], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny amount", [PCT, MIX, "1ᴇ⁻40", 10, 0], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("huge total", [PRICE, SPLIT, "1ᴇ40", 1, 2, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [PCT, ADD, 1, 0, 100, 50, "AGAIN", PRICE, SPLIT, 2, 1, 3, 2, "MAIN MENU"],
         {"ADD OF VALUE 2=": 1, "AMOUNT 1=": 1}),
]
