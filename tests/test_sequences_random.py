"""Random inputs for the sequences and number theory programs, checked with Python's exact arithmetic."""
import math
import random
from decimal import Decimal, localcontext
from fractions import Fraction

import pytest

from ti.interp import Machine, show
from ti.project import compile_all

FRACTIONS = [Fraction(n, d) for d in (1, 1, 1, 2, 3, 4, 5, 6, 7) for n in range(-9, 10)]


def run(name, *inputs):
    typed = [f"{x.numerator}/{x.denominator}" if isinstance(x, Fraction) and x.denominator > 1 else str(x)
             for x in inputs]
    return Machine(compile_all().tokens, typed).run(name)


def shown(machine, label):
    return [machine.values[i + 1] for i, line in enumerate(machine.lines[:-1]) if line == label]


def check(machine, label, wanted, context):
    """The decimal must be close, and an exact page must show exactly the right fraction."""
    values = shown(machine, label)
    assert values, (context, label, machine.lines)
    assert abs(float(values[0]) - wanted) <= 1e-9 * max(1e-3, abs(wanted)), (context, label, machine.lines)
    for value in values[1:]:
        assert Fraction(show(value)) == wanted, (context, label, machine.lines)


def factors(n):
    out, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = 1
    return out


@pytest.mark.parametrize("seed", range(3))
def test_arithmetic(seed):
    pick = random.Random(seed)
    for _ in range(60):
        a, d = pick.choice(FRACTIONS), pick.choice(FRACTIONS)
        m, n = pick.sample(range(1, 30), 2)
        p = pick.randint(1, 60)
        term = lambda k: a + (k - 1) * d
        got = run("ARITHSEQ", "MISSING TERM", m, term(m), n, term(n), p)
        for label, wanted in (("D=", d), ("A1=", a), ("TERM N=", term(p))):
            check(got, label, wanted, (a, d, m, n, p))
        check(run("ARITHSEQ", "NTH TERM", a, d, p), "TERM N=", term(p), (a, d, p))
        total = p * (a + term(p)) / 2
        check(run("ARITHSER", "USE A1, D, N", a, d, p), "SUM=", total, (a, d, p))
        if d:
            assert [int(v) for v in shown(run("ARITHSEQ", "FIND N", a, d, term(p)), "N=")] == [p], (a, d, p)
            check(run("ARITHSER", "USE A1, AN, D", a, term(p), d), "N=", p, (a, d, p))
            counts = sorted({k for k in range(1, 400) if k * (a + term(k)) / 2 == total})
            assert [int(v) for v in shown(run("ARITHSER", "N FROM SUM", a, d, total), "N=")] == counts, (a, d, p)


@pytest.mark.parametrize("seed", range(3))
def test_geometric(seed):
    pick = random.Random(seed)
    nonzero = [f for f in FRACTIONS if f]
    for _ in range(60):
        a, r = pick.choice(nonzero), pick.choice(nonzero)
        m, n = pick.sample(range(1, 9), 2)
        p = pick.randint(1, 10)
        term = lambda k: a * r ** (k - 1)
        got = run("GEOSEQ", "MISSING TERM", m, term(m), n, term(n), p)
        twice = (n - m) % 2 == 0
        assert ("2 RATIOS WORK" in got.lines) == twice
        ratios = [abs(r), -abs(r)] if twice else [r]
        for label, power in (("R=", None), ("A1=", 1), ("TERM N=", p)):
            wanted = [q if power is None else term(m) * q ** (power - m) for q in ratios]
            for value in shown(got, label):
                exact = Fraction(show(value)) if "/" in show(value) else None
                assert any(exact == w if exact is not None else abs(float(value if not hasattr(value, "value")
                           else value.value) - w) <= 1e-9 * abs(w) for w in wanted), (a, r, m, n, p, got.lines)
        check(run("GEOSER", "FINITE SUM", a, r, p), "SUM=", sum(term(k) for k in range(1, p + 1)), (a, r, p))
        if abs(r) != 1:
            assert [int(v) for v in shown(run("GEOSEQ", "FIND N", a, r, term(p)), "N=")] == [p], (a, r, p)
        if abs(r) < 1:
            total = a / (1 - r)
            check(run("GEOSER", "INFINITE SUM", a, r), "SUM=", total, (a, r))
            check(run("GEOSER", "A1 FROM SUM", total, r), "A1=", a, (a, r))
            check(run("GEOSER", "R FROM SUM", total, a), "R=", r, (a, r))


@pytest.mark.parametrize("seed", range(3))
def test_whole_numbers(seed):
    pick = random.Random(seed)
    for _ in range(40):
        n = pick.choice([pick.randint(2, 500), pick.randint(2, 10 ** 6), pick.randint(2, 10 ** 10 - 1)])
        lines = run("PRIMEFAC", n).lines
        if factors(n) == {n: 1}:
            assert "N IS PRIME" in lines, n
        else:
            text = "*".join(f"{p}^{e}" if e > 1 else str(p) for p, e in factors(n).items())
            assert "".join(lines[lines.index("FACTORS:") + 1:]) == text, n
            assert all(len(line) <= 16 for line in lines), n

        n = pick.choice([pick.randint(1, 500), pick.randint(1, 10 ** 8 - 1)])
        found = [int(v) for v in shown(run("DIVISORS", n), "(ARROWS SCROLL)")[0]]
        assert found == [d for d in range(1, n + 1) if n % d == 0] if n < 5000 else \
            len(found) == math.prod(e + 1 for e in factors(n).values()) and all(n % d == 0 for d in found) and \
            found == sorted(set(found)), n

        values = [pick.randint(1, pick.choice([60, 1000, 10 ** 6])) for _ in range(pick.randint(2, 5))]
        got = run("GCFLCM", len(values), *values)
        assert show(shown(got, "GCF=")[0]) == str(math.gcd(*values)), values
        lcm = math.lcm(*values)
        assert [show(v) for v in shown(got, "LCM=")] == ([str(lcm)] if lcm < 10 ** 12 else []), values

        size = pick.choice([50, 10 ** 10 - 1])
        a, b = pick.randint(-size, size), pick.choice([-1, 1]) * pick.randint(1, size)
        got = run("REMAINDR", "DIVIDE A BY B", a, b)
        q, r = int(shown(got, "QUOTIENT=")[0]), int(shown(got, "REMAINDER=")[0])
        assert a == q * b + r and 0 <= r < abs(b), (a, b)
        k, b = pick.randint(1, size), pick.randint(1, pick.choice([12, 10 ** 6]))
        assert int(shown(run("REMAINDR", "POWER A^K BY B", a, k, b), "REMAINDER=")[0]) == pow(a, k, b), (a, k, b)


@pytest.mark.parametrize("seed", range(3))
def test_scientific_notation(seed):
    pick = random.Random(seed)
    work = {"ADD": Decimal.__add__, "SUBTRACT": Decimal.__sub__, "MULTIPLY": Decimal.__mul__,
            "DIVIDE": Decimal.__truediv__}
    for _ in range(100):
        a, c = (Decimal(pick.choice([-1, 1]) * pick.randint(1, 99999)).scaleb(-4) for _ in range(2))
        b = pick.randint(-20, 20)
        d = b + pick.randint(-6, 6)
        for tool, fn in work.items():
            got = run("SCINOT", tool, a, b, c, d)
            with localcontext() as context:
                context.prec = 40
                wanted = fn(a.scaleb(b), c.scaleb(d))
            if not wanted:
                assert "RESULT=" in got.lines
                continue
            m, e = shown(got, "C=")[0], int(shown(got, "E=")[0])
            assert 1 <= abs(m) < 10, (tool, a, b, c, d)
            assert abs(Decimal(m).scaleb(e) - wanted) <= abs(wanted) * Decimal("1e-12"), (tool, a, b, c, d)
            text = show(shown(got, "DECIMAL=")[0]).replace("⁻", "-")
            if text != "TOO LONG TO SHOW":
                assert abs(Decimal(text) - wanted) <= abs(wanted) * Decimal("1e-12"), (tool, a, b, c, d, text)
                assert not ("." in text and text.endswith("0")), text
