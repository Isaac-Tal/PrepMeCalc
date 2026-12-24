"""Weighted Average. Expected values were worked out by hand."""
from ti.harness import Case

M, V, W = "WEIGHTED MEAN", "MISSING VALUE", "MISSING WEIGHT"
CASES = [
    Case("percent weights", [M, "{90,80,70}", "{50,30,20}"], {"WEIGHTED MEAN=": 83, "TOTAL WEIGHT=": 100}),
    Case("decimal weights", [M, "{4,3.5}", "{.25,.75}"], {"WEIGHTED MEAN=": 3.625, "TOTAL WEIGHT=": 1}),
    Case("credit hours", [M, "{4,3,2}", "{3,4,1}"], {"WEIGHTED MEAN=": 3.25, "TOTAL WEIGHT=": 8}),
    Case("final exam needed", [V, "{85,92}", "{40,30}", 90, 30], {"MEAN SO FAR=": 88, "MISSING VALUE=": 284 / 3}),
    Case("missing value below zero", [V, "{10}", "{4}", 5, 2], {"MISSING VALUE=": -5}),
    Case("missing weight", [W, "{20,30}", "{1,1}", 28, 30], {"MEAN SO FAR=": 25, "MISSING WEIGHT=": 3}),
    Case("missing weight, low new value", [W, "{90}", "{3}", 80, 50], {"MISSING WEIGHT=": 1}),
    Case("negative values", [M, "{-5,5}", "{3,1}"], {"WEIGHTED MEAN=": -2.5}),
    Case("zero weight is ignored", [M, "{10,99}", "{2,0}"], {"WEIGHTED MEAN=": 10}, kind="edge"),
    Case("missing weight is zero", [W, "{80}", "{2}", 80, 60], {"MISSING WEIGHT=": 0}, kind="edge"),
    Case("any weight works", [W, "{.1,.2}", "{1,1}", ".15", ".15"], shows=["INFINITELY MANY"], hides=["NO SOL"],
         kind="edge"),
    Case("target equals new value only", [W, "{80}", "{2}", 90, 90], shows=["NO SOLUTION"], hides=["INFIN"],
         kind="edge"),
    Case("target out of reach", [W, "{80}", "{2}", 95, 90], shows=["NO SOLUTION", "TARGET MUST BE"], kind="edge"),
    Case("different lengths", [M, "{1,2}", "{1}"], shows=["LISTS NEED THE"], kind="invalid"),
    Case("negative weight", [M, "{1,2}", "{1,-1}"], shows=["WEIGHTS MUST BE"], kind="invalid"),
    Case("weights all zero", [M, "{1,2}", "{0,0}"], shows=["WEIGHTS MUST BE"], kind="invalid"),
    Case("new weight zero", [V, "{1,2}", "{1,1}", 3, 0], shows=["WEIGHTS MUST BE"], kind="invalid"),
    Case("new weight tiny", [V, "{1,2}", "{1,1}", 3, "1ᴇ⁻80"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex value", [M, "{1,𝑖}", "{1,1}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex weight", [M, "{1,2}", "{1,𝑖}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge weight", [M, "{1,2}", "{1,1ᴇ80}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex target", [V, "{1,2}", "{1,1}", "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [M, "{1,3}", "{1,1}", "AGAIN", M, "{4,6}", "{1,1}", "MAIN MENU"], {"WEIGHTED MEAN=": [2, 5]}),
]
