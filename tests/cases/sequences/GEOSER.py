"""Geometric Series. Expected values come from adding the terms or from A1/(1-R), not from the program."""
from fractions import Fraction

from ti.harness import Case


def total(a, r, n):
    """Add the terms one by one, exactly."""
    a, r = Fraction(a), Fraction(r)
    return float(sum(a * r ** k for k in range(n)))


CASES = [
    Case("finite sum", ["FINITE SUM", 3, 2, 10], {"SUM=": 3069}, hides=["EXACT"]),
    Case("alternating finite sum", ["FINITE SUM", 5, -3, 6], {"SUM=": -910}),
    Case("fraction ratio", ["FINITE SUM", 2, "1/3", 3], {"SUM=": [26 / 9, "26/9"]}, ["EXACT VALUE"]),
    Case("savings plan", ["FINITE SUM", 100, 1.05, 20], {"SUM=": total(100, "1.05", 20)}),
    Case("R=1", ["FINITE SUM", 7, 1, 12], {"SUM=": 84}, kind="edge"),
    Case("R=-1", ["FINITE SUM", 7, -1, 12, "AGAIN", "FINITE SUM", 7, -1, 13], {"SUM=": [0, 7]}, kind="edge"),
    Case("R=0", ["FINITE SUM", 7, 0, 12], {"SUM=": 7}, kind="edge"),
    Case("one term", ["FINITE SUM", 7, 5, 1], {"SUM=": 7}, kind="edge"),
    Case("R very close to 1", ["FINITE SUM", 1, 1.0000000001, 1000], {"SUM=": total(1, "1.0000000001", 1000)},
         kind="edge"),
    Case("infinite sum", ["INFINITE SUM", 12, 0.25], {"SUM=": 16}, ["CONVERGES"]),
    Case("infinite sum, negative ratio", ["INFINITE SUM", 5, "-2/3"], {"SUM=": 3}, ["CONVERGES"]),
    Case("infinite sum with a fraction", ["INFINITE SUM", 1, "3/10"], {"SUM=": [10 / 7, "10/7"]}),
    Case("diverges", ["INFINITE SUM", 5, 2], shows=["NO FINITE SUM"], hides=["SUM="], kind="edge"),
    Case("R=1 and R=-1 diverge", ["INFINITE SUM", 5, 1, "AGAIN", "INFINITE SUM", 5, -1], shows=["NO FINITE SUM"],
         hides=["SUM="], kind="edge"),
    Case("all terms 0", ["INFINITE SUM", 0, 3], {"SUM=": 0}, kind="edge"),
    Case("first term from infinite sum", ["A1 FROM SUM", 20, 0.4], {"A1=": 12}),
    Case("first term, diverges", ["A1 FROM SUM", 20, -1.5], shows=["NO FINITE SUM"], hides=["A1="]),
    Case("ratio from infinite sum", ["R FROM SUM", 12, 4], {"R=": [2 / 3, "2/3"]}),
    Case("negative ratio from infinite sum", ["R FROM SUM", 8, 12], {"R=": [-0.5, "-1/2"]}),
    Case("no ratio works", ["R FROM SUM", 5, 10, "AGAIN", "R FROM SUM", 0, 10, "AGAIN", "R FROM SUM", -5, 2],
         shows=["NO SOLUTION"], hides=["R="], kind="edge"),
    Case("ratio with A1=0", ["R FROM SUM", 0, 0, "AGAIN", "R FROM SUM", 5, 0],
         shows=["INFINITELY MANY", "NO SOLUTION"], kind="edge"),
    Case("N refused", ["FINITE SUM", 1, 2, 0, "AGAIN", "FINITE SUM", 1, 2, 3.5], shows=["N MUST BE WHOLE,"],
         hides=["SUM="], kind="invalid"),
    Case("sum too large", ["FINITE SUM", 1, 10, 200], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("huge inputs refused", ["FINITE SUM", "1ᴇ99", 2, 5, "AGAIN", "INFINITE SUM", "1ᴇ99", 0.5, "AGAIN",
         "A1 FROM SUM", "1ᴇ99", 0.5, "AGAIN", "R FROM SUM", "1ᴇ⁻99", "1ᴇ20"], shows=["NUMBERS ARE TOO"],
         hides=["SUM IS"], kind="invalid"),
    Case("complex refused in each tool", ["FINITE SUM", 1, "𝑖", 3, "AGAIN", "INFINITE SUM", "𝑖", 0.5, "AGAIN",
         "A1 FROM SUM", 1, "𝑖", "AGAIN", "R FROM SUM", "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again, then main menu", ["FINITE SUM", 1, 2, 5, "AGAIN", "INFINITE SUM", 1, 0.5, "MAIN MENU"],
         {"SUM=": [31, 2]}),
]
