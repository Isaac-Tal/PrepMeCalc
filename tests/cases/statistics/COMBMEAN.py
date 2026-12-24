"""Combined Mean. Expected values were worked out by hand."""
from ti.harness import Case

G, M, A, R = "COMBINE GROUPS", "MISSING GROUP", "ADD VALUES", "REMOVE VALUES"
CASES = [
    Case("two classes", [G, "{80,90}", "{20,30}"], {"COMBINED MEAN=": 86, "TOTAL SIZE=": 50, "TOTAL SUM=": 4300}),
    Case("three groups", [G, "{10,20,33}", "{1,2,3}"], {"COMBINED MEAN=": 149 / 6, "TOTAL SIZE=": 6}),
    Case("missing group", [M, 86, 50, 80, 20], {"MISSING MEAN=": 90, "MISSING SIZE=": 30, "MISSING SUM=": 2700}),
    Case("one removed number", [M, 10, 5, 8, 4], {"MISSING MEAN=": 18, "MISSING SIZE=": 1}),
    Case("add values", [A, 75, 4, "{95,80}"], {"NEW MEAN=": 475 / 6, "NEW SIZE=": 6, "NEW SUM=": 475}),
    Case("remove values", [R, 12, 5, "{20,10}"], {"NEW MEAN=": 10, "NEW SIZE=": 3, "NEW SUM=": 30}),
    Case("negative means", [G, "{-4,2}", "{1,1}"], {"COMBINED MEAN=": -1}),
    Case("one group", [G, "{12.5}", "{8}"], {"COMBINED MEAN=": 12.5}, kind="edge"),
    Case("missing sum is exactly 0", [M, ".1", 3, ".3", 1], {"MISSING MEAN=": 0}, kind="edge"),
    Case("what is left is exactly 0", [R, "1/3", 3, "{.7,.3}"], {"NEW MEAN=": 0, "NEW SIZE=": 1}, kind="edge"),
    Case("different lengths", [G, "{1,2}", "{1}"], shows=["LISTS NEED THE"], kind="invalid"),
    Case("size zero", [G, "{1,2}", "{1,0}"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("fraction size", [G, "{1,2}", "{1,1.5}"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex size", [G, "{1,2}", "{1,𝑖}"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex mean", [G, "{1,𝑖}", "{1,1}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("part larger than whole", [M, 10, 5, 8, 6], shows=["THE WHOLE GROUP"], kind="invalid"),
    Case("part is the whole", [M, 10, 5, 8, 5], shows=["THE WHOLE GROUP"], kind="invalid"),
    Case("bad size of all", [M, 10, 5.5, 8, 4], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex size of all", [M, 10, "𝑖", 8, 4], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex mean of all", [M, "𝑖", 5, 8, 4], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("remove everything", [R, 10, 2, "{10,10}"], shows=["THE WHOLE GROUP"], kind="invalid"),
    Case("bad old size", [A, 10, 0, "{10}"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex old size", [A, 10, "𝑖", "{10}"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex old mean", [A, "𝑖", 2, "{10}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge value", [A, 10, 2, "{1ᴇ70}"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [A, 1, 1, "{3}", "AGAIN", R, 2, 2, "{3}", "MAIN MENU"], {"NEW MEAN=": [2, 1]}),
]
