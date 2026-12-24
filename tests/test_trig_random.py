"""Random trigonometry inputs, checked against Python's math module instead of fixed answers."""
import math
import random
import re
from fractions import Fraction

import pytest

from ti.interp import Machine, show
from ti.project import compile_all

PROGRAMS = compile_all().tokens
MODES = [False, True]


def run(name, *inputs, degree):
    """Values shown after each label, in order."""
    machine = Machine(PROGRAMS, list(inputs), degree=degree).run(name)
    found = {}
    for line, value in zip(machine.lines, machine.values[1:]):
        if line.endswith("="):
            found.setdefault(line, []).append(value)
    return found, machine.lines


def close(got, want, tol=1e-9):
    got = float(got.value) if hasattr(got, "value") else float(got)
    return abs(got - want) <= tol * max(1, abs(want))


def exact(lines, label):
    """Evaluate an exact line such as 'SEC=⁻2√(3)/3'."""
    text = next(line for line in lines if re.match(re.escape(label) + r"[ ⁻]", line))[len(label):]
    text = re.sub(r"(\d)√", r"\1*√", text).replace("⁻", "-").replace("√(", "R(").strip()
    return None if text == "UNDEF" else eval(text, {"__builtins__": {}, "R": math.sqrt})


@pytest.mark.parametrize("degree", MODES)
def test_every_special_angle(degree):
    """All multiples of 30 and 45 degrees over four turns, typed in both units."""
    for d in [n for n in range(-720, 721, 15) if n % 30 == 0 or n % 45 == 0]:
        k = Fraction(d, 180)
        s, c = (0 if abs(v) < 1e-9 else v for v in (math.sin(math.radians(d)), math.cos(math.radians(d))))
        ratio = lambda a, b: None if b == 0 else a / b
        wanted = {"SIN=": s, "COS=": c, "TAN=": ratio(s, c), "CSC=": ratio(1, s), "SEC=": ratio(1, c),
                  "COT=": ratio(c, s)}
        for unit, typed in (("DEGREES", d), ("RADIANS", f"{k.numerator}π/{k.denominator}")):
            found, lines = run("TRIGFUNC", unit, typed, degree=degree)
            for label, want in wanted.items():
                got = exact(lines, label)
                if want is None:
                    assert got is None and show(found[label][0]) == "UNDEFINED", (typed, label)
                else:
                    assert close(got, want) and close(found[label][0], want), (typed, label)
            found, lines = run("UNITCIRC", unit, typed, degree=degree)
            turn = 1 if unit == "DEGREES" else math.pi / 180
            assert close(found["COTERMINAL="][0], d % 360 * turn), typed
            assert close(found["REFERENCE="][0], min(d % 180, -d % 180) * turn), typed
            assert close(found["MULTIPLE OF π="][0], d % 360 / 180), typed
            assert ("ON AN AXIS" in lines) == (d % 90 == 0), typed
            assert close(exact(lines, "X=COS="), c) and close(exact(lines, "Y=SIN="), s), typed
            assert exact(lines, "TAN=") is None if c == 0 else close(exact(lines, "TAN="), s / c), typed


@pytest.mark.parametrize("degree", MODES)
def test_ordinary_angles(degree):
    pick = random.Random(1)
    for _ in range(150):
        unit = pick.choice(["DEGREES", "RADIANS"])
        x = round(pick.uniform(-800, 800), 2) + 0.003
        text = f"{x:.3f}"
        x = float(text)
        angle = math.radians(x) if unit == "DEGREES" else x
        found, _ = run("TRIGFUNC", unit, text, degree=degree)
        for label, want in {"SIN=": math.sin(angle), "COS=": math.cos(angle), "TAN=": math.tan(angle),
                            "CSC=": 1 / math.sin(angle), "SEC=": 1 / math.cos(angle)}.items():
            assert close(found[label][0], want, 1e-8), (unit, text, label)
        found, _ = run("UNITCIRC", unit, text, degree=degree)
        assert int(found["QUADRANT="][0]) == int(angle % (2 * math.pi) // (math.pi / 2)) + 1, (unit, text)


@pytest.mark.parametrize("degree", MODES)
def test_inverse_answers_are_all_the_angles(degree):
    pick = random.Random(2)
    ratios = {"SIN": math.sin, "COS": math.cos, "TAN": math.tan, "CSC": lambda t: 1 / math.sin(t),
              "SEC": lambda t: 1 / math.cos(t), "COT": lambda t: 1 / math.tan(t)}
    for _ in range(200):
        name = pick.choice(list(ratios))
        size = pick.uniform(1.01, 9) if name in ("CSC", "SEC") else pick.uniform(0.01, 0.99)
        text = f"{pick.choice([-1, 1]) * size:.4f}"
        found, _ = run("INVTRIG", name, text, degree=degree)
        angles = [float(found[f"ANGLE {i}="][0]) for i in (1, 2)]
        assert 0 <= angles[0] < angles[1] < 360, (name, text)
        for angle in angles + [float(found["DEGREES="][0])]:
            assert abs(ratios[name](math.radians(angle)) - float(text)) < 1e-7, (name, text)


def solve(a, b, c):
    """Angles, area and perimeter from three sides."""
    turn = lambda x, y, z: math.degrees(math.acos((y * y + z * z - x * x) / (2 * y * z)))
    s = (a + b + c) / 2
    return [turn(a, b, c), turn(b, a, c), turn(c, a, b), math.sqrt(s * (s - a) * (s - b) * (s - c)), 2 * s]


LABELS = ["ANGLE A=", "ANGLE B=", "ANGLE C=", "AREA=", "PERIMETER=", "SIDE A=", "SIDE B=", "SIDE C="]


@pytest.mark.parametrize("degree", MODES)
def test_random_triangles(degree):
    """The same random triangle must come back from every combination of known parts."""
    pick = random.Random(3)
    for _ in range(80):
        while True:
            a, b, c = (round(pick.uniform(1, 40), 1) for _ in range(3))
            if 2 * max(a, b, c) < 0.99 * (a + b + c):
                break
        want = solve(a, b, c) + [a, b, c]
        angle_a, angle_b, angle_c = (f"{v:.12f}" for v in want[:3])
        for name, inputs in (("LAWCOS", ["SSS", a, b, c]), ("LAWCOS", ["SAS", a, b, angle_c]),
                             ("LAWSINES", ["AAS", angle_a, angle_b, a]), ("LAWSINES", ["ASA", angle_a, angle_b, c])):
            found, _ = run(name, *inputs, degree=degree)
            for label, value in zip(LABELS, want):
                assert close(found[label][0], value, 1e-8), (inputs, label)


@pytest.mark.parametrize("degree", MODES)
def test_ambiguous_case_finds_every_triangle(degree):
    """Side C solves c² - 2bc cos(A) + b² - a² = 0, so its positive roots count the triangles."""
    pick = random.Random(4)
    counts = set()
    for _ in range(250):
        angle, a, b = pick.randint(5, 170), pick.randint(1, 20), pick.randint(1, 20)
        middle = b * math.cos(math.radians(angle))
        inside = middle ** 2 - b * b + a * a
        if abs(inside) < 1e-6:
            continue  # exactly one right triangle; covered by fixed cases
        roots = [middle + r * math.sqrt(inside) for r in (1, -1)] if inside > 0 else []
        roots = [r for r in roots if r > 1e-9]
        found, lines = run("LAWSINES", "SSA", angle, a, b, degree=degree)
        shown = found.get("SIDE C=", [])
        counts.add(len(roots))
        assert len(shown) == len(roots) and ("NO SOLUTION" in lines) == (not roots), (angle, a, b)
        for i, side in enumerate(roots):
            want = solve(a, b, side) + [a, b, side]
            for label, value in zip(LABELS, want):
                assert close(found[label][-len(roots) + i], value, 1e-6), (angle, a, b, label)
    assert counts == {0, 1, 2}


@pytest.mark.parametrize("degree", MODES)
def test_wave_repeats_and_peaks(degree):
    """Check the reported period, shift and extremes against the function itself."""
    pick = random.Random(5)
    for _ in range(80):
        a, b, c, d = (pick.choice([-1, 1]) * pick.randint(1, 40) / 4 for _ in range(4))
        form = pick.choice(["A*F(BX+C)+D", "A*F(B(X-C))+D"])
        found, _ = run("TRIGWAVE", "SINE OR COSINE", form, "RADIANS", a, b, c, d, degree=degree)
        f = lambda x: a * math.sin(b * x + c if "X+C" in form else b * (x - c)) + d
        period, shift = float(found["PERIOD="][0]), float(found["PHASE SHIFT="][0])
        assert abs(f(shift) - d) < 1e-7 and abs(f(0.3 + period) - f(0.3)) < 1e-7
        assert abs(f(0.3 + period / 2) + f(0.3) - 2 * d) < 1e-7  # half a period flips it, so it is the smallest
        peaks = sorted(f(shift + period * k / 4) for k in (1, 3))
        assert close(found["MINIMUM="][0], peaks[0], 1e-7) and close(found["MAXIMUM="][0], peaks[1], 1e-7)
        assert close(found["AMPLITUDE="][0], abs(a)) and close(found["VERTICAL SHIFT="][0], d)
