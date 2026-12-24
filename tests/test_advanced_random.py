"""Random and mode checks for the Advanced Mathematics programs, against exact or independent answers."""
import random
from fractions import Fraction

import pytest

from ti.interp import Machine
from ti.project import compile_all


def run(name, inputs, **settings):
    machine = Machine(compile_all().tokens, [str(i) for i in inputs], **settings).run(name)
    lines = [line.replace("⁻", "-") for line in machine.lines]
    return lines, {line: machine.values[i + 1] for i, line in enumerate(lines[:-1])}


def exact_rref(rows):
    a, row, det = [[Fraction(v) for v in r] for r in rows], 0, Fraction(1)
    for col in range(len(a[0])):
        pivot = next((r for r in range(row, len(a)) if a[r][col]), None)
        if pivot is None:
            det = Fraction(0)
            continue
        if pivot != row:
            a[row], a[pivot], det = a[pivot], a[row], -det
        det *= a[row][col]
        a[row] = [v / a[row][col] for v in a[row]]
        for r in range(len(a)):
            if r != row:
                a[r] = [v - a[r][col] * w for v, w in zip(a[r], a[row])]
        row += 1
        if row == len(a):
            break
    return a, row, det


def same(shown, wanted, tol=1e-8):
    return all(abs(float(v) - float(w)) <= tol * max(1, abs(w)) for r, s in zip(shown, wanted) for v, w in zip(r, s))


@pytest.mark.parametrize("seed", range(3))
def test_matrices(seed):
    pick = random.Random(seed)
    for _ in range(40):
        rows, cols = pick.randint(1, 5), pick.randint(1, 5)
        a = [[pick.randint(-9, 9) for _ in range(cols)] for _ in range(rows)]
        if rows > 1 and pick.random() < 0.5:   # dependent rows
            a[-1] = [2 * x - (a[0][i] if rows > 2 else 0) for i, x in enumerate(a[rows - 2])]
        wanted, rank, _ = exact_rref(a)
        _, shown = run("MATRIX", ["RREF", rows, cols, *sum(a, [])])
        assert same(shown["RREF="], wanted), a
        assert shown["RANK="] == rank, a

        n = min(rows, cols)
        square = [r[:n] for r in a[:n]]
        det = exact_rref(square)[2]
        lines, shown = run("MATRIX", ["DETERMINANT", n, *sum(square, [])])
        assert shown["DETERMINANT="] == det, square
        assert ("SINGULAR MATRIX" in lines) == (det == 0)
        lines, shown = run("MATRIX", ["INVERSE", n, *sum(square, [])])
        assert ("NO INVERSE" in lines) == (det == 0), square
        if det:
            joined = [r + [int(i == j) for j in range(n)] for i, r in enumerate(square)]
            assert same(shown["INVERSE="], [r[n:] for r in exact_rref(joined)[0]]), square


def test_polynomials():
    pick = random.Random(5)
    for _ in range(40):
        c = [pick.randint(-9, 9) for _ in range(5)]
        text = "+".join(f"({v})X^{i}" if i else f"({v})" for i, v in enumerate(c)).replace("-", "⁻")
        a, b = pick.uniform(-4, 0), pick.uniform(0.5, 4)
        f = lambda x: sum(v * x ** i for i, v in enumerate(c))
        whole = lambda x: sum(v * x ** (i + 1) / (i + 1) for i, v in enumerate(c))
        slope = sum(i * v * a ** (i - 1) for i, v in enumerate(c) if i)
        if not any(c):
            continue
        _, shown = run("INTEGRAL", [text, a, b])
        wanted = (whole(b) - whole(a)) / (b - a)   # "ABOUT=" appears twice; the last one is the average
        assert abs(float(shown["ABOUT="]) - wanted) < 1e-8 * max(1, abs(wanted)), (text, a, b)
        _, values = run("DERIV", [text, a])
        assert abs(float(values["F'(X) IS ABOUT="]) - slope) < 1e-6 * max(1, abs(slope)), (text, a)
        _, shown = run("LIMITS", ["X TO A NUMBER", text, a])
        assert abs(float(shown["LIMIT IS ABOUT="]) - f(a)) < 1e-5 * max(1, abs(f(a))), (text, a)
        _, shown = run("RIEMANN", ["MIDPOINT", text, a, b, 7])
        h = (b - a) / 7
        wanted = h * sum(f(a + (k + 0.5) * h) for k in range(7))
        assert abs(float(shown["MIDPOINT SUM="]) - wanted) < 1e-8 * max(1, abs(wanted))


def test_conics_points_satisfy_the_equation():
    """Rebuild each random general-form curve from what the program printed."""
    pick = random.Random(9)
    for _ in range(150):
        a, c = pick.choice([-3, -1, 1, 2, 4]), pick.choice([-5, -1, 1, 2, 9])
        d, e, f = (pick.randint(-20, 20) for _ in range(3))
        lines, shown = run("CONICS", ["GENERAL FORM", a, c, d, e, f])
        h, k = Fraction(-d, 2 * a), Fraction(-e, 2 * c)
        g = a * h * h + c * k * k - f
        if g == 0:
            assert "ONE POINT ONLY" in lines or "TWO LINES THAT" in lines
            continue
        if g / a < 0 and g / c < 0:
            assert "NO REAL POINTS" in lines
            continue
        assert abs(float(shown["CENTER X="]) - h) < 1e-9 and abs(float(shown["CENTER Y="]) - k) < 1e-9
        value = lambda x, y: a * x * x + c * y * y + d * x + e * y + f
        size = abs(a * h * h) + abs(c * k * k) + abs(f) + abs(g)
        if a == c:
            assert "CIRCLE" in lines
            assert abs(value(float(h) + float(shown["RADIUS="]), float(k))) < 1e-9 * size
            continue
        assert ("ELLIPSE" if a * c > 0 else "HYPERBOLA") in lines
        at = lines.index("VERTICES")
        page = lines[at:lines.index("FOCI")]
        first = [float(shown_value(lines, at + page.index(p))) for p in
                 (("X=", "AND X=", "Y=") if "AND X=" in page else ("Y=", "AND Y=", "X="))]
        points = [(first[0], first[2]), (first[1], first[2])] if "AND X=" in page else \
                 [(first[2], first[0]), (first[2], first[1])]
        assert all(abs(value(x, y)) < 1e-6 * float(size) for x, y in points), (a, c, d, e, f)


def shown_value(lines, i):
    return lines[i + 1].replace("E", "e")


@pytest.mark.parametrize("name, inputs", [
    ("DERIV", ["X", 1]), ("INTEGRAL", ["X", 0, 1]), ("LIMITS", ["X TO A NUMBER", "X", 1]),
    ("RIEMANN", ["ALL FOUR", "X", 0, 1, 2]), ("NEWTON", ["X-1", 2]),
])
def test_degree_mode_is_pointed_out(name, inputs):
    assert "USE RADIAN MODE" in run(name, inputs, degree=True)[0]
    assert "USE RADIAN MODE" not in run(name, inputs, degree=False)[0]
