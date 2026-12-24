"""Simple Interest. Expected values were worked out by hand or from a formula here, not copied from the program."""
from ti.harness import Case

I, P, R, T = "INTEREST", "PRINCIPAL", "RATE", "TIME"
CASES = [
    Case("interest", [I, 500, 4, 3], {"INTEREST=": 60, "TOTAL BALANCE=": 560}, hides=["EXACT"]),
    Case("principal", [P, 60, 4, 3], {"PRINCIPAL=": 500, "TOTAL BALANCE=": 560}),
    Case("rate", [R, 60, 500, 3], {"RATE % /YR=": 4, "TOTAL BALANCE=": 560}),
    Case("time", [T, 60, 500, 4], {"YEARS=": 3, "TOTAL BALANCE=": 560}),
    Case("nine months", [I, 1200, 5.5, 0.75], {"INTEREST=": 49.5, "TOTAL BALANCE=": 1249.5}),
    Case("exact rate", [R, 10, 100, 3], {"RATE % /YR=": 10 / 3, "EXACT ANSWER=": "10/3"}),
    Case("zero rate", [I, 500, 0, 3], {"INTEREST=": 0, "TOTAL BALANCE=": 500}, kind="edge"),
    Case("no interest, zero time", [R, 0, 500, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("interest without a rate", [T, 5, 500, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("negative principal", [I, -500, 4, 3], shows=["USE 0 OR MORE"], kind="invalid"),
    Case("complex refused", [I, "𝑖", 4, 3], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge refused", [I, "1ᴇ50", 4, 3], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [I, 100, 1, 1, "AGAIN", P, 2, 1, 1, "MAIN MENU"], {"INTEREST=": 1, "PRINCIPAL=": 200}),
]
