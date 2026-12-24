"""Percentage Toolkit. Expected values were worked out by hand or from a formula here, not copied from the program."""
from ti.harness import Case

OF, RATE, WHOLE, RISE, DROP = "P% OF A", "A IS ?% OF B", "A IS P% OF ?", "UNDO INCREASE", "UNDO DECREASE"
CASES = [
    Case("20% of 85", [OF, 20, 85], {"P% OF A=": 17, "A PLUS P%=": 102, "A MINUS P%=": 68}, hides=["EXACT"]),
    Case("over 100 percent", [OF, 250, 12], {"P% OF A=": 30, "A PLUS P%=": 42, "A MINUS P%=": -18}),
    Case("18 of 24", [RATE, 18, 24], {"PERCENT=": 75}, hides=["EXACT"]),
    Case("1 of 3 has an exact form", [RATE, 1, 3], {"PERCENT=": 100 / 3, "EXACT ANSWER=": "100/3"}),
    Case("decimals still give an exact form", [RATE, 1.5, 3.5], {"PERCENT=": 300 / 7, "EXACT ANSWER=": "300/7"}),
    Case("45 is 60% of 75", [WHOLE, 60, 45], {"WHOLE=": 75}),
    Case("price before 8% tax", [RISE, 8, 54], {"ORIGINAL=": 50, "CHANGE=": 4}),
    Case("price before 30% off", [DROP, 30, 63], {"ORIGINAL=": 90, "CHANGE=": -27}),
    Case("before 10% rise, exact", [RISE, 10, 100], {"ORIGINAL=": 1000 / 11, "CHANGE=": 100 / 11,
         "EXACT ANSWER=": "1000/11"}),
    Case("negative amount", [OF, 10, -50], {"P% OF A=": -5, "A PLUS P%=": -55, "A MINUS P%=": -45}),
    Case("zero percent of", [OF, 0, 9], {"P% OF A=": 0, "A PLUS P%=": 9, "A MINUS P%=": 9}, kind="edge"),
    Case("large fraction has no exact page", [RATE, 1, 99991], {"PERCENT=": 100 / 99991}, hides=["EXACT"], kind="edge"),
    Case("0 is ?% of 0", [RATE, 0, 0], shows=["INFINITELY MANY", "SOLUTIONS"], kind="edge"),
    Case("5 is ?% of 0", [RATE, 5, 0], shows=["NO SOLUTION"], hides=["INFINITELY"], kind="edge"),
    Case("5 is 0% of ?", [WHOLE, 0, 5], shows=["NO SOLUTION"], kind="edge"),
    Case("100% off leaving 0", [DROP, 100, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("100% off leaving 7", [DROP, 100, 7], shows=["NO SOLUTION"], kind="edge"),
    Case("drop over 100%", [DROP, 120, 7], shows=["PERCENT MUST BE"], kind="invalid"),
    Case("negative rise", [RISE, -5, 7], shows=["PERCENT MUST BE"], kind="invalid"),
    Case("complex refused", [OF, "2𝑖", 7], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge refused", [OF, 5, "1ᴇ60"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny refused", [RATE, 5, "1ᴇ⁻60"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [OF, 50, 8, "AGAIN", RATE, 1, 4, "MAIN MENU"], {"P% OF A=": 4, "PERCENT=": 25}),
]
