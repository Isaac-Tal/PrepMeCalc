"""Random geometry problems, checked against figures built from coordinates or by adding up pieces."""
import random
import re
from math import acos, cos, degrees, dist, gcd, isqrt, pi, radians, sin, sqrt

import pytest

from ti.interp import Frac, Machine, show
from ti.project import compile_all


@pytest.fixture(scope="module")
def programs():
    return compile_all().tokens


def run(programs, name, inputs, degree=False):
    """Every labelled value the program showed: {label: [values]}."""
    machine = Machine(programs, [str(i) for i in inputs], degree=degree).run(name)
    out = {}
    for label, value in zip(machine.lines, machine.values[1:]):
        if value is not None and label.endswith(("=", "TIMES")):
            number = value.value if isinstance(value, Frac) else value
            out.setdefault(label.strip(), []).append(show(value) if hasattr(value, "tokens") else float(number))
    return out


def near(got, want, tol=1e-8):
    return abs(got - want) <= tol * max(1, abs(want))


def triangle(pick):
    """Sides and angles of a triangle that is not extremely thin, from three random points."""
    while True:
        p, q, r = [(pick.uniform(-50, 50), pick.uniform(-50, 50)) for _ in range(3)]
        a, b, c = (round(x, 3) for x in (dist(q, r), dist(p, r), dist(p, q)))
        if min(a + b - c, a + c - b, b + c - a) > 0.5:
            angle = lambda x, y, z: degrees(acos((y * y + z * z - x * x) / (2 * y * z)))
            return (a, b, c), (angle(a, b, c), angle(b, a, c), angle(c, a, b))


@pytest.mark.parametrize("seed", range(4))
def test_triangle_every_way(programs, seed):
    """Whichever facts are given, the rest of the same triangle must come back."""
    pick = random.Random(seed)
    for _ in range(40):
        (a, b, c), (u, v, w) = triangle(pick)
        area = a * b * sin(radians(w)) / 2
        u, v, w = (round(x, 11) for x in (u, v, w))
        for given in (["3 SIDES (SSS)", a, b, c], ["SAS", a, b, w], ["ASA", c, u, v], ["AAS", a, u, v],
                      ["SSA", a, b, u]):
            got = run(programs, "TRIANGLE", given, degree=pick.random() < .5)
            want = {"SIDE A=": a, "SIDE B=": b, "SIDE C=": c, "ANGLE A=": u, "ANGLE B=": v, "ANGLE C=": w,
                    "AREA=": area, "PERIMETER=": a + b + c}
            count = len(got["AREA="])
            assert count == (2 if given[0] == "SSA" and u < 90 and a < b else 1), given
            matches = [all(near(got[k][-count:][i], want[k], 1e-6) for k in want) for i in range(count)]
            assert any(matches), (given, want, got)


def test_heron_exact(programs):
    pick = random.Random(5)
    seen = 0
    for _ in range(300):
        size = pick.choice([6, 20, 40])
        a, b, c = (pick.randint(1, size) for _ in range(3))
        q = (a + b + c) * (a + b - c) * (a + c - b) * (b + c - a)
        if min(a + b - c, a + c - b, b + c - a) <= 0:
            continue
        got = run(programs, "HERON", [a, b, c])
        assert near(got["AREA="][0], sqrt(q) / 4)
        if "EXACT AREA=" not in got:
            assert q >= 1e7 or (isqrt(q) ** 2 == q and isqrt(q) % 4 == 0), (a, b, c)
            continue
        seen += 1
        text = got["EXACT AREA="][0].strip()
        s, n, d = re.fullmatch(r"(\d*)(?:√\((\d+)\))?(?:/(\d+))?", text).groups()
        s, n, d = int(s or 1), int(n or 1), int(d or 1)
        assert s * s * n * 16 == q * d * d, (a, b, c, text)
        assert gcd(s, d) == 1 and all(n % (k * k) for k in range(2, isqrt(n) + 1)), text
    assert seen > 50


def test_right_triangle_exact(programs):
    pick = random.Random(6)
    for _ in range(200):
        a, b = pick.randint(1, 60), pick.randint(1, 60)
        legs = pick.random() < .5 or a == b
        a, b = (a, b) if legs else sorted((a, b))
        square = a * a + b * b if legs else b * b - a * a
        got = run(programs, "RTTRI", ["TWO LEGS" if legs else "LEG+HYPOTENUSE", a, b])
        shown = got["HYPOTENUSE=" if legs else "LEG B="]
        assert near(shown[0], sqrt(square))
        assert len(shown) == (1 if isqrt(square) ** 2 == square else 2), (a, b)
        if len(shown) == 2:
            s, n = re.fullmatch(r"(\d*)√\((\d+)\)", shown[1]).groups()
            assert int(s or 1) ** 2 * int(n) == square
            assert all(int(n) % (k * k) for k in range(2, isqrt(int(n)) + 1))


def test_sector_every_way(programs):
    pick = random.Random(7)
    for _ in range(60):
        r, t = round(pick.uniform(.1, 90), 2), round(pick.uniform(.5, 359), 1)
        arc, area = pi * r * t / 180, pi * r * r * t / 360
        want = {"RADIUS=": r, "ANGLE (DEG)=": t, "ANGLE (RAD)=": radians(t), "ARC LENGTH=": arc, "SECTOR AREA=": area}
        for given in (["RADIUS+ANGLE", "DEGREES", r, t], ["RADIUS+ARC", r, arc], ["RADIUS+AREA", r, area],
                      ["ANGLE+ARC", "DEGREES", arc, t], ["ANGLE+AREA", "RADIANS", area, radians(t)],
                      ["ARC+AREA", arc, area]):
            got = run(programs, "ARCSECT", given)
            assert all(near(got[k][-1], want[k]) for k in want), (given, got)


def shoelace(points):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(points, points[1:] + points[:1]))) / 2


def test_regular_polygon_every_way(programs):
    pick = random.Random(8)
    for _ in range(40):
        n, r = pick.randint(3, 40), pick.uniform(.5, 50)
        points = [(r * cos(2 * pi * k / n), r * sin(2 * pi * k / n)) for k in range(n)]
        side, area = dist(points[0], points[1]), shoelace(points)
        want = {"SIDE=": side, "APOTHEM=": r * cos(pi / n), "RADIUS=": r, "PERIMETER=": n * side, "AREA=": area}
        for label, value in want.items():
            got = run(programs, "REGPOLY", [n, label[:-1], value], degree=pick.random() < .5)
            assert all(near(got[k][0], want[k]) for k in want), (n, label, got)
        got = run(programs, "GEOM2D", ["MORE", "REGULAR POLY", n, "AREA", area])
        assert near(got["SIDE="][0], side) and near(got["PERIMETER="][0], n * side)


def test_quadrilaterals_from_coordinates(programs):
    pick = random.Random(9)
    for _ in range(60):
        # Trapezoid with bases on y=0 and y=h.
        h, long, start, short = pick.uniform(1, 20), pick.uniform(10, 40), pick.uniform(-8, 12), pick.uniform(1, 9)
        points = [(0, 0), (long, 0), (start + short, h), (start, h)]
        legs = dist(points[0], points[3]), dist(points[1], points[2])
        got = run(programs, "GEOM2D", ["MORE", "TRAPEZOID", "ALL SIDES", short, long, *legs])
        assert near(got["HEIGHT="][0], h, 1e-6) and near(got["AREA="][0], shoelace(points), 1e-6)
        # Kite with its symmetry axis on y=0.
        axis, x, y = pick.uniform(5, 40), pick.uniform(1, 4), pick.uniform(1, 20)
        points = [(0, 0), (x, y), (axis, 0), (x, -y)]
        got = run(programs, "GEOM2D", ["MORE", "KITE", "ALL SIDES", dist(points[0], points[1]),
                                       dist(points[1], points[2]), axis])
        assert near(got["OTHER DIAGONAL="][0], 2 * y, 1e-6) and near(got["AREA="][0], shoelace(points), 1e-6)


def test_pyramids_from_coordinates(programs):
    def face(p, q, r):
        u, v = [b - a for a, b in zip(p, q)], [b - a for a, b in zip(p, r)]
        return sqrt((u[1] * v[2] - u[2] * v[1]) ** 2 + (u[2] * v[0] - u[0] * v[2]) ** 2
                    + (u[0] * v[1] - u[1] * v[0]) ** 2) / 2

    pick = random.Random(10)
    for _ in range(60):
        a, b, h = (round(pick.uniform(1, 30), 2) for _ in range(3))
        ring = {"RECT PYRAMID": [(-a / 2, -b / 2, 0), (a / 2, -b / 2, 0), (a / 2, b / 2, 0), (-a / 2, b / 2, 0)],
                "SQ PYRAMID": [(-a / 2, -a / 2, 0), (a / 2, -a / 2, 0), (a / 2, a / 2, 0), (-a / 2, a / 2, 0)],
                "TRIANG PYRAMID": [(a / sqrt(3) * cos(2 * pi * k / 3), a / sqrt(3) * sin(2 * pi * k / 3), 0)
                                   for k in range(3)]}
        for name, base in ring.items():
            lateral = sum(face(p, q, (0, 0, h)) for p, q in zip(base, base[1:] + base[:1]))
            floor = shoelace([p[:2] for p in base])
            got = run(programs, "GEOM3D", ["MORE", name, *([a, b] if name[0] == "R" else [a]), h])
            assert near(got["VOLUME="][0], floor * h / 3) and near(got["LATERAL AREA="][0], lateral)
            assert near(got["TOTAL AREA="][0], lateral + floor)
