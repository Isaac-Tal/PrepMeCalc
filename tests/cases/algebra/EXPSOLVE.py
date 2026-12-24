"""Exponent Solver. Answers from the laws of exponents or natural logarithms."""
from math import log

from ti.harness import Case

F1, F2, F3 = "B^X=C", "A*B^(CX+D)=E", "TWO BASES"
CASES = [
    Case("whole answer", [F1, 2, 32], {"X=": 5}, hides=["AS A FRACTION"]),
    Case("fraction answer", [F1, 8, 4], {"X=": [2 / 3, "2/3"]}, ["AS A FRACTION"]),
    Case("irrational answer", [F1, 5, 12], {"X=": log(12) / log(5)}, hides=["AS A FRACTION"]),
    Case("negative answer", [F1, 3, "1/81"], {"X=": -4}),
    Case("base below 1", [F1, 0.5, 10], {"X=": -log(10) / log(2)}),
    Case("full form", [F2, 3, 2, 2, -1, 96], {"X=": 3}),
    Case("full form, irrational", [F2, 200, 1.05, 12, 0, 500], {"X=": log(2.5) / log(1.05) / 12}),
    Case("full form, both negative", [F2, -2, 3, 1, 1, -54], {"X=": 2}),
    Case("two bases, related", [F3, 4, 1, 1, 8, 1, -1], {"X=": 5}),
    Case("two bases, unrelated", [F3, 2, 1, 0, 3, 1, -1], {"X=": log(3) / (log(3) - log(2))}),
    Case("two bases, fraction", [F3, 9, 2, 0, 27, 1, 1], {"X=": 3}),
    Case("exponent 0", [F1, 7, 1], {"X=": 0}, kind="edge"),
    Case("cannot equal 0", [F1, 2, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("cannot be negative", [F1, 2, -8], shows=["NO SOLUTION"], kind="edge"),
    Case("base 1, never", [F1, 1, 5], shows=["NO SOLUTION"], kind="edge"),
    Case("base 1, always", [F1, 1, 1], shows=["INFINITELY MANY"], hides=["NO S"], kind="edge"),
    Case("A=0, always", [F2, 0, 2, 1, 1, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("A=0, never", [F2, 0, 2, 1, 1, 3], shows=["NO SOLUTION"], kind="edge"),
    Case("no X in the exponent, true", [F2, 5, 2, 0, 3, 40], shows=["INFINITELY MANY"], kind="edge"),
    Case("no X in the exponent, false", [F2, 5, 2, 0, 3, 41], shows=["NO SOLUTION"], kind="edge"),
    Case("same expression in two bases", [F3, 4, 1, 1, 2, 2, 2], shows=["INFINITELY MANY"], kind="edge"),
    Case("parallel exponents", [F3, 4, 1, 1, 2, 2, 3], shows=["NO SOLUTION"], kind="edge"),
    Case("negative base", [F1, -2, 4], shows=["THE BASE MUST BE"], kind="invalid"),
    Case("negative second base", [F3, 2, 1, 0, -2, 1, 0], shows=["THE BASE MUST BE"], kind="invalid"),
    Case("complex number", [F1, 2, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex number in two bases", [F3, 2, 1, 0, 3, 1, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number", [F2, "1ᴇ50", 2, 1, 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("huge number in two bases", [F3, 2, "1ᴇ50", 1, 3, 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [F1, 10, 1000, "AGAIN", F1, 2, 8, "MAIN MENU"], {"X=": [3, 3]}),
]
