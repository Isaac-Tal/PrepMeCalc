"""Distance, Rate & Time. Expected values were worked out by hand or from a formula here, not copied from the program."""
from ti.harness import Case

D, R, T, AVG = "DISTANCE", "RATE", "TIME", "AVERAGE SPEED"
CASES = [
    Case("distance", [D, 55, 3], {"DISTANCE=": 165}, hides=["EXACT"]),
    Case("rate", [R, 150, 2.5], {"RATE=": 60}),
    Case("time", [T, 150, 60], {"TIME=": 2.5}),
    Case("exact time", [T, 100, 60], {"TIME=": 5 / 3, "EXACT ANSWER=": "5/3"}),
    Case("out at 40, back at 60", [AVG, 120, 40, 120, 60], {"AVERAGE SPEED=": 48, "TOTAL DISTANCE=": 240,
         "TOTAL TIME=": 5}),
    Case("exact average speed", [AVG, 10, 30, 20, 50], {"AVERAGE SPEED=": 30 / (10 / 30 + 20 / 50),
         "TOTAL TIME=": 11 / 15, "EXACT ANSWER=": "450/11"}),
    Case("typed fraction", [D, 60, "3/4"], {"DISTANCE=": 45}),
    Case("standing still", [D, 0, 3], {"DISTANCE=": 0}, kind="edge"),
    Case("one part empty", [AVG, 0, 40, 30, 60], {"AVERAGE SPEED=": 60, "TOTAL TIME=": 0.5}, kind="edge"),
    Case("no distance at no speed", [T, 0, 0], shows=["INFINITELY MANY"], kind="edge"),
    Case("distance at no speed", [T, 5, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("distance in no time", [R, 5, 0], shows=["NO SOLUTION"], kind="edge"),
    Case("negative time", [D, 5, -2], shows=["USE 0 OR MORE."], kind="invalid"),
    Case("trip at no speed", [AVG, 5, 0, 5, 10], shows=["USE 0 OR MORE."], kind="invalid"),
    Case("trip of no distance", [AVG, 0, 5, 0, 10], shows=["USE 0 OR MORE."], kind="invalid"),
    Case("complex refused", [D, "𝑖", 1], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge refused", [D, "1ᴇ40", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", [D, 2, 3, "AGAIN", R, 6, 2, "MAIN MENU"], {"DISTANCE=": 6, "RATE=": 3}),
]
