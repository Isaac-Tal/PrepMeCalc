"""Quartile Calculator. Expected values were worked out by hand: medians of the two halves, middle value excluded."""
from ti.harness import Case

L, F = "DATA LIST", "FREQ TABLE"
CASES = [
    Case("odd count", [L, "{7,1,3,5,9,11,13}"], {"MIN=": 1, "Q1=": 3, "MEDIAN=": 7, "Q3=": 11, "MAX=": 13, "IQR=": 8,
         "LOW FENCE=": -9, "HIGH FENCE=": 23}, ["NO OUTLIERS"]),
    Case("even count", [L, "{1,2,3,4,5,6,7,8}"], {"Q1=": 2.5, "MEDIAN=": 4.5, "Q3=": 6.5, "IQR=": 4,
         "LOW FENCE=": -3.5, "HIGH FENCE=": 12.5}, ["NO OUTLIERS"]),
    Case("one high outlier", [L, "{10,12,11,13,12,40}"], {"Q1=": 11, "MEDIAN=": 12, "Q3=": 13, "IQR=": 2,
         "HIGH FENCE=": 16, "OUTLIERS=": (40,)}, hides=["NO OUTLIERS"]),
    Case("outliers on both sides", [L, "{-50,10,11,12,13,14,90}"], {"Q1=": 10, "Q3=": 14, "LOW FENCE=": 4,
         "HIGH FENCE=": 20, "OUTLIERS=": (-50, 90)}),
    Case("frequency table", [F, "{3,1,2}", "{2,3,4}"], {"MIN=": 1, "Q1=": 1, "MEDIAN=": 2, "Q3=": 2.5, "MAX=": 3}),
    Case("reads L1", [L, "L₁"], {"Q1=": 7, "MEDIAN=": 8, "Q3=": 9}),
    Case("exactly on the fence is not an outlier", [L, "{0,1,1,2,2,3.5}"], {"Q1=": 1, "Q3=": 2, "HIGH FENCE=": 3.5},
         ["NO OUTLIERS"], kind="edge"),
    Case("two values", [L, "{8,2}"], {"Q1=": 2, "MEDIAN=": 5, "Q3=": 8}, kind="edge"),
    Case("all equal", [L, "{4,4,4,4}"], {"Q1=": 4, "IQR=": 0}, ["NO OUTLIERS"], kind="edge"),
    Case("zero frequency is left out", [F, "{1,2,99}", "{2,2,0}"], {"MAX=": 2, "MEDIAN=": 1.5}, ["NO OUTLIERS"],
         kind="edge"),
    Case("one value", [L, "{4}"], shows=["NEED 2 OR MORE"], kind="invalid"),
    Case("one value in a table", [F, "{4,5}", "{1,0}"], shows=["NEED 2 OR MORE"], kind="invalid"),
    Case("different lengths", [F, "{1,2,3}", "{1,2}"], shows=["LISTS NEED THE"], kind="invalid"),
    Case("bad frequency", [F, "{1,2}", "{1.5,1}"], shows=["FREQ MUST BE"], kind="invalid"),
    Case("complex frequency", [F, "{1,2}", "{1,𝑖}"], shows=["FREQ MUST BE"], kind="invalid"),
    Case("complex data", [L, "{1,𝑖}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge data", [L, "{1,1ᴇ50}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [L, "{1,1,1,1,9}", "AGAIN", L, "{1,2,3}", "MAIN MENU"],
         {"MEDIAN=": [1, 2], "OUTLIERS=": []}, ["NO OUTLIERS"]),
]
