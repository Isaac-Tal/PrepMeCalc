"""Random problems whose answers are built first or found with exact fractions, never by the programs."""
import random
from decimal import Decimal
from fractions import Fraction as F
from math import gcd, isqrt

import pytest

from ti.interp import Machine
from ti.project import compile_all

MINUS = str.maketrans("⁻", "-")


def run(name, *inputs, digits=10, max_steps=20000):
    """Returns (lines, {label: [values]}). Any calculator error or project-rule problem raises."""
    m = Machine(compile_all().tokens, list(inputs), compare_digits=digits, max_steps=max_steps).run(name)
    found = {}
    for label, value in zip(m.lines, m.values[1:]):
        if label[-1] in "=≤≥":
            found.setdefault(label, []).append(value)
    return [line.translate(MINUS).replace("𝑖", "i") for line in m.lines], found


def number(v):
    return complex(float(v.re), float(v.im)) if hasattr(v, "re") else complex(float(v))


def near(got, want, tol=1e-9):
    return abs(number(got) - complex(want)) <= tol * max(1, abs(complex(want)))


def expand(factors):
    """Multiply polynomials given as coefficient lists, highest power first."""
    out = [F(1)]
    for f in factors:
        new = [F(0)] * (len(out) + len(f) - 1)
        for i, a in enumerate(out):
            for j, b in enumerate(f):
                new[i + j] += a * b
        out = new
    return out


@pytest.mark.parametrize("seed", range(60))
def test_polyroot(seed):
    r = random.Random(seed)
    factors, reals, pairs = [], [], []
    while sum(len(f) - 1 for f in factors) < r.randint(2, 6):
        if r.random() < .3:
            a, b = r.randint(-5, 5), r.randint(1, 5)
            factors.append([1, -2 * a, a * a + b * b])
            pairs.append(complex(a, b))
        else:
            root = r.choice(reals) if reals and r.random() < .3 else r.choice([r.randint(-9, 9), r.randint(-9, 9) / 2])
            factors.append([1, -F(root)])
            reals.append(root)
    poly = expand(factors)
    if len(poly) < 3:
        poly, reals = expand([poly, [1, -3]]), reals + [3]
    lead = r.choice([1, -2, 3])
    poly = [str(Decimal((c * lead).numerator) / (c * lead).denominator) for c in poly]
    for digits in (10, 14):
        lines, found = run("POLYROOT", len(poly) - 1, *poly, digits=digits)
        got = [number(v) for v in found["X="]]
        want = sorted(reals) + [z for p in pairs for z in (p.conjugate(), p)]
        assert len(got) == len(want)
        assert [z.real for z in got if not z.imag] == pytest.approx(sorted(reals), rel=1e-6, abs=1e-9), (poly, got)
        for w in want:
            best = min(got, key=lambda z: abs(z - w))
            assert abs(best - w) < 1e-6 * max(1, abs(w)), (poly, got)
            got.remove(best)


def reduce(rows):
    """Exact row reduction. Returns None (no solution), 'many', or the solution."""
    rows, r, n = [[F(v) for v in row] for row in rows], 0, len(rows[0]) - 1
    for c in range(n):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        rows[r] = [v / rows[r][c] for v in rows[r]]
        for i in range(len(rows)):
            if i != r:
                rows[i] = [v - rows[i][c] * w for v, w in zip(rows[i], rows[r])]
        r += 1
    if any(row[n] for row in rows[r:]):
        return None
    return [row[n] for row in rows] if r == n else "many"


@pytest.mark.parametrize("seed", range(300))
def test_linsys(seed):
    r = random.Random(seed)
    n, top = r.choice([2, 3]), r.choice([2, 9, 50])
    rows = [[r.randint(-top, top) for _ in range(n + 1)] for _ in range(n)]
    if r.random() < .5:   # make the last row depend on the others, sometimes with a wrong constant
        k = [r.randint(-3, 3) for _ in range(n - 1)]
        rows[-1] = [sum(a * row[j] for a, row in zip(k, rows)) for j in range(n + 1)]
        rows[-1][-1] += r.choice([0, 0, 1])
    scale = r.choice([1, 1, 3, 7])   # thirds and sevenths test the rounding-error checks
    typed = [f"{v}/{scale}" if scale > 1 and i == 0 else v for i, row in enumerate(rows) for v in row]
    want = reduce(rows)
    lines, found = run("LINSYS", f"{n} EQUATIONS", *typed, digits=r.choice([10, 14]))
    if want is None:
        assert "NO SOLUTION" in lines, rows
    elif want == "many":
        assert "INFINITELY MANY" in lines, rows
    else:
        assert "1 SOLUTION" in lines, rows
        for label, w in zip("XYZ", want):
            assert near(found[label + "="][0], float(w)), (rows, want)
            if "EXACT SOLUTION" in lines and w.denominator > 1:
                assert found[label + "="][1].value == w


@pytest.mark.parametrize("seed", range(200))
def test_linsolve(seed):
    r = random.Random(seed)
    a, b, c, d = (r.randint(-12, 12) for _ in range(4))
    div = r.choice([1, 1, 2, 3])
    lines, found = run("LINSOLVE", "A(X+B)=C(X+D)", f"{a}/{div}", b, f"{c}/{div}", d)
    p, q = a - c, c * d - a * b
    if p:
        assert near(found["X="][0], q / p)
        if len(found["X="]) > 1:
            assert found["X="][1].value == F(q, p)
    else:
        assert ("NO SOLUTION" if q else "INFINITELY MANY") in lines


SIGNS = {"<": lambda v: v < 0, "≤": lambda v: v <= 0, ">": lambda v: v > 0, "≥": lambda v: v >= 0}


def shown_set(lines, values):
    """The solution set as displayed, from the lines after the inputs."""
    ops = {"<": lambda x, v: x < v - 1e-7, "≤": lambda x, v: x <= v + 1e-7,
           ">": lambda x, v: x > v + 1e-7, "≥": lambda x, v: x >= v - 1e-7, "=": lambda x, v: abs(x - v) < 1e-7}
    if "NO SOLUTION" in lines:
        return lambda x: False
    terms, joined = [], any
    for i, line in enumerate(lines[:-1]):
        if line == "EXCEPT X=":
            hole = float(values[i + 1])
            return lambda x: abs(x - hole) > 1e-7
        if line.startswith("EXACT"):
            break
        if line[0] in "XAO" and line[-1] in ops and isinstance(values[i + 1], Decimal):
            joined = all if line.startswith("AND") else joined
            terms.append((ops[line[-1]], float(values[i + 1])))
    if "ALL REAL NUMBERS" in lines:
        return lambda x: True
    assert terms, lines
    return lambda x: joined(op(x, v) for op, v in terms)


def run_set(name, *inputs):
    m = Machine(compile_all().tokens, list(inputs)).run(name)
    return shown_set(m.lines, m.values)


@pytest.mark.parametrize("seed", range(250))
def test_inequal(seed):
    r = random.Random(seed)
    sign = r.choice(list(SIGNS))
    if r.random() < .5:
        p, q, s, t = (r.randint(-5, 5) for _ in range(4))
        a, b, c = p * s, p * t + q * s, q * t
        f = lambda x: a * x * x + b * x + c
        shown = run_set("INEQUAL", "AX²+BX+C AND 0", sign, a, b, c)
        edges = [F(-q, p)] if p else []
        edges += [F(-t, s)] if s else []
    else:
        a, b, c = (r.randint(-9, 9) for _ in range(3))
        f = lambda x: a * x + b - c
        shown = run_set("INEQUAL", "AX+B AND C", sign, a, b, c)
        edges = [F(c - b, a)] if a else []
    for x in edges + [e + d for e in edges for d in (F(-1, 100), F(1, 100))] + [F(n, 2) for n in range(-30, 31)]:
        assert shown(float(x)) == SIGNS[sign](f(x)), (a, b, c, sign, x)


@pytest.mark.parametrize("seed", range(250))
def test_absval(seed):
    r = random.Random(seed)
    a, b, c = (r.randint(-6, 6) for _ in range(3))
    sign = r.choice(["=", *SIGNS])
    holds = SIGNS.get(sign, lambda v: v == 0)
    f = lambda x: abs(a * x + b) - c
    edges = [F(-b + s * c, a) for s in (1, -1, 0)] if a else []
    m = Machine(compile_all().tokens, [f"ABS(AX+B){sign}C", a, b, c]).run("ABSVAL")
    if sign == "=":
        want = sorted({x for x in edges if f(x) == 0})
        got = [float(v) for k, v in zip(m.lines, m.values[1:]) if k in ("X=", "X1=", "X2=") and isinstance(v, Decimal)]
        if a == 0:
            assert ("ALL REAL NUMBERS" if abs(b) == c else "NO SOLUTION") in m.lines
        else:
            assert sorted(set(got)) == pytest.approx([float(w) for w in want])
            assert ("NO SOLUTION" in m.lines) == (not want)
        return
    shown = shown_set(m.lines, m.values)
    for x in edges + [e + d for e in edges for d in (F(-1, 100), F(1, 100))] + [F(n, 2) for n in range(-30, 31)]:
        assert shown(float(x)) == holds(f(x)), (a, b, c, sign, x)


@pytest.mark.parametrize("seed", range(250))
def test_absval_linear_right_side(seed):
    r = random.Random(seed)
    a, b, c, d = (r.randint(-4, 4) for _ in range(4))
    lines, found = run("ABSVAL", "ABS(AX+B)=CX+D", a, b, c, d)
    good = lambda x: abs(a * x + b) == c * x + d
    want = {F(s * d - b, a - s * c) for s in (1, -1) if a != s * c}
    want = sorted(x for x in want if good(x))
    everywhere = sum(good(F(n)) for n in range(-200, 201)) > 3
    if everywhere:
        rays = {k: v for k, v in found.items() if k in ("X≥", "X≤")}
        assert "INFINITELY MANY" in lines or "ALL REAL NUMBERS" in lines
        for x in range(-200, 201):
            assert good(F(x)) == all(x >= float(v[0]) if k == "X≥" else x <= float(v[0]) for k, v in rays.items())
    elif want:
        got = [found[k][0] for k in ("X=", "X1=", "X2=") if k in found and isinstance(found[k][0], Decimal)]
        assert len(got) == len(want) and all(near(g, float(w)) for g, w in zip(got, want)), (a, b, c, d, want)
    else:
        assert "NO SOLUTION" in lines


@pytest.mark.parametrize("seed", range(200))
def test_radical(seed):
    r = random.Random(seed)
    cube = r.random() < .4
    p, q = r.randint(1, 40) * r.choice([1, -1]), r.randint(1, 40) * r.choice([1, -1])
    n = r.choice([r.randint(1, 60) * r.randint(1, 60) ** 2, r.randint(1, 10 ** 8), 4999 * 4999, 4999 * 5003])
    if cube:
        p, q, n = 1, 1, r.choice([1, -1]) * r.choice([r.randint(1, 60) * r.randint(1, 60) ** 3, r.randint(1, 10 ** 8)])
        n = max(min(n, 10 ** 8), -10 ** 8)
        lines, _ = run("RADICAL", "CUBE ROOT OF N", n)
    else:
        lines, _ = run("RADICAL", "A√(B)/C", p, n, q)
    k = 3 if cube else 2
    s = max(i for i in range(1, int(abs(n) ** (1 / k)) + 2) if abs(n) % i ** k == 0)
    top = F(p * s * (-1 if n < 0 else 1), q)
    rest = abs(n) // s ** k
    root = f"{'³' if cube else ''}√({rest})" if rest > 1 else ""
    text = ("-" if top < 0 else "") + ("" if abs(top.numerator) == 1 and root else str(abs(top.numerator))) + root
    text += f"/{top.denominator}" if top.denominator > 1 else ""
    assert lines[lines.index("SIMPLIFIED=") + 1] == text


@pytest.mark.parametrize("seed", range(200))
def test_fraction(seed):
    r = random.Random(seed)
    top = r.choice([12, 1000, 700000])
    a, c = r.randint(-top, top), r.randint(-top, top) or 1
    b, d = r.randint(1, top) * r.choice([1, -1]), r.randint(1, top)
    tool = r.choice(["ADD", "SUBTRACT", "MULTIPLY", "DIVIDE"])
    want = {"ADD": F(a, b) + F(c, d), "SUBTRACT": F(a, b) - F(c, d), "MULTIPLY": F(a, b) * F(c, d),
            "DIVIDE": F(a, b) / F(c, d)}[tool]
    lines, _ = run("FRACTION", tool, a, b, c, d)
    if "LARGE" not in lines:
        assert lines[lines.index("FRACTION=") + 1] == str(want)
        if "MIXED NUMBER=" in lines:
            whole, part = divmod(abs(want), 1)
            assert lines[lines.index("MIXED NUMBER=") + 1] == ("-" if want < 0 else "") + f"{whole} {part}"


@pytest.mark.parametrize("seed", range(150))
def test_decimal_to_fraction(seed):
    r = random.Random(seed)
    want = F(r.randint(-3000, 3000), r.randint(1, 3000))
    lines, _ = run("FRACTION", "DECIMAL→FRAC", f"{want.numerator}/{want.denominator}", digits=r.choice([10, 14]))
    assert lines[lines.index("FRACTION=") + 1] == str(want)


@pytest.mark.parametrize("seed", range(150))
def test_polydiv(seed):
    r = random.Random(seed)
    n = r.randint(1, 7)
    m = r.randint(1, min(n, 4))
    top = [r.randint(-9, 9) or 1 for _ in range(n + 1)]
    bottom = [r.choice([1, -1, 2, 3, 5])] + [r.randint(-6, 6) for _ in range(m)]
    if r.random() < .3:
        top = expand([bottom, top[:n - m + 1]])
    work = [F(v) for v in top]
    for i in range(n - m + 1):
        work[i] /= bottom[0]
        for j in range(1, m + 1):
            work[i + j] -= work[i] * bottom[j]
    lines, found = run("POLYDIV", "BY POLYNOMIAL", n, m, *top, *bottom)
    got = {}
    for label, values in found.items():
        if label.startswith("COEF OF"):
            got[int(label[-2])] = [float(v) for v in values]
        elif label == "CONSTANT=":
            got[0] = [float(v) for v in values]
    for power in range(n - m + 1):
        assert got[power][0] == pytest.approx(float(work[n - m - power]), rel=1e-9, abs=1e-9)
    for power in range(m):
        assert got[power][-1] == pytest.approx(float(work[n - power]), rel=1e-7, abs=1e-7)
    assert ("DIVIDES EVENLY," in lines) == (not any(work[n - m + 1:]))


@pytest.mark.parametrize("seed", range(200))
def test_factor_quadratic(seed):
    r = random.Random(seed)
    if r.random() < .7:
        p, q, s, t = (r.randint(-30, 30) or 1 for _ in range(4))
        k = r.choice([1, 1, -1, 2, 6])
        a, b, c = k * p * s, k * (p * t + q * s), k * q * t
    else:
        a, b, c = r.randint(1, 50), r.randint(-50, 50), r.randint(-50, 50)
    lines, found = run("FACTOR", "AX²+BX+C", a, b, c)
    disc = b * b - 4 * a * c
    if disc < 0 or isqrt(disc) ** 2 != disc:
        assert "NOT FACTORABLE" in lines
        return
    outside = int(found["OUTSIDE="][0]) if "OUTSIDE=" in found else 1
    parts = []
    for line in lines[lines.index("FACTORS=") + 1:]:
        x, rest = line.strip("()").split("X")
        parts.append([int(x or 1), int(rest or 0)])
    assert len(parts) == 2 and all(gcd(*f) == 1 and f[0] > 0 for f in parts)
    assert expand(parts + [[outside]]) == [a, b, c]


@pytest.mark.parametrize("seed", range(40))
def test_factor_pairs(seed):
    n = random.Random(seed).randint(1, 20000)
    lines, found = run("FACTOR", "FACTOR PAIRS", n)
    want = [f"{{{i} {n // i}}}" for i in range(1, isqrt(n) + 1) if n % i == 0]
    assert [x for x in lines if x[0] == "{"] == want and int(found["PAIRS="][0]) == len(want)


@pytest.mark.parametrize("seed", range(100))
def test_expsolve(seed):
    r = random.Random(seed)
    base, want = r.choice([2, 3, 5, 10]), F(r.randint(-12, 12), r.randint(1, 12))
    k = want.denominator
    lines, found = run("EXPSOLVE", "TWO BASES", base, k, 0, base, 0, want.numerator)
    assert near(found["X="][0], float(want)) and (len(found["X="]) == 1 or found["X="][1].value == want)
    assert (k > 1) == ("AS A FRACTION" in lines)


@pytest.mark.parametrize("seed", range(100))
def test_complex(seed):
    r = random.Random(seed)
    z, w = (complex(r.randint(-9, 9), r.randint(-9, 9)) for _ in range(2))
    w = w or 1 + 0j
    typed = [f"{int(v.real)}+{int(v.imag)}𝑖".replace("+-", "-") for v in (z, w)]
    tool, want = r.choice([("ADD", z + w), ("SUBTRACT", z - w), ("MULTIPLY", z * w), ("DIVIDE", z / w)])
    _, found = run("COMPLEX", tool, *typed)
    assert near(found["ANSWER="][0], want)
    if z:
        n = r.randint(-6, 9)
        _, found = run("COMPLEX", "POWER", typed[0], n)
        assert near(found["ANSWER="][0], z ** n)
