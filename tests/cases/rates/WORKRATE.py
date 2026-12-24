"""Combined Work. Expected values were worked out by hand or from a formula here, not copied from the program."""
from ti.harness import Case

ALL, ONE = "TIME TOGETHER", "ONE WORKER"
CASES = [
    Case("3 and 6 hours", [ALL, 3, 6, 0], {"TIME TOGETHER=": 2, "OF TIME=": 0.5}, hides=["EXACT"]),
    Case("4 and 5 hours", [ALL, 4, 5, 0], {"TIME TOGETHER=": 20 / 9, "OF TIME=": 0.45, "EXACT ANSWER=": "20/9"}),
    Case("three workers", [ALL, 2, 3, 7, 0], {"TIME TOGETHER=": 42 / 41, "EXACT ANSWER=": "42/41"}),
    Case("decimal times", [ALL, 1.5, 2.5, 0], {"TIME TOGETHER=": 0.9375}),
    Case("second pipe", [ONE, 2, 3, 0], {"WORKER ALONE=": 6}, hides=["NEGATIVE"]),
    Case("third worker, exact", [ONE, 2, 5, 7, 0], {"WORKER ALONE=": 70 / 11, "EXACT ANSWER=": "70/11"}),
    Case("tank with a drain", [ALL, 4, -6, 0], {"TIME TOGETHER=": 12}),
    Case("one worker only", [ALL, 9, 0], {"TIME TOGETHER=": 9}, kind="edge"),
    Case("the unknown is a drain", [ONE, 6, 4, 0], {"WORKER ALONE=": -12}, ["NEGATIVE MEANS A", "DRAIN"], kind="edge"),
    Case("drain keeps up", [ALL, 3, 6, -2, 0], shows=["NO SOLUTION", "THE JOB NEVER"], kind="edge"),
    Case("drain wins", [ALL, 5, -3, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("others need no help", [ONE, 2, 3, 6, 0], shows=["NO SOLUTION", "THE OTHERS TAKE"], kind="edge"),
    Case("six workers", [ALL, 10, 11, 12, 13, 14, 15, 0],
         {"TIME TOGETHER=": 1 / sum(1 / t for t in range(10, 16))}, kind="edge"),
    Case("large whole numbers", [ALL, 999983, 999979, 0], {"TIME TOGETHER=": 1 / (1 / 999983 + 1 / 999979)},
         hides=["EXACT"], kind="edge"),
    Case("nobody works", [ALL, 0], shows=["ENTER AT LEAST"], kind="invalid"),
    Case("no time together", [ONE, 0], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("complex together", [ONE, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge together", [ONE, "1ᴇ30"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("complex worker", [ALL, 2, "3𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge worker", [ALL, 2, "1ᴇ40"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny worker", [ALL, 2, "1ᴇ⁻40"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [ONE, 2, 3, 0, "AGAIN", ALL, 2, 2, 0, "MAIN MENU"], {"WORKER ALONE=": 6, "TIME TOGETHER=": 1}),
]
