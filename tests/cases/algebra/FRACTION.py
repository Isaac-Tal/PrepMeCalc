"""Fraction Toolkit. Answers worked out by hand."""
from math import pi

from ti.harness import Case

F, D, M = "FRACTION=", "DECIMAL=", "MIXED NUMBER="
DEC = "DECIMAL→FRAC"
CASES = [
    Case("simplify", ["SIMPLIFY", 18, 24], {F: "3/4", D: 0.75}, hides=["MIXED"]),
    Case("simplify, improper and negative", ["SIMPLIFY", 14, -4], {F: "-7/2", D: -3.5, M: "-3 1/2"}),
    Case("add", ["ADD", 1, 6, 3, 4], {F: "11/12", D: 11 / 12}),
    Case("subtract", ["SUBTRACT", 1, 6, 3, 4], {F: "-7/12", D: -7 / 12}),
    Case("multiply", ["MULTIPLY", -2, 3, 9, 4], {F: "-3/2", D: -1.5, M: "-1 1/2"}),
    Case("divide", ["DIVIDE", 5, 6, -10, 3], {F: "-1/4", D: -0.25}),
    Case("terminating decimal", [DEC, 2.375], {F: "19/8", D: 2.375, M: "2 3/8"}),
    Case("repeating decimal", [DEC, 0.36363636363636], {F: "4/11", D: 4 / 11}),
    Case("negative repeating decimal", [DEC, "-1.1666666666667"], {F: "-7/6", D: -7 / 6, M: "-1 1/6"}),
    Case("small repeating decimal", [DEC, "1/9000"], {F: "1/9000", D: 1 / 9000}),
    Case("whole answer", ["ADD", 1, 2, 3, 2], {F: "2", D: 2}, hides=["MIXED"], kind="edge"),
    Case("zero answer", ["SUBTRACT", 2, 4, 1, 2], {F: "0", D: 0}, kind="edge"),
    Case("whole decimal", [DEC, 7], {F: "7", D: 7}, kind="edge"),
    Case("zero decimal", [DEC, 0], {F: "0", D: 0}, kind="edge"),
    Case("four typed threes are not one third", [DEC, 0.3333], {F: "3333/10000", D: 0.3333}, kind="edge"),
    Case("large parts", ["ADD", 999999, 999998, 1, 999999], {F: "999998999999/999997000002", D: 999998999999 / 999997000002,
         M: "1 1999997/999997000002"}, kind="edge"),
    Case("mixed number too long for the screen", ["SUBTRACT", -456793, 654321, 654323, 654319],
         {F: "-727025618650/428134662399", D: -727025618650 / 428134662399}, hides=["MIXED"], kind="edge"),
    Case("large parts, whole answer", ["ADD", 999999, 1, 999999, 999999], {F: "1000000", D: 1000000}, kind="edge"),
    Case("sum over the limit", ["ADD", 999999, 999998, 999999, 999997], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("irrational decimal", [DEC, pi], shows=["NO SIMPLE"], kind="invalid"),
    Case("denominator 0", ["SIMPLIFY", 3, 0], shows=["CANNOT BE 0"], kind="invalid"),
    Case("denominator 0 when adding", ["ADD", 3, 0, 1, 2], shows=["CANNOT BE 0"], kind="invalid"),
    Case("divide by zero", ["DIVIDE", 1, 2, 0, 3], shows=["CANNOT DIVIDE"], kind="invalid"),
    Case("not whole", ["SIMPLIFY", 1.5, 2], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("not whole when multiplying", ["MULTIPLY", 1.5, 2, 1, 1], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("complex", ["ADD", "𝑖", 2, 1, 1], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("complex decimal", [DEC, "𝑖"], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("complex to simplify", ["SIMPLIFY", "𝑖", 2], shows=["USE REAL WHOLE"], kind="invalid"),
    Case("input too large", ["MULTIPLY", 1000000, 1, 1, 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("decimal too large", [DEC, 20000000000], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", ["SIMPLIFY", 2, 4, "AGAIN", "DIVIDE", 1, 2, 1, 4, "MAIN MENU"], {F: ["1/2", "2"], D: [0.5, 2]}),
]
