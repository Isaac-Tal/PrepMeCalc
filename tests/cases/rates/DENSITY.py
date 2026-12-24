"""Density Solver. Expected values were worked out by hand or from a formula here, not copied from the program."""
from ti.harness import Case

D, M, V = "DENSITY", "MASS", "VOLUME"
CASES = [
    Case("density", [D, 54, 20], {"DENSITY=": 2.7}, hides=["EXACT"]),
    Case("mass", [M, 20, 2.7], {"MASS=": 54}),
    Case("volume", [V, 54, 2.7], {"VOLUME=": 20}),
    Case("exact density", [D, 5, 3], {"DENSITY=": 5 / 3, "EXACT ANSWER=": "5/3"}),
    Case("exact volume", [V, 10, 1.5], {"VOLUME=": 20 / 3, "EXACT ANSWER=": "20/3"}),
    Case("large but valid", [M, "2ᴇ20", 3], {"MASS=": 6e20}, kind="edge"),
    Case("small but valid", [D, "1ᴇ⁻20", 4], {"DENSITY=": 2.5e-21}, kind="edge", tol=1e-30),
    Case("zero volume", [D, 5, 0], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("negative mass", [V, -5, 1], shows=["MUST BE ABOVE 0"], kind="invalid"),
    Case("complex refused", [D, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge refused", [D, "1ᴇ50", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [D, 4, 2, "AGAIN", M, 4, 2, "MAIN MENU"], {"DENSITY=": 2, "MASS=": 8}),
]
