"""Function Evaluator. Answers worked out by hand."""
from math import e, sqrt

from ti.harness import Case

FX, FG, GF, BOTH, TABLE = "F(X)", "F(G(X))", "G(F(X))", "F AND G AT X", "TABLE OF F"
CASES = [
    Case("evaluate", [FX, "2X²-3X+1", -2], {"F(X)=": 15}),
    Case("evaluate with functions", [FX, "√(X)+𝑒^(X)", 2], {"F(X)=": sqrt(2) + e ** 2}),
    Case("evaluate at a typed fraction", [FX, "X/(X+1)", "1/2"], {"F(X)=": 1 / 3}),
    Case("F of G", [FG, "X²+1", "3X-2", 4], {"G(X)=": 10, "F(G(X))=": 101}),
    Case("G of F", [GF, "X²+1", "3X-2", 4], {"F(X)=": 17, "G(F(X))=": 49}),
    Case("combinations", [BOTH, "X+4", "X²", 2], {"F(X)=": 6, "G(X)=": 4, "F+G=": 10, "F-G=": 2, "F*G=": 24, "F/G=": 1.5}),
    Case("table", [TABLE, "X²", -1, 1],
         shows=["{X F(X)}", "{-1 1}", "{0 0}", "{1 1}", "{2 4}", "{3 9}", "{4 16}"]),
    Case("table with a negative step", [TABLE, "2X", 1, -0.5], shows=["{1 2}", "{.5 1}", "{0 0}", "{-1.5 -3}"]),
    Case("constant function", [FX, "7", 100], {"F(X)=": 7}, kind="edge"),
    Case("G is 0", [BOTH, "X", "X-3", 3], {"F*G=": 0}, ["UNDEFINED, G=0"], kind="edge"),
    Case("complex input", [FX, "X²", "2𝑖"], {"F(X)=": -4}, kind="edge"),
    Case("empty F", [FX, ""], shows=["ENTER A FORMULA"], kind="invalid"),
    Case("empty G", [FG, "X", ""], shows=["ENTER A FORMULA"], kind="invalid"),
    Case("step 0", [TABLE, "X", 1, 0], shows=["IS NOT 0"], kind="invalid"),
    Case("complex table start", [TABLE, "X", "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex step", [TABLE, "X", 1, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [FX, "X+1", 1, "AGAIN", FX, "X-1", 1, "MAIN MENU"], {"F(X)=": [2, 0]}),
]
