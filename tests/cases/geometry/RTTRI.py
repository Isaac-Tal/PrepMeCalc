"""Right Triangle Solver. Expected values come from the Pythagorean theorem and Python's trig functions."""
from math import atan2, cos, degrees, hypot, radians, sin, sqrt, tan

from ti.harness import Case


def result(a, b):
    c, u = hypot(a, b), degrees(atan2(a, b))
    return {"LEG A=": a, "LEG B=": b, "HYPOTENUSE=": c, "ANGLE A=": u, "ANGLE B=": 90 - u, "AREA=": a * b / 2,
            "PERIMETER=": a + b + c}


def exact(a, b, **text):
    out = result(a, b)
    for key, value in text.items():
        label = {"hyp": "HYPOTENUSE=", "leg": "LEG B="}[key]
        out[label] = [out[label], value]
    return out


CASES = [
    Case("two legs 3 and 4", ["TWO LEGS", 3, 4], {**result(3, 4), "SIN A=COS B=": "3/5", "COS A=SIN B=": "4/5",
         "TAN A=": "3/4"}, hides=["EXACT"]),
    Case("two legs with a radical", ["TWO LEGS", 2, 6], exact(2, 6, hyp="2√(10)"), ["EXACT VALUE"]),
    Case("radical without a number in front", ["TWO LEGS", 1, 1], exact(1, 1, hyp="√(2)")),
    Case("leg and hypotenuse", ["LEG+HYPOTENUSE", 5, 13], {**result(5, 12), "SIN A=COS B=": "5/13",
         "TAN A=": "5/12"}, hides=["EXACT"]),
    Case("leg and hypotenuse with a radical", ["LEG+HYPOTENUSE", 4, 12], exact(4, sqrt(128), leg="8√(2)")),
    Case("leg and opposite angle", ["LEG+OPP ANGLE", 7, 35], result(7, 7 / tan(radians(35)))),
    Case("leg and adjacent angle", ["LEG+ADJ ANGLE", 7, 35], result(7, 7 * tan(radians(35)))),
    Case("hypotenuse and angle", ["HYP+ANGLE", 20, 30], result(10, 20 * cos(radians(30)))),
    Case("decimal legs", ["TWO LEGS", 1.5, 2], result(1.5, 2), hides=["EXACT"]),
    Case("large whole legs", ["TWO LEGS", 1999, 2000], exact(1999, 2000, hyp=f"√({1999**2 + 2000**2})"), kind="edge"),
    Case("too large for the exact form", ["TWO LEGS", 90001, 90002], result(90001, 90002), hides=["EXACT"], kind="edge"),
    Case("square of a prime under the root", ["TWO LEGS", 20, 99], result(20, 99), hides=["EXACT"], kind="edge"),
    Case("very small angle", ["HYP+ANGLE", 1000, 0.001], result(1000 * sin(radians(0.001)), 1000 * cos(radians(0.001))),
         kind="edge"),
    Case("hypotenuse barely longer", ["LEG+HYPOTENUSE", 100, 100.0001], result(100, sqrt(0.0001 * 200.0001)),
         kind="edge"),
    Case("hypotenuse too short", ["LEG+HYPOTENUSE", 5, 4], shows=["NO SOLUTION", "THAN THE LEG"], kind="invalid"),
    Case("hypotenuse equal to leg", ["LEG+HYPOTENUSE", 5, 5], shows=["NO SOLUTION"], kind="invalid"),
    Case("angle of 90", ["LEG+OPP ANGLE", 5, 90], shows=["ANGLE MUST BE"], kind="invalid"),
    Case("angle over 90", ["HYP+ANGLE", 5, 120], shows=["ANGLE MUST BE"], kind="invalid"),
    Case("negative leg", ["TWO LEGS", -3, 4], shows=["SIZES MUST BE"], kind="invalid"),
    Case("complex leg", ["LEG+ADJ ANGLE", "4𝑖", 30], shows=["SIZES MUST BE"], kind="invalid"),
    Case("again, then leave", ["TWO LEGS", 6, 8, "AGAIN", "MAIN MENU"], {"HYPOTENUSE=": 10}),
]
