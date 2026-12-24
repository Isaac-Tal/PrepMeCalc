"""Random data for the statistics programs, checked against Python's exact fractions and statistics module."""
import math
import random
import statistics as st
from fractions import Fraction

import pytest

from ti.interp import Machine
from ti.project import compile_all


def run(name, *inputs):
    """Run a program and return {label: value on the next line} and all lines."""
    m = Machine(compile_all().tokens, list(inputs)).run(name)
    return {line: m.values[i + 1] for i, line in enumerate(m.lines[:-1])}, m.lines


def near(shown, wanted):
    return math.isclose(float(shown), float(wanted), rel_tol=1e-9, abs_tol=1e-10)


def typed(values):
    return "{" + ",".join(str(float(v)) if v.denominator > 1 else str(v) for v in values) + "}"


def numbers(pick, count):
    size, scale = pick.choice([4, 50, 5000]), pick.choice([1, 1, 10, 100])
    return [Fraction(pick.randint(-size, size), scale) for _ in range(count)]


@pytest.mark.parametrize("seed", range(80))
def test_one_variable(seed):
    pick = random.Random(seed)
    values = numbers(pick, pick.randint(2, 12))
    data, inputs = values, ["DATA LIST", typed(values)]
    if seed % 2:
        freq = [pick.randint(0, 4) for _ in values]
        freq[0] += 2
        data = [v for v, f in zip(values, freq) for _ in range(f)]
        inputs = ["FREQ TABLE", typed(values), "{" + ",".join(map(str, freq)) + "}"]
    data = sorted(data)

    got, lines = run("DESCSTAT", *inputs)
    assert near(got["MEAN="], st.mean(data)) and near(got["MEDIAN="], st.median(data))
    assert near(got["RANGE="], data[-1] - data[0]) and near(got["SUM="], sum(data)) and got["COUNT="] == len(data)
    modes = sorted(st.multimode(data))
    if len(modes) == len(set(data)) > 1:
        assert "NO MODE" in lines
    elif len(modes) > 1:
        assert len(got["MODES="]) == len(modes) and all(map(near, got["MODES="], modes))
    else:
        assert near(got["MODE="], modes[0])

    got, _ = run("STDDEV", *inputs)
    for label, wanted in (("SAMPLE VARIANCE=", st.variance(data)), ("POPULATION VAR=", st.pvariance(data)),
                          ("SAMPLE SD (SX)=", st.stdev(data)), ("POPULATION SD=", st.pstdev(data))):
        assert near(got[label], wanted), label

    got, lines = run("QUARTILE", *inputs)
    half = len(data) // 2
    q1, q3 = st.median(data[:half]), st.median(data[-half:])
    low, high = q1 - Fraction(3, 2) * (q3 - q1), q3 + Fraction(3, 2) * (q3 - q1)
    for label, wanted in (("Q1=", q1), ("MEDIAN=", st.median(data)), ("Q3=", q3), ("LOW FENCE=", low),
                          ("HIGH FENCE=", high)):
        assert near(got[label], wanted), label
    # A table shows an outlier once per row, a list once per appearance.
    rows = sorted(v for v, f in zip(values, freq if seed % 2 else [1] * len(values)) if f)
    outliers = [v for v in rows if v < low or v > high]
    if outliers:
        assert len(got["OUTLIERS="]) == len(outliers) and all(map(near, got["OUTLIERS="], outliers))
    else:
        assert "NO OUTLIERS" in lines


@pytest.mark.parametrize("seed", range(80))
def test_regressions(seed):
    pick = random.Random(seed)
    count = pick.randint(2, 10)
    xs, ys = numbers(pick, count), numbers(pick, count)
    if len(set(xs)) == 1:
        xs[0] += 1
    at = numbers(pick, 1)[0]
    mx, my = st.mean(xs), st.mean(ys)
    sxx, syy = sum((x - mx) ** 2 for x in xs), sum((y - my) ** 2 for y in ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    slope = sxy / sxx
    got, lines = run("LINREG", typed(xs), typed(ys), "PREDICT Y", typed([at])[1:-1])
    assert near(got["SLOPE A="], slope) and near(got["INTERCEPT B="], my - slope * mx)
    assert near(got["PREDICTED Y="], my + slope * (at - mx))
    assert ("X IS OUTSIDE" in lines) == (not min(xs) <= at <= max(xs))
    if syy:
        assert near(got["R="], float(sxy) / math.sqrt(sxx * syy))
    else:
        assert "R IS UNDEFINED:" in lines

    xs = pick.sample(range(-10, 20), count)
    ys = [Fraction(pick.randint(1, 9000), 10) for _ in xs]
    fit = st.linear_regression(xs, [math.log(y) for y in ys])
    got, _ = run("EXPREG", typed([Fraction(x) for x in xs]), typed(ys), "PREDICT Y", 3)
    assert near(got["A="], math.exp(fit.intercept)) and near(got["B="], math.exp(fit.slope))
    assert near(got["PREDICTED Y="], math.exp(fit.intercept + 3 * fit.slope))


@pytest.mark.parametrize("seed", range(40))
def test_missing_parts_fit_back(seed):
    """Solve for a missing item, then check that adding it really gives the target."""
    pick = random.Random(seed)
    values = numbers(pick, pick.randint(1, 6))
    weights = [Fraction(pick.randint(1, 60), 2) for _ in values]
    total, points = sum(weights), sum(v * w for v, w in zip(values, weights))
    target, new = numbers(pick, 2)
    weight = Fraction(pick.randint(1, 40), 4)
    text = [typed([v])[1:-1] for v in (target, new, weight)]

    got, _ = run("WTDAVG", "MISSING VALUE", typed(values), typed(weights), text[0], text[2])
    assert near(got["MISSING VALUE="], (target * (total + weight) - points) / weight)
    got, lines = run("WTDAVG", "MISSING WEIGHT", typed(values), typed(weights), text[0], text[1])
    need = target * total - points
    if new == target:
        assert ("NO SOLUTION" if need else "INFINITELY MANY") in lines
    elif need / (new - target) < 0:
        assert "NO SOLUTION" in lines
    else:
        assert near(got["MISSING WEIGHT="], need / (new - target))

    sizes = [Fraction(pick.randint(1, 40)) for _ in values]
    got, _ = run("COMBMEAN", "COMBINE GROUPS", typed(values), typed(sizes))
    assert near(got["COMBINED MEAN="], sum(v * s for v, s in zip(values, sizes)) / sum(sizes))
