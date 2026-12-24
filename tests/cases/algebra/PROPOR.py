"""Proportion Solver. Answers from cross multiplication by hand."""
from ti.harness import Case

CASES = [
    Case("find A", ["FIND A", 4, 9, 12], {"A=": 3}, hides=["EXACT"]),
    Case("find B", ["FIND B", 3, 9, 12], {"B=": 4}),
    Case("find C", ["FIND C", 2, 3, 7], {"C=": [14 / 3, "14/3"]}, ["EXACT ANSWER"]),
    Case("find D", ["FIND D", 5, 8, 7], {"D=": [11.2, "56/5"]}),
    Case("decimals", ["FIND C", 1.5, 2.5, 10], {"C=": 6}),
    Case("negative", ["FIND D", -2, 3, 8], {"D=": -12}),
    Case("equal ratios", ["CHECK IF EQUAL", 6, 9, 10, 15], {"A*D=": 90, "B*C=": 90}, ["EQUAL RATIOS"], ["NOT"]),
    Case("unequal ratios", ["CHECK IF EQUAL", 2, 3, 3, 4], {"A*D=": 8, "B*C=": 9}, ["NOT EQUAL"], ["EQUAL RATIOS"]),
    Case("equal ratios with thirds", ["CHECK IF EQUAL", "1/3", 1, 7, 21], shows=["EQUAL RATIOS"], kind="edge"),
    Case("equal zero ratios", ["CHECK IF EQUAL", 0, 1, 0, 2], shows=["EQUAL RATIOS"], kind="edge"),
    Case("answer 0", ["FIND A", 4, 0, 12], {"A=": 0}, kind="edge"),
    Case("zero top, any B", ["FIND B", 0, 0, 5], shows=["INFINITELY MANY"], hides=["NO S"], kind="edge"),
    Case("no B works", ["FIND B", 0, 3, 5], shows=["NO SOLUTION"], kind="edge"),
    Case("no D works", ["FIND D", 3, 5, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("zero denominator", ["FIND A", 0, 3, 5], shows=["B AND D CANNOT"], kind="invalid"),
    Case("complex number", ["FIND A", 1, "𝑖", 5], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number", ["FIND A", 1, "1ᴇ80", 5], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", ["FIND A", 1, 2, 1, "AGAIN", "FIND D", 1, 2, 3, "MAIN MENU"], {"A=": 2, "D=": 6}),
]
