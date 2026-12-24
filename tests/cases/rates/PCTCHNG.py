"""Percentage Change. Expected values were worked out by hand or from a formula here, not copied from the program."""
from ti.harness import Case

FIND, UP, DOWN, MANY = "FIND % CHANGE", "INCREASE BY %", "DECREASE BY %", "SUCCESSIVE"
CASES = [
    Case("40 to 50", [FIND, 40, 50], {"% CHANGE=": 25, "DIFFERENCE=": 10}, ["INCREASE"]),
    Case("50 to 40", [FIND, 50, 40], {"% CHANGE=": -20, "DIFFERENCE=": -10}, ["DECREASE"]),
    Case("increase", [UP, 80, 15], {"NEW VALUE=": 92, "CHANGE=": 12}),
    Case("decrease", [DOWN, 80, 15], {"NEW VALUE=": 68, "CHANGE=": -12}),
    Case("up 20 then down 20", [MANY, 100, 20, -20, 0], {"CHANGES=": 2, "FINAL VALUE=": 96, "TOTAL % CHANGE=": -4}),
    Case("three changes", [MANY, 250, 10, 10, -50, 0], {"CHANGES=": 3, "FINAL VALUE=": 151.25,
         "TOTAL % CHANGE=": -39.5}),
    Case("no change", [FIND, 7, 7], {"% CHANGE=": 0, "DIFFERENCE=": 0}, ["NO CHANGE"], ["INCREASE", "DECREASE"],
         kind="edge"),
    Case("negative old value", [FIND, -50, -40], {"% CHANGE=": 20, "DIFFERENCE=": 10}, ["(% OF ABS(OLD))"], kind="edge"),
    Case("drop to nothing", [DOWN, 80, 100], {"NEW VALUE=": 0, "CHANGE=": -80}, kind="edge"),
    Case("no successive changes", [MANY, 5, 0], {"CHANGES=": 0, "FINAL VALUE=": 5, "TOTAL % CHANGE=": 0}, kind="edge"),
    Case("everything lost, then a rise", [MANY, 5, -100, 50, 0], {"CHANGES=": 2, "FINAL VALUE=": 0,
         "TOTAL % CHANGE=": -100}, kind="edge"),
    Case("old value 0", [FIND, 0, 5], shows=["OLD VALUE CANNOT", "BE 0"], kind="invalid"),
    Case("negative percent", [UP, 10, -5], shows=["PERCENT MUST BE"], kind="invalid"),
    Case("drop over 100", [DOWN, 10, 101], shows=["PERCENT MUST BE"], kind="invalid"),
    Case("successive drop over 100", [MANY, 10, 5, -101], shows=["PERCENT MUST BE"], kind="invalid"),
    Case("successive complex", [MANY, 10, "3𝑖"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("successive huge", [MANY, 10, "1ᴇ20", "1ᴇ20"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("one huge change", [MANY, 10, "1ᴇ40"], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("complex refused", [FIND, "𝑖", 5], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge refused", [FIND, "1ᴇ50", 5], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [UP, 10, 10, "AGAIN", FIND, 1, 2, "MAIN MENU"], {"NEW VALUE=": 11, "% CHANGE=": 100}),
]
