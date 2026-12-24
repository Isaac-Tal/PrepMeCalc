"""Factoring Toolkit. Factors worked out by hand."""
from ti.harness import Case

P, Q = "FACTOR PAIRS", "AX²+BX+C"
CASES = [
    Case("pairs of 36", [P, 36], {"PAIRS=": 5}, ["{1 36}", "{2 18}", "{3 12}", "{4 9}", "{6 6}"], ["MORE"]),
    Case("pairs on two pages", [P, 60], {"PAIRS=": 6}, ["{1 60}", "{5 12}", "{6 10}", "MORE PAIRS"]),
    Case("simple quadratic", [Q, 1, -5, 6], shows=["(X-3)", "(X-2)"], hides=["OUTSIDE"]),
    Case("leading coefficient", [Q, 6, 7, -3], shows=["(3X-1)", "(2X+3)"]),
    Case("common factor", [Q, 4, -4, -24], {"OUTSIDE=": 4}, ["(X-3)", "(X+2)"]),
    Case("negative leading coefficient", [Q, -2, 5, 3], {"OUTSIDE=": -1}, ["(X-3)", "(2X+1)"]),
    Case("difference of squares", [Q, 9, 0, -25], shows=["(3X-5)", "(3X+5)"]),
    Case("perfect square", [Q, 4, 12, 9], shows=["FACTORS=", "(2X+3)"]),
    Case("no constant term", [Q, 3, 12, 0], {"OUTSIDE=": 3}, ["X", "(X+4)"]),
    Case("irrational roots", [Q, 1, 1, -1], shows=["NOT FACTORABLE"], hides=["LEFT"]),
    Case("complex roots, common factor", [Q, 2, 0, 8], {"OUTSIDE=": 2, "A=": 1, "B=": 0, "C=": 4}, ["NOT FACTORABLE"]),
    Case("only the squared term", [Q, 5, 0, 0], {"OUTSIDE=": 5}, ["FACTORS=", "X"], ["("], kind="edge"),
    Case("large coefficients", [Q, 999000, 997001, -998], shows=["(1000X-1)", "(999X+998)"], kind="edge"),
    Case("prime", [P, 97], {"PAIRS=": 1}, ["{1 97}"], kind="edge"),
    Case("one", [P, 1], {"PAIRS=": 1}, ["{1 1}"], kind="edge"),
    Case("negative number", [P, -12], {"PAIRS=": 3}, ["{3 4}", "BE NEGATIVE"], kind="edge"),
    Case("largest number", [P, 1000000], {"PAIRS=": 25}, ["{1000 1000}"], kind="edge"),
    Case("zero", [P, 0], shows=["EVERY NUMBER IS"], kind="invalid"),
    Case("not whole", [P, 2.5], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("complex", [P, "𝑖"], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("too large", [P, 1000001], shows=["USE NUMBERS UP"], kind="invalid"),
    Case("quadratic, A=0", [Q, 0, 2, 3], shows=["A CANNOT BE 0"], kind="invalid"),
    Case("quadratic, not whole", [Q, 1, 0.5, 3], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("quadratic, complex", [Q, 1, "𝑖", 3], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("quadratic, too large", [Q, 1, 2000000, 3], shows=["USE NUMBERS UP"], kind="invalid"),
    Case("run again", [P, 2, "AGAIN", Q, 1, 0, -1, "MAIN MENU"], {"PAIRS=": 1}, ["(X-1)", "(X+1)"]),
]
