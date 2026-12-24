"""Degree & Radian Converter. Expected values are 180 degrees = π radians, by hand."""
from math import pi

from ti.harness import Case

D, R, K = "FROM DEGREES", "FROM RADIANS", "FROM K*π"
REAL, LARGE = ["USE A REAL", "NUMBER"], ["NUMBER IS TOO", "LARGE"]


def same(degrees, multiple=None):
    return {"DEGREES=": degrees, "RADIANS=": degrees * pi / 180,
            "MULTIPLE OF π=": degrees / 180 if multiple is None else multiple}


CASES = [
    Case("150 degrees", [D, 150], same(150, "5/6")),
    Case("negative 45 degrees", [D, -45], same(-45, "-1/4")),
    Case("22.5 degrees", [D, 22.5], same(22.5, "1/8")),
    Case("more than a turn", [D, 540], same(540, "3")),
    Case("7π/12 radians", [R, "7π/12"], same(105, "7/12")),
    Case("1 radian is not a simple fraction of π", [R, 1], {"DEGREES=": 180 / pi, "RADIANS=": 1,
         "MULTIPLE OF π=": 1 / pi}),
    Case("negative radians", [R, "-2π/3"], same(-120, "-2/3")),
    Case("K = 5/3", [K, "5/3"], same(300, "5/3")),
    Case("K = 0.4", [K, 0.4], same(72, "2/5")),
    Case("0 degrees", [D, 0], same(0), kind="edge"),
    Case("0 radians", [R, 0], same(0), kind="edge"),
    Case("large but allowed", [R, "1ᴇ20"], {"DEGREES=": 180e20 / pi, "RADIANS=": 1e20}, kind="edge"),
    Case("complex degrees", [D, "𝑖"], shows=REAL, kind="invalid"),
    Case("complex radians", [R, "1+𝑖"], shows=REAL, kind="invalid"),
    Case("complex K", [K, "2𝑖"], shows=REAL, kind="invalid"),
    Case("huge degrees", [D, "1ᴇ98"], shows=LARGE, kind="invalid"),
    Case("huge radians", [R, "-1ᴇ99"], shows=LARGE, kind="invalid"),
    Case("huge K", [K, "1ᴇ99"], shows=LARGE, kind="invalid"),
    Case("run again", [D, 180, "AGAIN", R, "π/2", "MAIN MENU"], {"DEGREES=": [180, 90]}),
]
