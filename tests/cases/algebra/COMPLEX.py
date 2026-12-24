"""Complex Numbers. Answers worked out by hand."""
from math import atan2, degrees, pi

from ti.harness import Case

A, R, I = "ANSWER=", "REAL PART=", "IMAG PART="
DEG, RAD = "ANGLE (DEGREES)=", "ANGLE (RADIANS)="
SIZE = "SIZE AND ANGLE"
CASES = [
    Case("add", ["ADD", "3+4𝑖", "1-6𝑖"], {A: 4 - 2j, R: 4, I: -2}),
    Case("subtract", ["SUBTRACT", "3+4𝑖", "1-6𝑖"], {A: 2 + 10j, R: 2, I: 10}),
    Case("multiply", ["MULTIPLY", "3+4𝑖", "1-6𝑖"], {A: 27 - 14j, R: 27, I: -14}),
    Case("divide", ["DIVIDE", "3+4𝑖", "1-2𝑖"], {A: -1 + 2j, R: -1, I: 2}, hides=["EXACT"]),
    Case("divide, fractions", ["DIVIDE", "1+2𝑖", "3-𝑖"], {A: 0.1 + 0.7j, R: [0.1, "1/10"], I: [0.7, "7/10"]},
         ["EXACT PARTS"]),
    Case("power", ["POWER", "1+𝑖", 8], {A: 16, R: 16, I: 0}),
    Case("power of i", ["POWER", "𝑖", 23], {A: -1j, R: 0, I: -1}),
    Case("negative power", ["POWER", "2𝑖", -2], {A: -0.25, R: -0.25, I: 0}),
    Case("size and angle", [SIZE, "3-4𝑖"], {"CONJUGATE=": 3 + 4j, "MAGNITUDE=": 5, DEG: degrees(atan2(-4, 3)),
         RAD: atan2(-4, 3)}),
    Case("second quadrant", [SIZE, "-1+𝑖"], {"CONJUGATE=": -1 - 1j, "MAGNITUDE=": 2 ** 0.5, DEG: 135, RAD: 3 * pi / 4}),
    Case("negative real number", [SIZE, -7], {"CONJUGATE=": -7, "MAGNITUDE=": 7, DEG: 180, RAD: pi}, kind="edge"),
    Case("zero has no angle", [SIZE, 0], {"MAGNITUDE=": 0}, ["0 HAS NO ANGLE"], kind="edge"),
    Case("real answer", ["MULTIPLY", "2+3𝑖", "2-3𝑖"], {A: 13, R: 13, I: 0}, kind="edge"),
    Case("power 0", ["POWER", "2+𝑖", 0], {A: 1}, kind="edge"),
    Case("zero to a positive power", ["POWER", 0, 3], {A: 0}, kind="edge"),
    Case("divide by 0", ["DIVIDE", "1+𝑖", 0], shows=["CANNOT DIVIDE"], kind="invalid"),
    Case("zero to the power 0", ["POWER", 0, 0], shows=["0 NEEDS A POWER"], kind="invalid"),
    Case("power not whole", ["POWER", "1+𝑖", 0.5], shows=["THE POWER MUST"], kind="invalid"),
    Case("complex power", ["POWER", "1+𝑖", "𝑖"], shows=["THE POWER MUST"], kind="invalid"),
    Case("power too large", ["POWER", "1+𝑖", 100], shows=["THE POWER MUST"], kind="invalid"),
    Case("answer too large", ["POWER", 1000, 99], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("huge number", ["ADD", "1ᴇ90", 1], shows=["NUMBERS ARE TOO"], kind="invalid"),
    Case("run again", ["ADD", 1, "𝑖", "AGAIN", "SUBTRACT", 1, "𝑖", "MAIN MENU"], {A: [1 + 1j, 1 - 1j]}),
]
