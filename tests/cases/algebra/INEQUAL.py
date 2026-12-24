"""Inequality Solver. Answers worked out by hand."""
from math import sqrt

from ti.harness import Case

L, Q = "AX+B AND C", "AX²+BX+C AND 0"
CASES = [
    Case("linear less than", [L, "<", 2, 3, 11], {"X<": 4}, hides=["EXACT"]),
    Case("linear, negative A turns the sign", [L, "≤", -3, 4, 10], {"X≥": -2}, hides=["X≤"]),
    Case("linear, exact fraction", [L, ">", 3, 0, 2], {"X>": [2 / 3, "2/3"]}, ["EXACT ANSWER"]),
    Case("linear at least", [L, "≥", -7, 1, 3], {"X≤": [-2 / 7, "-2/7"]}),
    Case("quadratic between", [Q, "<", 1, -1, -6], {"X>": -2, "AND X<": 3}),
    Case("quadratic between, ends included", [Q, "≤", 1, 0, -5], {"X≥": -sqrt(5), "AND X≤": sqrt(5)}, hides=["EXACT"]),
    Case("quadratic outside", [Q, ">", 2, 3, -2], {"X<": -2, "OR X>": 0.5, "X1=": -2, "X2=": "1/2"}),
    Case("quadratic outside, ends included", [Q, "≥", 1, 4, 3], {"X≤": -3, "OR X≥": -1}),
    Case("quadratic, negative A", [Q, ">", -1, 0, 4], {"X>": -2, "AND X<": 2}),
    Case("no real roots, always positive", [Q, ">", 1, 1, 1], shows=["ALL REAL NUMBERS"], hides=["EXCEPT", "NO S"]),
    Case("no real roots, at least 0", [Q, "≥", 1, 1, 1], shows=["ALL REAL NUMBERS"], hides=["EXCEPT"]),
    Case("no real roots, never negative", [Q, "<", 1, 1, 1], shows=["NO SOLUTION"], hides=["ALL"]),
    Case("no real roots, at most 0", [Q, "≤", 1, 1, 1], shows=["NO SOLUTION"], hides=["ALL"]),
    Case("double root <", [Q, "<", 1, -6, 9], shows=["NO SOLUTION"], hides=["ALL", "X="], kind="edge"),
    Case("double root ≤", [Q, "≤", 1, -6, 9], {"X=": 3}, ["ONLY ONE VALUE"], ["NO S"], kind="edge"),
    Case("double root ≥", [Q, "≥", 1, -6, 9], shows=["ALL REAL NUMBERS"], hides=["EXCEPT"], kind="edge"),
    Case("double root >", [Q, ">", 1, -6, 9], {"EXCEPT X=": 3}, ["ALL REAL NUMBERS"], kind="edge"),
    Case("linear, no X, true", [L, "<", 0, 1, 2], shows=["ALL REAL NUMBERS"], kind="edge"),
    Case("linear, no X, false", [L, ">", 0, 1, 2], shows=["NO SOLUTION"], kind="edge"),
    Case("linear, no X, equal, included", [L, "≤", 0, 2, 2], shows=["ALL REAL NUMBERS"], kind="edge"),
    Case("linear, no X, equal, at least", [L, "≥", 0, 2, 2], shows=["ALL REAL NUMBERS"], kind="edge"),
    Case("linear, no X, equal, not included", [L, "<", 0, 2, 2], shows=["NO SOLUTION"], kind="edge"),
    Case("quadratic with A=0", [Q, "<", 0, -2, 6], {"X>": 3}, ["A=0, SO THIS IS"], kind="edge"),
    Case("only X squared", [Q, "≤", 4, 0, 0], {"X=": 0}, kind="edge"),
    Case("complex number", [L, "<", "𝑖", 1, 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number", [Q, "<", 1, "1ᴇ70", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny coefficient", [Q, "<", 0, "1ᴇ⁻80", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [L, "<", 1, 0, 1, "AGAIN", Q, ">", 1, 0, -1, "MAIN MENU"], {"X<": [1, -1], "OR X>": 1}),
]
