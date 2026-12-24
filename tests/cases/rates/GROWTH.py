"""Exponential Growth & Decay. Expected values were worked out by hand or from a formula here, not copied from the program."""
from math import log

from ti.harness import Case

F, S, R, T = "FINAL VALUE", "START VALUE", "RATE", "TIME"
CASES = [
    Case("growth", [F, 100, 10, 2], {"FINAL VALUE=": 121, "GROWTH FACTOR=": 1.1}),
    Case("decay", [F, 800, -50, 3], {"FINAL VALUE=": 100, "GROWTH FACTOR=": 0.5}),
    Case("start", [S, 242, 10, 2], {"START VALUE=": 200}),
    Case("growth rate", [R, 121, 100, 2], {"RATE %=": 10, "GROWTH FACTOR=": 1.1}, ["GROWTH"]),
    Case("decay rate", [R, 25, 100, 2], {"RATE %=": -50, "GROWTH FACTOR=": 0.5}, ["DECAY"]),
    Case("time", [T, 200, 100, 7], {"TIME=": log(2) / log(1.07)}, hides=["NEGATIVE"]),
    Case("decay time", [T, 10, 80, -50], {"TIME=": 3}),
    Case("fractional time", [F, 50, 3, 2.5], {"FINAL VALUE=": 50 * 1.03 ** 2.5}),
    Case("negative start value", [F, -100, 10, 2], {"FINAL VALUE=": -121}, kind="edge"),
    Case("time before the start", [T, 50, 100, 100], {"TIME=": -1}, ["BEFORE THE START"], kind="edge"),
    Case("time 0", [F, 9, 5, 0], {"FINAL VALUE=": 9}, kind="edge"),
    Case("start 0", [F, 0, 5, 3], {"FINAL VALUE=": 0}, kind="edge"),
    Case("rate with no change", [R, 5, 5, 3], {"RATE %=": 0, "GROWTH FACTOR=": 1}, kind="edge"),
    Case("any rate works at time 0", [R, 5, 5, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("no rate works at time 0", [R, 6, 5, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("any time works at rate 0", [T, 5, 5, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("no time works at rate 0", [T, 6, 5, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("all zero", [T, 0, 0, 5], shows=["INFINITELY MANY"], kind="edge"),
    Case("growth from zero", [T, 5, 0, 5], shows=["NO SOLUTION"], kind="edge"),
    Case("sign change", [R, -5, 5, 2], shows=["NO SOLUTION"], kind="edge"),
    Case("rate -100", [F, 5, -100, 2], shows=["RATE MUST BE"], kind="invalid"),
    Case("overflow", [F, 5, 100, 5000], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("rate overflow", [R, "1ᴇ20", 1, ".01"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("huge refused", [F, "1ᴇ40", 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("complex refused", [F, "1+𝑖", 1, 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [F, 1, 100, 1, "AGAIN", S, 4, 100, 1, "MAIN MENU"], {"FINAL VALUE=": 2, "START VALUE=": 2}),
]
