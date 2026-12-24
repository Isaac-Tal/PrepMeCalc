"""Linear Equation Solver. Answers worked out by hand."""
from ti.harness import Case

F1, F2, F3, F4 = "AX+B=C", "AX+B=CX+D", "A(X+B)=C(X+D)", "AX+BY=C"
CASES = [
    Case("AX+B=C whole", [F1, 3, 5, 20], {"X=": 5}, hides=["EXACT"]),
    Case("AX+B=C fraction", [F1, 3, 5, -2], {"X=": [-7 / 3, "-7/3"]}, ["EXACT ANSWER"]),
    Case("both sides", [F2, 5, -3, 2, 9], {"X=": 4}),
    Case("both sides, decimals", [F2, 0.5, 1.2, 0.3, 2], {"X=": 4}),
    Case("decimals with a fraction answer", [F1, 0.3, 0, 0.1], {"X=": [1 / 3, "1/3"]}),
    Case("parentheses", [F3, 2, 3, 5, -1], {"X=": [11 / 3, "11/3"]}),
    Case("typed fractions", [F1, "1/3", "1/2", 1], {"X=": 1.5}),
    Case("solve for Y", [F4, 2, 3, 12, 3], {"Y=": 2}),
    Case("solve for Y, fraction", [F4, 2, -7, 1, 5], {"Y=": [9 / 7, "9/7"]}),
    Case("answer 0", [F2, 4, 7, 9, 7], {"X=": 0}, kind="edge"),
    Case("no solution", [F2, 4, 1, 4, 2], shows=["NO SOLUTION"], hides=["INFINITELY"], kind="edge"),
    Case("infinitely many", [F3, 2, 3, 2, 3], shows=["INFINITELY MANY", "SOLUTIONS"], hides=["NO S"], kind="edge"),
    Case("no X at all", [F1, 0, 2, 5], shows=["NO SOLUTION"], kind="edge"),
    Case("solve for Y with B=0", [F4, 2, 0, 6, 3], shows=["INFINITELY MANY"], kind="edge"),
    Case("solve for Y with B=0, impossible", [F4, 2, 0, 6, 4], shows=["NO SOLUTION"], kind="edge"),
    Case("rounding error is not a solution", [F2, 0.1, "1/3+1/3", 0.1, "2/3"], shows=["INFINITELY MANY"], kind="edge"),
    Case("complex number", [F1, "2𝑖", 1, 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge number", [F1, 1, "1ᴇ90", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("tiny coefficient", [F1, "1ᴇ⁻80", 0, "1ᴇ24"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [F1, 1, 1, 3, "AGAIN", F2, 2, 0, 1, 5, "MAIN MENU"], {"X=": [2, 5]}),
]
