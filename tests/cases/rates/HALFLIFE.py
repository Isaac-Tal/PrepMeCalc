"""Doubling & Half-Life. Expected values were worked out by hand or from a formula here, not copied from the program."""
from math import log, sqrt

from ti.harness import Case

DBL, HALF = "DOUBLING TIME", "HALF-LIFE"
F, S, T, H, PCT = "FINAL AMOUNT", "START AMOUNT", "ELAPSED TIME", "DOUBLE/HALF", "PERIOD FROM %"
CASES = [
    Case("doubling amount", [DBL, F, 50, 12, 4], {"FINAL AMOUNT=": 400, "PERIODS PASSED=": 3}),
    Case("half-life amount", [HALF, F, 80, 10, 5], {"FINAL AMOUNT=": 20, "PERIODS PASSED=": 2}),
    Case("half a period", [DBL, F, 10, 1, 2], {"FINAL AMOUNT=": 10 * sqrt(2), "PERIODS PASSED=": 0.5}),
    Case("doubling start", [DBL, S, 400, 12, 4], {"START AMOUNT=": 50}),
    Case("half-life start", [HALF, S, 20, 10, 5], {"START AMOUNT=": 80}),
    Case("doubling elapsed", [DBL, T, 800, 100, 7], {"ELAPSED TIME=": 21, "PERIODS PASSED=": 3}),
    Case("carbon dating", [HALF, T, 30, 100, 5730], {"ELAPSED TIME=": 5730 * log(100 / 30) / log(2)}),
    Case("doubling period", [DBL, H, 800, 100, 21], {"DOUBLING TIME=": 7}),
    Case("half-life period", [HALF, H, 25, 100, 11], {"HALF-LIFE=": 5.5}),
    Case("doubling from 7%", [DBL, PCT, 7], {"DOUBLING TIME=": log(2) / log(1.07)}),
    Case("half-life from 7%", [HALF, PCT, 7], {"HALF-LIFE=": log(.5) / log(.93)}),
    Case("time 0", [HALF, F, 9, 0, 5], {"FINAL AMOUNT=": 9, "PERIODS PASSED=": 0}, kind="edge"),
    Case("no time has passed", [DBL, T, 9, 9, 5], {"ELAPSED TIME=": 0}, kind="edge"),
    Case("any period at time 0", [DBL, H, 9, 9, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("no change over time", [DBL, H, 9, 9, 4], shows=["NO SOLUTION"], kind="edge"),
    Case("change in no time", [DBL, H, 10, 9, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("doubling that shrinks", [DBL, T, 5, 10, 3], shows=["NO SOLUTION", "FINAL MUST BE", "ABOVE START"], kind="edge"),
    Case("half-life that grows", [HALF, H, 10, 5, 3], shows=["NO SOLUTION", "BELOW START"], kind="edge"),
    Case("decay of 100%", [HALF, PCT, 100], shows=["DECAY RATE MUST"], kind="invalid"),
    Case("growth of 100%", [DBL, PCT, 100], {"DOUBLING TIME=": 1}, kind="edge"),
    Case("vanishing rate", [HALF, PCT, "1ᴇ⁻9"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("zero rate", [DBL, PCT, 0], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("negative time", [DBL, F, 5, -1, 3], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("overflow", [DBL, F, 5, 1000, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("huge refused", [DBL, F, "1ᴇ40", 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("complex refused", [DBL, F, "𝑖", 1, 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [DBL, F, 1, 1, 1, "AGAIN", HALF, F, 1, 1, 1, "MAIN MENU"], {"FINAL AMOUNT=": [2, .5]}),
]
