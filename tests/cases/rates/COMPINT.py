"""Compound Interest. Expected values were worked out by hand or from a formula here, not copied from the program."""
from math import exp, expm1, log, log1p

from ti.harness import Case

PER, CON = "PERIODIC", "CONTINUOUS"
A, P, R, T = "BALANCE", "PRINCIPAL", "RATE", "TIME"
CASES = [
    Case("yearly", [PER, 1, A, 1000, 10, 2], {"BALANCE=": 1210, "INTEREST=": 210, "YEARLY YIELD %=": 10}),
    Case("monthly", [PER, 12, A, 1500, 4.3, 6], {"BALANCE=": 1500 * (1 + .043 / 12) ** 72,
         "YEARLY YIELD %=": 100 * ((1 + .043 / 12) ** 12 - 1)}),
    Case("daily", [PER, 365, A, 2000, 5, 10], {"BALANCE=": 2000 * exp(3650 * log1p(.05 / 365))}),
    Case("quarterly principal", [PER, 4, P, 5000, 6, 3], {"PRINCIPAL=": 5000 / 1.015 ** 12,
         "INTEREST=": 5000 - 5000 / 1.015 ** 12}),
    Case("yearly rate", [PER, 1, R, 1210, 1000, 2], {"RATE % /YR=": 10, "INTEREST=": 210}),
    Case("daily rate", [PER, 365, R, 1100, 1000, 2], {"RATE % /YR=": 36500 * expm1(log(1.1) / 730)}),
    Case("quarterly time", [PER, 4, T, 2000, 1000, 8], {"YEARS=": log(2) / (4 * log(1.02)), "INTEREST=": 1000}),
    Case("continuous", [CON, A, 1000, 5, 10], {"BALANCE=": 1000 * exp(.5), "YEARLY YIELD %=": 100 * expm1(.05)}),
    Case("continuous principal", [CON, P, 1000, 5, 10], {"PRINCIPAL=": 1000 * exp(-.5)}),
    Case("continuous rate", [CON, R, 2000, 1000, 10], {"RATE % /YR=": 10 * log(2)}),
    Case("continuous time", [CON, T, 3000, 1000, 6], {"YEARS=": log(3) / .06}),
    Case("zero rate", [PER, 12, A, 700, 0, 5], {"BALANCE=": 700, "INTEREST=": 0, "YEARLY YIELD %=": 0}, kind="edge"),
    Case("zero time", [CON, A, 700, 5, 0], {"BALANCE=": 700, "INTEREST=": 0}, kind="edge"),
    Case("rate without growth", [PER, 12, R, 700, 700, 5], {"RATE % /YR=": 0}, kind="edge"),
    Case("any rate at time 0", [PER, 1, R, 700, 700, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("no rate at time 0", [PER, 1, R, 701, 700, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("any time at rate 0", [CON, T, 700, 700, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("no time at rate 0", [CON, T, 701, 700, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("very small rate", [PER, 365, T, 1000.01, 1000, .001],
         {"YEARS=": log(1000.01 / 1000) / (365 * log1p(.00001 / 365))}, kind="edge", tol=1e-8),
    Case("balance below principal, rate", [CON, R, 600, 700, 3], shows=["BALANCE IS BELOW"], kind="invalid"),
    Case("balance below principal, time", [CON, T, 600, 700, 3], shows=["BALANCE IS BELOW"], kind="invalid"),
    Case("fractional periods", [PER, 1.5], shows=["N MUST BE WHOLE,"], kind="invalid"),
    Case("zero periods", [PER, 0], shows=["N MUST BE WHOLE,"], kind="invalid"),
    Case("complex periods", [PER, "2𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("no principal", [PER, 1, A, 0, 5, 2], shows=["MONEY MUST BE"], kind="invalid"),
    Case("negative rate", [PER, 1, A, 10, -5, 2], shows=["MONEY MUST BE"], kind="invalid"),
    Case("overflow", [CON, A, 1000, 100, 1000], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("rate overflow", [CON, R, 1000, 1, ".001"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("time with a huge rate", [CON, T, 1000, 1, 20000], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("complex refused", [CON, A, "𝑖", 1, 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge refused", [CON, A, "1ᴇ15", 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [PER, 1, A, 100, 100, 1, "AGAIN", PER, 1, P, 100, 100, 1, "MAIN MENU"],
         {"BALANCE=": 200, "PRINCIPAL=": 50}),
]
