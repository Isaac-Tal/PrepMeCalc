"""Margin of Error. Critical values are the published 1.959963985 (95%), 1.644853627 (90%) and 2.575829304 (99%)."""
from math import sqrt

from ti.harness import Case

N, P, S, I = "FROM A COUNT", "FROM A PERCENT", "SAMPLE SIZE", "FROM INTERVAL"
Z90, Z95, Z99 = 1.644853627, 1.959963985, 2.575829304
E1 = 100 * Z95 * sqrt(0.6 * 0.4 / 1000)
E2 = 100 * Z90 * sqrt(0.25 / 400)
E3 = 100 * Z99 * sqrt(0.5 * 0.5 / 100)
E4 = 100 * Z95 * sqrt(0.1 * 0.9 / 20)

CASES = [
    Case("poll by count", [N, 1000, 600, 95], {"SAMPLE %=": 60, "MARGIN (+/-%)=": E1, "LOW=": 60 - E1, "HIGH=": 60 + E1},
         ["ASSUMES A RANDOM"], ["WARNING"], tol=1e-8),
    Case("poll by percent", [P, 400, 50, 90], {"SAMPLE %=": 50, "MARGIN (+/-%)=": E2, "LOW=": 50 - E2, "HIGH=": 50 + E2},
         hides=["WARNING"], tol=1e-8),
    Case("99 percent confidence", [N, 100, 50, 99], {"MARGIN (+/-%)=": E3}, tol=1e-8),
    # (1.959964/0.03)²/4 = 1067.07 and (1.959964/0.05)²/4 = 384.15
    Case("sample size, 3 points", [S, 3, 95, 50], {"SAMPLE SIZE=": 1068}),
    Case("sample size, 5 points", [S, 5, 95, 50], {"SAMPLE SIZE=": 385}),
    # .2*.8*(1.644854/.04)² = 270.55
    Case("sample size with a guess", [S, 4, 90, 20], {"SAMPLE SIZE=": 271}),
    Case("from an interval", [I, 42, 49], {"SAMPLE %=": 45.5, "MARGIN (+/-%)=": 3.5}),
    Case("few successes: warned and cut at 0", [N, 20, 2, 95], {"MARGIN (+/-%)=": E4, "LOW=": 0, "HIGH=": 10 + E4},
         ["WARNING: UNDER"], tol=1e-8, kind="edge"),
    Case("exactly 10 is enough", [N, 100, 90, 95], {"SAMPLE %=": 90}, hides=["WARNING"], kind="edge"),
    Case("nobody said yes", [N, 50, 0, 95], {"SAMPLE %=": 0, "MARGIN (+/-%)=": 0}, ["WARNING: UNDER"], kind="edge"),
    Case("everybody said yes", [P, 50, 100, 95], {"HIGH=": 100}, ["WARNING: UNDER"], kind="edge"),
    Case("interval of width 0", [I, 30, 30], {"MARGIN (+/-%)=": 0}, kind="edge"),
    Case("bad sample size", [N, 10.5, 2, 95], shows=["SAMPLE SIZE MUST"], kind="invalid"),
    Case("sample size 0", [P, 0, 50, 95], shows=["SAMPLE SIZE MUST"], kind="invalid"),
    Case("count over sample size", [N, 10, 11, 95], shows=["COUNT MUST BE"], kind="invalid"),
    Case("fraction count", [N, 10, 1.5, 95], shows=["COUNT MUST BE"], kind="invalid"),
    Case("percent over 100", [P, 10, 101, 95], shows=["PERCENT MUST BE"], kind="invalid"),
    Case("confidence 100", [P, 10, 50, 100], shows=["CONFIDENCE MUST"], kind="invalid"),
    Case("confidence typed as a decimal", [S, 3, ".95", 50], shows=["CONFIDENCE MUST"], kind="invalid"),
    Case("margin 0", [S, 0, 95, 50], shows=["MARGIN MUST BE"], kind="invalid"),
    Case("expected percent 0", [S, 3, 95, 0], shows=["PERCENT MUST BE"], kind="invalid"),
    Case("interval reversed", [I, 60, 40], shows=["LOW MUST NOT BE"], kind="invalid"),
    Case("interval over 100", [I, 60, 140], shows=["PERCENT MUST BE"], kind="invalid"),
    Case("complex sample size", [N, "𝑖", 1, 95], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex margin", [S, "𝑖", 95, 50], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex interval", [I, "𝑖", 40], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [I, 10, 20, "AGAIN", I, 20, 40, "MAIN MENU"], {"MARGIN (+/-%)=": [5, 10]}),
]
