"""Expected Value. Expected values were worked out by hand, not copied from the program."""
from math import sqrt

from ti.harness import Case

E, V, S = "EXPECTED VALUE=", "VARIANCE=", "STD DEV="

CASES = [
    Case("raffle", ["PROBABILITIES", 3, 0, 0.5, 10, 0.3, 20, 0.2], {E: 7, V: 61, S: sqrt(61)}, hides=["EXACT"]),
    Case("fair die", ["PROBABILITIES", 6] + [x for n in range(1, 7) for x in (n, "1/6")],
         {E: [3.5, "7/2"], V: 35 / 12, S: sqrt(35 / 12)}),
    Case("game with a loss", ["PROBABILITIES", 2, 5, "1/3", -4, "2/3"], {E: -1, V: 18}),
    Case("negative fraction", ["PROBABILITIES", 2, 1, "2/7", -1, "5/7"], {E: [-3 / 7, "-3/7"], V: 40 / 49}),
    Case("counts", ["COUNTS", 3, 1, 4, 2, 5, 6, 1], {E: 2, V: 2}),
    Case("counts with a fraction", ["COUNTS", 2, 3, 2, 8, 1], {E: [14 / 3, "14/3"], V: 50 / 9}),
    Case("probabilities that need scaling", ["COUNTS", 2, 10, 0.3, 20, 0.3], {E: 15, V: 25}),
    Case("run again", ["COUNTS", 1, 4, 2, "AGAIN", "COUNTS", 1, 5, 3, "MAIN MENU"], {E: [4, 5], S: [0, 0]}),
    Case("leave from the first menu", ["COUNTS", 1, 4, 2, "AGAIN", "MAIN MENU"], {E: 4}, kind="edge"),
    Case("fair game cancels to zero", ["PROBABILITIES", 3, 0.7, "1/3", -0.3, "1/3", -0.4, "1/3"], {E: 0},
         hides=["EXACT"], kind="edge"),
    Case("one certain outcome", ["PROBABILITIES", 1, "1/7", 1], {E: [1 / 7, "1/7"], V: 0, S: 0}, kind="edge"),
    Case("same value three times", ["COUNTS", 3, 0.1, 1, 0.1, 1, 0.1, 1], {E: [0.1, "1/10"], V: 0}, kind="edge"),
    Case("large values", ["PROBABILITIES", 2, 1000000, 0.001, -0.37, 0.999], {E: 1000 - 0.36963}, kind="edge"),
    Case("probabilities do not add to 1", ["PROBABILITIES", 2, 1, 0.5, 2, 0.4], {"YOURS ADD TO": 0.9},
         ["MUST ADD TO 1."], kind="invalid"),
    Case("bad row is asked again", ["PROBABILITIES", 2, 1, 1.5, 1, -0.5, 1, "𝑖", "2𝑖", 0.5, 1, 0.5, 3, 0.5], {E: 2},
         ["NOT VALID, ENTER"], kind="invalid"),
    Case("negative count is asked again", ["COUNTS", 1, 2, -3, "1ᴇ50", 3, 2, 3], {E: 2}, ["NOT VALID, ENTER"],
         kind="invalid"),
    Case("all counts zero", ["COUNTS", 2, 5, 0, 6, 0], shows=["ALL COUNTS ARE 0"], kind="invalid"),
    Case("no outcomes", ["COUNTS", 0], shows=["USE A WHOLE"], kind="invalid"),
    Case("too many outcomes", ["COUNTS", 100], shows=["USE A WHOLE"], kind="invalid"),
    Case("decimal number of outcomes", ["COUNTS", 2.5], shows=["USE A WHOLE"], kind="invalid"),
    Case("complex number of outcomes", ["COUNTS", "𝑖"], shows=["USE A WHOLE"], kind="invalid"),
]
