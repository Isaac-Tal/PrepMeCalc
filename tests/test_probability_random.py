"""Random inputs for the probability programs, checked against exact fractions."""
import random
from fractions import Fraction
from math import comb, perm

import pytest

from ti.interp import Frac, Machine, show
from ti.project import compile_all


def run(name, inputs):
    machine = Machine(compile_all().tokens, inputs).run(name)
    shown = {}
    for line, value in zip(machine.lines, machine.values[1:] + [None]):
        shown.setdefault(line, []).append(value)
    return machine, shown


def check(values, wanted):
    """The decimal is right, and a fraction page shows exactly the right fraction."""
    assert abs(float(values[0]) - float(wanted)) <= 1e-10 * abs(wanted)
    if len(values) > 1:
        assert isinstance(values[1], Frac) and values[1].value == wanted
    else:
        assert wanted.denominator == 1 or wanted.denominator > 999


@pytest.mark.parametrize("seed", range(150))
def test_toolkit(seed):
    pick = random.Random(seed)
    size = pick.choice([6, 52, 99])
    b, d = pick.randint(1, size), pick.randint(1, size)
    p, q = Fraction(pick.randint(0, b), b), Fraction(pick.randint(0, d), d)
    _, shown = run("PROBTOOL", ["INDEPENDENT", str(p), str(q)])
    check(shown["P(A AND B)="], p * q)
    assert float(shown["P(A OR B)="][0]) == pytest.approx(float(p + q - p * q))
    both = max(0, p + q - 1) + (min(p, q) - max(0, p + q - 1)) * Fraction(pick.randint(0, 4), 4)
    _, shown = run("PROBTOOL", ["A OR B", str(p), str(q), str(both)])
    check(shown["P(A OR B)="], p + q - both)
    assert float(shown["P(NEITHER)="][0]) == pytest.approx(float(1 - p - q + both), abs=1e-12)
    if q:
        _, shown = run("PROBTOOL", ["CONDITIONAL", str(both), str(q)])
        check(shown["P(A GIVEN B)="], both / q)


@pytest.mark.parametrize("seed", range(150))
def test_counting(seed):
    pick = random.Random(seed)
    n = pick.choice([12, 60, 300, 10 ** 6])
    n = pick.randint(0, n)
    r = pick.randint(0, min(n, pick.choice([4, 12, 400])))
    for menu, label, wanted in (("NPR: ORDERED", "N NPR R=", perm(n, r)),
                                ("NCR: UNORDERED", "N NCR R=", comb(n, r)), ("N^R: REPEATS", "N^R=", n ** r)):
        machine, shown = run("PERMCOMB", [menu, n, r])
        if wanted > 9 * 10 ** 99:
            assert "TOO LARGE FOR" in machine.lines
        elif label not in shown:
            assert wanted > 10 ** 99 * 0.7, (menu, n, r)
        else:
            assert abs(int(shown[label][0]) - wanted) <= wanted * 1e-11
            if wanted < 10 ** 13:
                assert int(shown[label][0]) == wanted
            assert len(shown[label]) == (2 if 10 ** 10 <= wanted < 10 ** 13 else 1)
            if len(shown[label]) == 2:
                assert show(shown[label][1]) == str(wanted)


@pytest.mark.parametrize("seed", range(150))
def test_binomial(seed):
    pick = random.Random(seed)
    n, bottom = pick.randint(1, pick.choice([4, 30, 200])), pick.choice([2, 3, 6, 10, 100])
    p = Fraction(pick.randint(0, bottom), bottom)
    j, k = sorted((pick.randint(0, n), pick.randint(0, n)))
    _, shown = run("BINOMPRB", ["FROM J TO K", n, str(p), j, k])
    check(shown["P(J≤X≤K)="], sum(comb(n, x) * p ** x * (1 - p) ** (n - x) for x in range(j, k + 1)))


@pytest.mark.parametrize("seed", range(150))
def test_expected_value(seed):
    pick = random.Random(seed)
    rows = [(Fraction(pick.randint(-500, 500), pick.choice([1, 1, 10, 100])), pick.randint(0, 20))
            for _ in range(pick.randint(1, 8))]
    total = sum(c for _, c in rows)
    if not total:
        rows[0], total = (rows[0][0], 1), 1
    mean = sum(x * c for x, c in rows) / total
    _, shown = run("EXPVALUE", ["PROBABILITIES", len(rows)] + [v for x, c in rows for v in (str(float(x)), f"{c}/{total}")])
    values = shown["EXPECTED VALUE="]
    assert float(values[0]) == pytest.approx(float(mean), rel=1e-10, abs=1e-12)
    if len(values) > 1:
        assert values[1].value == mean
    assert float(shown["VARIANCE="][0]) == pytest.approx(
        float(sum((x - mean) ** 2 * c for x, c in rows) / total), rel=1e-9, abs=1e-12)


def solvable(known, rows, cols):
    """Independent check: the unknown cells can be found when they form no cycle between rows and columns."""
    group = {("r", i): i for i in range(rows + 1)} | {("c", j): rows + 1 + j for j in range(cols + 1)}
    for i in range(rows + 1):
        for j in range(cols + 1):
            if not known[i][j]:
                a, b = group["r", i], group["c", j]
                if a == b:
                    return False
                group = {k: a if v == b else v for k, v in group.items()}
    return True


@pytest.mark.parametrize("seed", range(150))
def test_two_way(seed):
    pick = random.Random(seed)
    rows, cols = pick.randint(2, 4), pick.randint(2, 4)
    table = [[pick.randint(0, 90) for _ in range(cols)] for _ in range(rows)]
    table = [r + [sum(r)] for r in table]
    table.append([sum(c) for c in zip(*table)])
    hidden = pick.sample(range((rows + 1) * (cols + 1)), pick.randint(0, rows + cols + 1))
    known = [[i * (cols + 1) + j not in hidden for j in range(cols + 1)] for i in range(rows + 1)]
    typed = [v if k else -1 for r, s in zip(table, known) for v, k in zip(r, s)]
    machine, shown = run("TWOWAY", ["MISSING VALUES", rows, cols] + typed)
    assert machine.steps < 6000
    if solvable(known, rows, cols):
        assert [[int(v) for v in r] for r in shown["COLUMN = TOTALS"][0]] == table
    else:
        assert "NOT ENOUGH" in machine.lines
