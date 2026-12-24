"""Inscribed Angle Solver. An inscribed angle is half its arc; a central angle equals its arc."""
from ti.harness import Case


def result(arc):
    return {"ARC=": arc, "CENTRAL ANGLE=": arc, "INSCRIBED ANGLE=": arc / 2, "REST OF CIRCLE=": 360 - arc}


CASES = [
    Case("central 80", ["CENTRAL ANGLE", 80], result(80), hides=["SEMICIRCLE"]),
    Case("inscribed 35", ["INSCRIBED ANG", 35], result(70)),
    Case("arc 130.5", ["ARC", 130.5], result(130.5)),
    Case("crossing chords", ["CHORDS CROSS", 70, 40], {"ANGLE=": 55, "ANGLE BESIDE IT=": 125}),
    Case("two secants", ["SECANT/TANGENT", 110, 30], {"OUTSIDE ANGLE=": 40}),
    Case("quadrilateral in a circle", ["QUAD IN CIRCLE", 85, 110], {"ANGLE C=": 95, "ANGLE D=": 70}),
    Case("semicircle", ["INSCRIBED ANG", 90], result(180), ["SEMICIRCLE, SO"], kind="edge"),
    Case("two tangents", ["SECANT/TANGENT", 230, 130], {"OUTSIDE ANGLE=": 50}, kind="edge"),
    Case("reflex arc", ["ARC", 300], result(300), kind="edge"),
    Case("full circle", ["ARC", 360], shows=["AND BELOW 360"], kind="invalid"),
    Case("central angle too large", ["CENTRAL ANGLE", 400], shows=["AND BELOW 360"], kind="invalid"),
    Case("inscribed angle of 180", ["INSCRIBED ANG", 180], shows=["AND BELOW 180"], kind="invalid"),
    Case("chord arcs too large", ["CHORDS CROSS", 200, 160], shows=["BELOW 360"], kind="invalid"),
    Case("near arc larger", ["SECANT/TANGENT", 30, 110], shows=["FAR ARC MUST BE"], kind="invalid"),
    Case("secant arcs too large", ["SECANT/TANGENT", 300, 100], shows=["FAR ARC MUST BE"], kind="invalid"),
    Case("quadrilateral angle of 180", ["QUAD IN CIRCLE", 180, 90], shows=["AND BELOW 180"], kind="invalid"),
    Case("negative", ["CENTRAL ANGLE", -10], shows=["VALUES MUST BE"], kind="invalid"),
    Case("complex", ["ARC", "10𝑖"], shows=["VALUES MUST BE"], kind="invalid"),
    Case("negative near arc", ["SECANT/TANGENT", 30, -5], shows=["VALUES MUST BE"], kind="invalid"),
    Case("again, then leave", ["ARC", 90, "AGAIN", "MAIN MENU"], result(90)),
]
