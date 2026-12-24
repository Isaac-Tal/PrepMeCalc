"""Polygon Solver. Expected values come from (N-2)x180, 360/N and N(N-3)/2."""
from ti.harness import Case


def result(n):
    return {"SIDES=": n, "ANGLE SUM=": 180 * (n - 2), "DIAGONALS=": n * (n - 3) // 2,
            "EACH INTERIOR=": 180 * (n - 2) / n, "EACH EXTERIOR=": 360 / n, "EXTERIOR SUM=": 360}


BAD = ["NO POLYGON WITH"]
CASES = [
    Case("octagon", ["SIDES", 8], result(8)),
    Case("angle sum 1260", ["ANGLE SUM", 1260], result(9)),
    Case("interior 144", ["INTERIOR ANGLE", 144], result(10), hides=["NEAREST"]),
    Case("exterior 24", ["EXTERIOR ANGLE", 24], result(15), hides=["NEAREST"]),
    Case("54 diagonals", ["DIAGONALS", 54], result(12)),
    Case("exact heptagon angle", ["INTERIOR ANGLE", "900/7"], result(7), hides=["NEAREST"]),
    Case("rounded heptagon angle", ["INTERIOR ANGLE", 128.57], result(7), ["NEAREST MATCH:"], kind="edge"),
    Case("rounded exterior angle", ["EXTERIOR ANGLE", 32.73], result(11), ["NEAREST MATCH:"], kind="edge"),
    Case("triangle has no diagonals", ["DIAGONALS", 0], result(3), kind="edge"),
    Case("triangle from interior angle", ["INTERIOR ANGLE", 60], result(3), kind="edge"),
    Case("largest polygon", ["SIDES", 1000000], result(1000000), kind="edge"),
    Case("two sides", ["SIDES", 2], shows=BAD, kind="invalid"),
    Case("fraction of a side", ["SIDES", 4.5], shows=BAD, kind="invalid"),
    Case("too many sides", ["SIDES", 1000001], shows=BAD, kind="invalid"),
    Case("impossible sum", ["ANGLE SUM", 500], shows=BAD, kind="invalid"),
    Case("impossible interior angle", ["INTERIOR ANGLE", 100], shows=BAD, kind="invalid"),
    Case("interior angle of 180", ["INTERIOR ANGLE", 180], shows=BAD, kind="invalid"),
    Case("exterior angle of 0", ["EXTERIOR ANGLE", 0], shows=BAD, kind="invalid"),
    Case("impossible diagonals", ["DIAGONALS", 10], shows=BAD, kind="invalid"),
    Case("negative", ["DIAGONALS", -5], shows=BAD, kind="invalid"),
    Case("complex", ["ANGLE SUM", "180𝑖"], shows=BAD, kind="invalid"),
    Case("too large", ["EXTERIOR ANGLE", "1ᴇ⁻98"], shows=BAD, kind="invalid"),
    Case("again, then leave", ["SIDES", 5, "AGAIN", "MAIN MENU"], result(5)),
]
