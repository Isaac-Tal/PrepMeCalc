"""Binomial Probability. Expected values are sums of exact fractions."""
from fractions import Fraction
from math import comb, sqrt

from ti.harness import Case


def chance(n, p, j, k):
    p = Fraction(p)
    return float(sum(comb(n, x) * p ** x * (1 - p) ** (n - x) for x in range(j, k + 1)))


CASES = [
    Case("exactly", ["EXACTLY K", 5, 0.5, 2], {"P(X=K)=": [0.3125, "5/16"], "MEAN=": 2.5, "STD DEV=": sqrt(1.25)}),
    Case("at most", ["AT MOST K", 4, "1/3", 1], {"P(X≤K)=": [48 / 81, "16/27"], "MEAN=": 4 / 3}),
    Case("at least one six", ["AT LEAST K", 4, "1/6", 1], {"P(X≥K)=": [671 / 1296, "671/1296"]}),
    Case("fewer than", ["FEWER THAN K", 10, 0.3, 3], {"P(X<K)=": chance(10, "0.3", 0, 2)}, hides=["EXACT"]),
    Case("more than", ["MORE THAN K", 20, 0.25, 7], {"P(X>K)=": chance(20, "0.25", 8, 20)}),
    Case("range", ["FROM J TO K", 6, 0.5, 2, 4], {"P(J≤X≤K)=": [50 / 64, "25/32"]}),
    Case("range typed backwards", ["FROM J TO K", 6, 0.5, 4, 2], {"P(J≤X≤K)=": [50 / 64, "25/32"]}),
    Case("many trials", ["AT MOST K", 500, 0.4, 210], {"P(X≤K)=": chance(500, "0.4", 0, 210), "MEAN=": 200}),
    Case("run again", ["EXACTLY K", 2, 0.5, 1, "AGAIN", "EXACTLY K", 2, 0.5, 2, "MAIN MENU"],
         {"P(X=K)=": [0.5, "1/2", 0.25, "1/4"]}),
    Case("small tail keeps its digits", ["AT LEAST K", 40, 0.1, 25], {"P(X≥K)=": chance(40, "0.1", 25, 40)}, kind="edge"),
    Case("most trials allowed", ["EXACTLY K", 998, 0.5, 499], {"P(X=K)=": chance(998, "0.5", 499, 499)}, kind="edge"),
    Case("more successes than trials", ["EXACTLY K", 3, 0.5, 4], {"P(X=K)=": 0}, hides=["EXACT"], kind="edge"),
    Case("at least more than all", ["AT LEAST K", 3, 0.5, 4], {"P(X≥K)=": 0}, kind="edge"),
    Case("more than all", ["MORE THAN K", 3, 0.5, 3], {"P(X>K)=": 0}, kind="edge"),
    Case("at most more than all", ["AT MOST K", 3, 0.5, 8], {"P(X≤K)=": 1}, kind="edge"),
    Case("fewer than zero", ["FEWER THAN K", 3, 0.5, 0], {"P(X<K)=": 0}, kind="edge"),
    Case("never succeeds", ["EXACTLY K", 3, 0, 0], {"P(X=K)=": 1, "MEAN=": 0, "STD DEV=": 0}, kind="edge"),
    Case("always succeeds", ["FEWER THAN K", 3, 1, 3], {"P(X<K)=": 0, "MEAN=": 3, "STD DEV=": 0}, kind="edge"),
    Case("P above 1", ["EXACTLY K", 3, 1.2, 2], shows=["P MUST BE FROM"], kind="invalid"),
    Case("negative P", ["EXACTLY K", 3, -0.2, 2], shows=["P MUST BE FROM"], kind="invalid"),
    Case("no trials", ["EXACTLY K", 0, 0.5, 0], shows=["N MUST BE A"], kind="invalid"),
    Case("too many trials", ["EXACTLY K", 999, 0.5, 2], shows=["N MUST BE A"], kind="invalid"),
    Case("decimal trials", ["EXACTLY K", 3.5, 0.5, 2], shows=["N MUST BE A"], kind="invalid"),
    Case("decimal successes", ["AT MOST K", 3, 0.5, 1.5], shows=["SUCCESSES MUST"], kind="invalid"),
    Case("negative successes", ["FROM J TO K", 3, 0.5, -1, 2], shows=["SUCCESSES MUST"], kind="invalid"),
    Case("complex P", ["EXACTLY K", 3, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
]
