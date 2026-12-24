"""Two-Way Table Solver. Expected tables and frequencies were worked out by hand."""
from ti.harness import Case

ALL, MISS, FREQ, TABLE = "ENTER COUNTS", "MISSING VALUES", "FREQUENCIES", "COLUMN = TOTALS"
# 20 30 | 50
# 10 40 | 50
# 30 70 | 100
BASIC = [[20, 30, 50], [10, 40, 50], [30, 70, 100]]

CASES = [
    Case("totals", [ALL, 2, 2, 20, 30, 10, 40], {TABLE: [BASIC]}),
    Case("frequencies", [ALL, 2, 2, 20, 30, 10, 40, FREQ, 1, 2],
         {"COUNT=": 30, "JOINT=": [0.3, "3/10"], "ROW OR COLUMN=": [0.9, "9/10"], "ROW/TOTAL=": [0.5, "1/2"],
          "COLUMN/TOTAL=": [0.7, "7/10"], "COL GIVEN ROW=": [0.6, "3/5"], "ROW GIVEN COL=": [3 / 7, "3/7"]},
         ["MARGINAL", "CONDITIONAL"]),
    Case("missing values", [MISS, 2, 2, 20, -1, 50, -1, 40, -1, -1, -1, 100], {TABLE: [BASIC]}),
    Case("missing values in 2 by 3", [MISS, 2, 3, -1, 5, 7, 20, 4, -1, 3, -1, 12, 11, -1, -1],
         {TABLE: [[[8, 5, 7, 20], [4, 6, 3, 13], [12, 11, 10, 33]]]}),
    Case("3 by 2", [ALL, 3, 2, 1, 2, 3, 4, 5, 6, FREQ, 3, 1],
         {TABLE: [[[1, 2, 3], [3, 4, 7], [5, 6, 11], [9, 12, 21]]], "JOINT=": [5 / 21, "5/21"],
          "ROW OR COLUMN=": [15 / 21, "5/7"], "COL GIVEN ROW=": [5 / 11, "5/11"], "ROW GIVEN COL=": [5 / 9, "5/9"]}),
    Case("relative frequencies", [ALL, 2, 2, 0.1, 0.2, 0.3, 0.4, FREQ, 2, 1],
         {TABLE: [[[0.1, 0.2, 0.3], [0.3, 0.4, 0.7], [0.4, 0.6, 1]]], "ROW GIVEN COL=": 0.75}, hides=["EXACT"]),
    Case("back to the table and run again", [ALL, 2, 2, 20, 30, 10, 40, "SHOW TABLE", "AGAIN", ALL, 2, 2, 1, 1, 1, 1,
         "MAIN MENU"], {TABLE: [BASIC, BASIC, [[1, 1, 2], [1, 1, 2], [2, 2, 4]]]}),
    Case("largest table", [ALL, 4, 4] + list(range(1, 17)),
         {TABLE: [[[1, 2, 3, 4, 10], [5, 6, 7, 8, 26], [9, 10, 11, 12, 42], [13, 14, 15, 16, 58],
                   [28, 32, 36, 40, 136]]]}, kind="edge"),
    Case("solved to zero from decimals", [MISS, 2, 2, 0.1, -1, 0.3, 0.3, 0.4, 0.7, 0.4, 0.6, -1],
         {TABLE: [[[0.1, 0.2, 0.3], [0.3, 0.4, 0.7], [0.4, 0.6, 1]]]}, kind="edge"),
    Case("empty row and column", [ALL, 2, 2, 0, 0, 0, 5, FREQ, 1, 1], {"COUNT=": 0, "JOINT=": [0, 0]},
         ["ROW TOTAL IS 0", "COL TOTAL IS 0"], ["GIVEN"], kind="edge"),
    Case("total too large for fractions", [ALL, 2, 2, 5000, 5000, 1, 2, FREQ, 1, 1], {"JOINT=": 5000 / 10003},
         hides=["EXACT"], kind="edge"),
    Case("not enough values", [MISS, 2, 2, -1, -1, 50, -1, -1, 50, 30, 70, 100], shows=["NOT ENOUGH"], kind="edge"),
    Case("all zero", [ALL, 2, 2, 0, 0, 0, 0], shows=["ALL COUNTS ARE 0"], kind="edge"),
    Case("totals do not match", [MISS, 2, 2, 20, 30, 60, 10, 40, 50, 30, 70, 100, "AGAIN", "MAIN MENU"],
         shows=["NOT POSSIBLE:"], kind="invalid"),
    Case("part above its total", [MISS, 2, 2, 60, -1, 50, 10, 40, 50, -1, -1, 100], shows=["NOT POSSIBLE:"],
         kind="invalid"),
    Case("bad counts are asked again", [ALL, 2, 2, -1, "𝑖", "1ᴇ20", 20, 30, 10, 40], {TABLE: [BASIC]},
         ["NOT VALID, ENTER"], kind="invalid"),
    Case("other negatives are asked again", [MISS, 2, 2, -20, 20, 30, 50, 10, 40, 50, 30, 70, 100], {TABLE: [BASIC]},
         ["NOT VALID, ENTER"], kind="invalid"),
    Case("no such cell", [ALL, 2, 2, 20, 30, 10, 40, FREQ, 3, 1, FREQ, "𝑖", 1, FREQ, 1.5, 1],
         shows=["NO SUCH CELL"], kind="invalid"),
    Case("table too large", [ALL, 5, 2], shows=["USE 2, 3 OR 4"], kind="invalid"),
    Case("decimal size", [ALL, 2, 2.5, "MAIN MENU"], shows=["USE 2, 3 OR 4"], kind="invalid"),
    Case("complex size", [ALL, "𝑖", 2], shows=["USE 2, 3 OR 4"], kind="invalid"),
]
