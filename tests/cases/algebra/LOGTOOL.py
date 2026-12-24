"""Logarithm Toolkit. Answers from the definition of a logarithm or Python's math module."""
from math import log, log10

from ti.harness import Case

F, X, B, T, C = "FIND LOG B(X)", "FIND X", "FIND BASE B", "LOG AND LN", "COMBINE LOGS"
CASES = [
    Case("whole logarithm", [F, 2, 8], {"LOG=": 3, "LN(X)=": log(8), "LN(B)=": log(2)}, ["LN(X)/LN(B)"]),
    Case("change of base", [F, 5, 20], {"LOG=": log(20) / log(5)}),
    Case("negative logarithm", [F, 4, "1/16"], {"LOG=": -2}),
    Case("base below 1", [F, 0.5, 8], {"LOG=": -3}),
    Case("find X", [X, 3, 4], {"X=": 81}),
    Case("find X, negative exponent", [X, 10, -2], {"X=": 0.01}),
    Case("find base", [B, 125, 3], {"BASE B=": 5}),
    Case("find base, fraction exponent", [B, 3, 0.5], {"BASE B=": 9}),
    Case("log and ln", [T, 50], {"LOG(X)=": log10(50), "LN(X)=": log(50)}),
    Case("combine", [C, 6, 2, 3, 1, 4], {"M^P*N^Q=": 36, "VALUE=": 2}),
    Case("combine with subtraction", [C, 2, 1, 40, -1, 5], {"M^P*N^Q=": 8, "VALUE=": 3}),
    Case("logarithm of 1", [F, 7, 1], {"LOG=": 0}, kind="edge"),
    Case("any base", [B, 1, 0], shows=["INFINITELY MANY"], hides=["NO S"], kind="edge"),
    Case("impossible base, Y=0", [B, 5, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("impossible base, X=1", [B, 1, 2], shows=["NO SOLUTION"], kind="edge"),
    Case("base 1", [F, 1, 5], shows=["NOT EQUAL TO 1"], kind="invalid"),
    Case("negative base", [X, -2, 3], shows=["THE BASE MUST BE"], kind="invalid"),
    Case("base 1 when combining", [C, 1, 1, 2, 1, 2], shows=["THE BASE MUST BE"], kind="invalid"),
    Case("logarithm of 0", [F, 2, 0], shows=["LOGS NEED A"], kind="invalid"),
    Case("logarithm of a negative", [T, -5], shows=["LOGS NEED A"], kind="invalid"),
    Case("find base of a negative", [B, -5, 2], shows=["LOGS NEED A"], kind="invalid"),
    Case("combine a negative", [C, 2, 1, -4, 1, 2], shows=["LOGS NEED A"], kind="invalid"),
    Case("result too large", [X, 10, 200], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("exponent far too large", [X, 10, "1ᴇ98"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("base too large", [B, 10, 0.001], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("Y too small", [B, 10, "1ᴇ⁻50"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("combined value too large", [C, 10, 90, 10, 90, 10], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("multiplier too large", [C, 10, "1ᴇ50", 10, 1, 10], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("complex X", [F, 2, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex Y", [X, 2, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex X for the base", [B, "𝑖", 2], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex in log and ln", [T, "𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex when combining", [C, 2, "𝑖", 2, 1, 2], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [F, 3, 9, "AGAIN", X, 2, 10, "MAIN MENU"], {"LOG=": 2, "X=": 1024}),
]
