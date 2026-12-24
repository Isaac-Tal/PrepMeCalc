"""Random lines, circles, points and polygons, checked against exact fractions instead of fixed answers."""
import math
import random
import re
from fractions import Fraction as F

import pytest

from ti.interp import Machine, show
from ti.project import compile_all


def run(name, *inputs, degree=False):
    m = Machine(compile_all().tokens, [typed(i) for i in inputs], degree=degree).run(name)
    return m, [line.replace("⁻", "-") for line in m.lines]


def typed(x):
    if isinstance(x, F) and x.denominator > 1:
        return f"{x.numerator}/{x.denominator}"
    return str(x)


def after(m, lines, label):
    return [float(m.values[i + 1]) if hasattr(m.values[i + 1], "adjusted") else m.values[i + 1].value
            for i, line in enumerate(lines) if line == label]


def near(a, b, tol=1e-9):
    return abs(float(a) - float(b)) <= tol * max(1, abs(float(b)))


def side(text, x, y):
    """Exact value of one side of a printed equation."""
    text = re.sub(r"(\d+)", r"F(\1)", text).replace("²", "**2")
    text = re.sub(r"(?<=[)])(?=[XY(])", "*", text)
    return eval(text, {"__builtins__": {}, "F": F, "X": x, "Y": y})


def holds(text, x, y):
    left, right = text.split("=")
    return side(left, x, y) == side(right, x, y)


def rational(pick, size=12):
    return F(pick.randint(-size, size), pick.choice([1, 1, 1, 2, 3, 4]))


@pytest.mark.parametrize("seed", range(3))
def test_line_equations(seed):
    pick = random.Random(seed)
    for _ in range(60):
        x, y, slope = rational(pick), rational(pick), rational(pick)
        if not slope:
            continue
        x2, y2 = x + 6, y + 6 * slope
        if pick.random() < 0.5:
            m, lines = run("LINEEQ", "POINT + SLOPE", x, y, slope)
        else:
            m, lines = run("LINEEQ", "2 POINTS", x, y, x2, y2)
        b = y - slope * x
        assert near(after(m, lines, "M=")[0], slope) and near(after(m, lines, "B=")[0], b)
        assert near(after(m, lines, "X-INTERCEPT=")[0], -b / slope)
        for title in ("SLOPE-INTERCEPT", "POINT-SLOPE", "STANDARD FORM"):
            text = lines[lines.index(title) + 1]
            if text == "TOO LONG TO SHOW":
                continue
            assert holds(text, x, y) and holds(text, x2, y2) and not holds(text, x, y + 1), text
        p, q, r = coefficients(text)
        assert p > 0 and math.gcd(p, q, r) == 1, text


def coefficients(text):
    p, q, r = re.fullmatch(r"(-?\d*)X([+-]\d*)Y=(-?\d+)", text).groups()
    whole = lambda s: int(s + "1") if s in ("", "-", "+") else int(s)
    return whole(p), whole(q), int(r)


@pytest.mark.parametrize("seed", range(3))
def test_parallel_and_perpendicular(seed):
    pick = random.Random(seed)
    for _ in range(60):
        slope, x, y = rational(pick), rational(pick), rational(pick)
        if not slope:
            continue
        m, lines = run("PARAPERP", "KNOWN SLOPE", slope, x, y)
        found = after(m, lines, "SLOPE=")
        texts = [t for t in lines if re.search("Y=", t) and "POINT" not in t]
        assert len(texts) == 4, lines
        for i, s in enumerate((slope, -1 / slope)):
            assert near(found[i], s)
            for text in texts[2 * i:2 * i + 2]:
                assert holds(text, x, y) and holds(text, x + 1, y + s) and not holds(text, x, y + 1), text


@pytest.mark.parametrize("seed", range(3))
def test_intersections(seed):
    pick = random.Random(seed)
    for _ in range(100):
        size = pick.choice([3, 20, 60])
        a, b, c, d, e, f = (pick.randint(-size, size) for _ in range(6))
        if not (a or b) or not (d or e):
            continue
        m, lines = run("INTERSCT", "AX+BY=C", a, b, c, d, e, f)
        w = a * e - b * d
        if not w:
            same = a * f == c * d and b * f == c * e
            assert ("SAME LINE" if same else "NO SOLUTION") in lines
            continue
        x, y = F(c * e - b * f, w), F(a * f - c * d, w)
        assert ("PERPENDICULAR" in lines) == (a * d + b * e == 0)
        assert near(after(m, lines, "X=")[0], x) and near(after(m, lines, "Y=")[0], y)
        assert ("EXACT POINT" in lines) == (x.denominator * y.denominator > 1)
        if "EXACT POINT" in lines:
            assert [after(m, lines, "X=")[1], after(m, lines, "Y=")[1]] == [x, y]


@pytest.mark.parametrize("seed", range(3))
def test_circles(seed):
    pick = random.Random(seed)
    for _ in range(60):
        h, k, a = rational(pick), rational(pick), pick.choice([1, 1, 2, -3])
        n = F(pick.randint(-3, 60), pick.choice([1, 2, 4]))
        m, lines = run("CIRCLEEQ", "GENERAL FORM", a, -2 * h * a, -2 * k * a, (h * h + k * k - n) * a)
        if n <= 0:
            assert ("NO REAL CIRCLE" if n else "SINGLE POINT") in lines
            continue
        assert near(after(m, lines, "CENTER X=")[0], h) and near(after(m, lines, "CENTER Y=")[0], k)
        assert near(after(m, lines, "RADIUS=")[0], math.sqrt(n))
        assert near(after(m, lines, "F=")[0], h * h + k * k - n)
        if "STANDARD FORM" in lines:
            left, right = lines[lines.index("STANDARD FORM") + 1].split("=")
            assert F(right) == n
            for x, y in ((0, 0), (1, 2), (-3, F(1, 7))):
                assert side(left, x, y) == (x - h) ** 2 + (y - k) ** 2


@pytest.mark.parametrize("seed", range(3))
def test_distances(seed):
    pick = random.Random(seed)
    for _ in range(80):
        size = pick.choice([5, 40, 2000])
        k = pick.choice([1, 1, 2, 3, 10])
        a, b, c, d = (F(pick.randint(-size, size), k) for _ in range(4))
        m, lines = run("DISTANCE", a, b, c, d)
        square = (a - c) ** 2 + (b - d) ** 2
        assert near(after(m, lines, "DISTANCE=")[0], math.sqrt(square))
        if "EXACT DISTANCE=" in lines:
            text = lines[lines.index("EXACT DISTANCE=") + 1]
            s, n, q = re.fullmatch(r"(\d*)(?:√\((\d+)\))?(?:/(\d+))?", text).groups()
            s, n, q = int(s or 1), int(n or 1), int(q or 1)
            assert F(s * s * n, q * q) == square and math.gcd(s, q) == 1, text
            assert all(n % (i * i) for i in range(2, math.isqrt(n) + 1)), text


@pytest.mark.parametrize("degree", [False, True])
def test_transformations(degree):
    pick = random.Random(1)
    for _ in range(80):
        g, h, k, x, y = (pick.randint(-9, 9) for _ in range(5))
        t = math.radians(g * 25)
        wanted = {
            ("ROTATE", "OTHER ANGLE", g * 25, h, k): (h + (x - h) * math.cos(t) - (y - k) * math.sin(t),
                                                     k + (x - h) * math.sin(t) + (y - k) * math.cos(t)),
        }
        if g:
            wanted["DILATE", g, h, k] = (h + g * (x - h), k + g * (y - k))
        # Mirror image: twice the foot of the perpendicular, minus the point.
        foot = F(x + g * (y - k), 1 + g * g)
        wanted["REFLECT", "LINE Y=MX+B", g, k] = (2 * foot - x, 2 * (g * foot + k) - y)
        for move, (u, v) in wanted.items():
            m, lines = run("TRANSFRM", *move, x, y, degree=degree)
            assert near(after(m, lines, "NEW X=")[0], u) and near(after(m, lines, "NEW Y=")[0], v), (move, x, y)


@pytest.mark.parametrize("seed", range(3))
def test_polygons(seed):
    pick = random.Random(seed)
    for _ in range(40):
        n = pick.randint(3, 7)
        points = [(pick.randint(-9, 9), pick.randint(-9, 9)) for _ in range(n)]
        m, lines = run("COORAREA", n, *(v for p in points for v in p))
        sides = list(zip(points, points[1:] + points[:1]))
        turn = lambda p, q, r: (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
        crosses = any(turn(*s, t[0]) * turn(*s, t[1]) < 0 and turn(*t, s[0]) * turn(*t, s[1]) < 0
                      for i, s in enumerate(sides) for t in sides[i + 1:])
        area = abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in sides)) / 2
        if crosses:
            assert "SIDES CROSS" in lines, points
        elif not area:
            assert "AREA IS 0" in lines, points
        else:
            assert after(m, lines, "AREA=") == [area], points
            assert near(after(m, lines, "PERIMETER=")[0], sum(math.dist(p, q) for p, q in sides))


@pytest.mark.parametrize("seed", range(3))
def test_parabolas(seed):
    pick = random.Random(seed)
    for _ in range(60):
        a, h, k = rational(pick), rational(pick), rational(pick)
        if not a:
            continue
        b, c = -2 * a * h, a * h * h + k
        x = h + pick.randint(1, 6)
        for given in (("Y=AX²+BX+C", a, b, c), ("Y=A(X-H)²+K", a, h, k),
                      ("VERTEX+POINT", h, k, x, a * (x - h) ** 2 + k)):
            m, lines = run("PARABOLA", *given)
            for label, wanted in {"VERTEX X=": h, "VERTEX Y=": k, "FOCUS Y=": k + 1 / (4 * a),
                                  "DIRECTRIX Y=": k - 1 / (4 * a), "Y-INTERCEPT=": c, "A=": a}.items():
                got = after_last(m, lines, label)
                assert near(got, wanted), (given, label)
            if k * a > 0:
                assert "NO X-INTERCEPTS" in lines
            elif not k:
                assert near(after_last(m, lines, "X-INTERCEPT="), h), given
            else:
                at = lines.index("X-INTERCEPTS=")
                for value, sign in ((m.values[at + 1], -1), (m.values[at + 2], 1)):
                    assert near(value, h + sign * math.sqrt(-k / a)), given


def after_last(m, lines, label):
    return after(m, lines, label)[-1]
