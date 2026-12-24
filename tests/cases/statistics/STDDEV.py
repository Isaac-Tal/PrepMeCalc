"""Standard Deviation. Expected values were worked out by hand from the squared distances."""
from math import sqrt

from ti.harness import Case

L, F = "DATA LIST", "FREQ TABLE"


def both(total, n):
    """All four results from the sum of squared distances."""
    return {"SAMPLE SD (SX)=": sqrt(total / (n - 1)), "SAMPLE VARIANCE=": total / (n - 1),
            "POPULATION SD=": sqrt(total / n), "POPULATION VAR=": total / n}


CASES = [
    Case("textbook set", [L, "{2,4,4,4,5,5,7,9}"], {"MEAN=": 5, "COUNT=": 8, **both(32, 8)}),
    Case("small set", [L, "{1,2,3,4,5}"], {"MEAN=": 3, **both(10, 5)}),
    Case("negatives", [L, "{-3,0,3}"], {"MEAN=": 0, **both(18, 3)}),
    Case("decimals", [L, "{1.5,2.5}"], {"MEAN=": 2, **both(0.5, 2)}),
    Case("frequency table", [F, "{10,20,30}", "{1,2,1}"], {"MEAN=": 20, "COUNT=": 4, **both(200, 4)}),
    Case("mean is a repeating decimal", [L, "{1,2,2}"], {"MEAN=": 5 / 3, **both(2 / 3, 3)}),
    Case("reads L1", [L, "L₁"], {"MEAN=": 8, **both(2, 3)}),
    Case("large numbers close together", [L, "{100000001,100000002,100000003}"], both(2, 3), kind="edge"),
    Case("equal repeating decimals", [L, "{1/7,1/7,1/7,1/7,1/7,1/7,1/7}"], both(0, 7), kind="edge"),
    Case("all zero", [L, "{0,0}"], both(0, 2), kind="edge"),
    Case("one value has no sample deviation", [L, "{5}"], {"MEAN=": 5, "POPULATION SD=": 0},
         ["SAMPLE SD NEEDS"], ["SAMPLE VAR"], kind="edge"),
    Case("zero frequency", [F, "{1,3,99}", "{1,1,0}"], {"MEAN=": 2, **both(2, 2)}, kind="edge"),
    Case("different lengths", [F, "{1,2,3}", "{1,2}"], shows=["LISTS NEED THE"], kind="invalid"),
    Case("bad frequency", [F, "{1,2}", "{1,-1}"], shows=["FREQ MUST BE"], kind="invalid"),
    Case("complex frequency", [F, "{1,2}", "{1,𝑖}"], shows=["FREQ MUST BE"], kind="invalid"),
    Case("complex data", [L, "{1,𝑖}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge data", [L, "{1,1ᴇ99}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [L, "{1,3}", "AGAIN", L, "{2,6}", "MAIN MENU"], {"POPULATION SD=": [1, 2]}),
]
