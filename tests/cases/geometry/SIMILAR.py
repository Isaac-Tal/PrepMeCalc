"""Similar Figures. Areas scale by the square and volumes by the cube of the scale factor."""
from ti.harness import Case


def ratios(k):
    return {"SCALE FACTOR=": [k, k], "AREA RATIO=": [k ** 2, k ** 2], "VOLUME RATIO=": [k ** 3, k ** 3]}


CASES = [
    Case("lengths 4 and 6", ["TWO LENGTHS", 4, 6, "DONE"], {"SCALE FACTOR=": [1.5, "3/2"], "AREA RATIO=": [2.25, "9/4"],
         "VOLUME RATIO=": [3.375, "27/8"]}),
    Case("areas 25 and 9", ["TWO AREAS", 25, 9, "DONE"], {"SCALE FACTOR=": [0.6, "3/5"], "AREA RATIO=": [0.36, "9/25"],
         "VOLUME RATIO=": [0.216, "27/125"]}),
    Case("volumes 8 and 125", ["TWO VOLUMES", 8, 125, "DONE"], ratios(2.5)),
    Case("areas that are not squares", ["TWO AREAS", 3, 5, "DONE"], ratios((5 / 3) ** 0.5)),
    Case("volumes that are not cubes", ["TWO VOLUMES", 10, 7, "DONE"], ratios(0.7 ** (1 / 3))),
    Case("missing length", ["TWO LENGTHS", 5, 8, "LENGTH", 15, "DONE"], {"FIGURE 2=": 24, "FIGURE 1=": 9.375}),
    Case("missing area and volume", ["TWO LENGTHS", 1, 3, "AREA", 18, "VOLUME", 54, "DONE"],
         {"FIGURE 2=": [162, 1458], "FIGURE 1=": [2, 2]}),
    Case("missing volume from areas", ["TWO AREAS", 4, 9, "VOLUME", 16, "DONE"], {"FIGURE 2=": 54,
         "FIGURE 1=": 128 / 27}),
    Case("congruent figures", ["TWO LENGTHS", 7, 7, "DONE"], ratios(1), kind="edge"),
    Case("largest and smallest sizes", ["TWO LENGTHS", "1ᴇ⁻10", "1ᴇ10", "VOLUME", "1ᴇ10", "DONE"],
         {"FIGURE 2=": 1e70, "FIGURE 1=": 1e-50}, kind="edge"),
    Case("zero", ["TWO LENGTHS", 0, 5], shows=["SIZES MUST BE"], kind="invalid"),
    Case("negative area", ["TWO AREAS", 4, -9], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex", ["TWO VOLUMES", "𝑖", 2], shows=["SIZES MUST BE"], kind="invalid"),
    Case("bad missing measure", ["TWO LENGTHS", 1, 2, "LENGTH", -3], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex missing measure", ["TWO LENGTHS", 1, 2, "AREA", "𝑖"], shows=["SIZES MUST BE"], kind="invalid"),
    Case("again, then leave", ["TWO LENGTHS", 1, 2, "DONE", "AGAIN", "MAIN MENU"], ratios(2)),
]
