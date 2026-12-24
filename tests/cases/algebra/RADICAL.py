"""Radical Simplifier. Forms worked out by hand."""
from math import sqrt

from ti.harness import Case

N, Q, G, C = "√(N)", "√(A/B)", "A√(B)/C", "CUBE ROOT OF N"
S, D = "SIMPLIFIED=", "DECIMAL="
CASES = [
    Case("simplify 72", [N, 72], {S: "6√(2)", D: 6 * sqrt(2)}),
    Case("perfect square", [N, 144], {S: "12", D: 12}),
    Case("already simple", [N, 30], {S: "√(30)", D: sqrt(30)}),
    Case("large square factor", [N, 9800], {S: "70√(2)", D: 70 * sqrt(2)}),
    Case("square of a large prime times 3", [N, 3 * 5003 ** 2], {S: "5003√(3)", D: 5003 * sqrt(3)}),
    Case("negative", [N, -48], {S: "4i√(3)", D: 4 * sqrt(3) * 1j}),
    Case("negative one", [N, -1], {S: "i", D: 1j}, kind="edge"),
    Case("square root of a fraction", [Q, 3, 8], {S: "√(6)/4", D: sqrt(6) / 4}),
    Case("fraction that is a perfect square", [Q, 8, 18], {S: "2/3", D: 2 / 3}),
    Case("negative denominators", [Q, -1, -2], {S: "√(2)/2", D: sqrt(2) / 2}),
    Case("negative fraction", [Q, 9, -4], {S: "3i/2", D: 1.5j}),
    Case("coefficient and denominator", [G, 3, 20, 4], {S: "3√(5)/2", D: 1.5 * sqrt(5)}),
    Case("negative result", [G, 2, 12, -4], {S: "-√(3)", D: -sqrt(3)}),
    Case("cube root", [C, 54], {S: "3³√(2)", D: 3 * 2 ** (1 / 3)}),
    Case("cube root keeps squares", [C, 200], {S: "2³√(25)", D: 200 ** (1 / 3)}),
    Case("cube root of a negative cube", [C, -125], {S: "-5", D: -5}),
    Case("cube root of a negative", [C, -16], {S: "-2³√(2)", D: -2 * 2 ** (1 / 3)}),
    Case("one", [N, 1], {S: "1", D: 1}, kind="edge"),
    Case("zero", [N, 0], {S: 0}, kind="edge"),
    Case("zero over something", [Q, 0, 5], {S: 0}, kind="edge"),
    Case("largest prime allowed", [N, 99999989], {S: "√(99999989)", D: sqrt(99999989)}, kind="edge"),
    Case("largest value", [N, 100000000], {S: "10000", D: 10000}, kind="edge"),
    Case("denominator 0", [Q, 1, 0], shows=["CANNOT BE 0"], kind="invalid"),
    Case("denominator C is 0", [G, 1, 2, 0], shows=["CANNOT BE 0"], kind="invalid"),
    Case("not whole", [N, 2.5], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("fraction parts not whole", [Q, 2.5, 1], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("complex", [N, "2𝑖"], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("complex in a fraction", [Q, "2𝑖", 1], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("too large", [N, 200000000], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("fraction too large", [Q, 20011, 20021], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [N, 8, "AGAIN", C, 8, "MAIN MENU"], {S: ["2√(2)", "2"], D: [sqrt(8), 2]}),
]
