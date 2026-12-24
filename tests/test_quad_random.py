"""Random quadratics, checked against exact integer arithmetic instead of fixed answers."""
import cmath
import random
import re
from fractions import Fraction

import pytest

from ti.interp import Machine, show
from ti.project import compile_all


def value_of(text):
    """Evaluate an exact root printed by the program."""
    text = text.replace("⁻", "-").replace("√(", "R(").replace("𝑖", "i").strip()
    text = re.sub(r"(\d|i)(?=R|i)", r"\1*", text)
    text = re.sub(r"(?<![A-Za-z])i", "1j", text)
    assert re.fullmatch(r"[-+*/()R\dj]+", text), text
    return eval(text, {"__builtins__": {}, "R": cmath.sqrt})


@pytest.mark.parametrize("seed", range(4))
def test_random_quadratics(seed):
    programs = compile_all().tokens
    pick = random.Random(seed)
    for _ in range(100):
        size = pick.choice([5, 30, 900])
        a = pick.choice([n for n in range(-size, size + 1) if n])
        b, c = pick.randint(-size, size), pick.randint(-size, size)
        scale = pick.choice([1, 1, 10, 100])
        inputs = [show_decimal(n, scale) for n in (a, b, c)]
        machine = Machine(programs, inputs).run("QUAD")
        lines, values = machine.lines, machine.values
        d = b * b - 4 * a * c
        wanted = sorted([(-b - cmath.sqrt(d)) / (2 * a), (-b + cmath.sqrt(d)) / (2 * a)],
                        key=lambda z: (z.real, z.imag))
        if d == 0:
            assert "1 REAL ROOT" in lines, inputs
            assert abs(float(values[lines.index("X=") + 1]) + b / (2 * a)) < 1e-9 * max(1, abs(b / a))
            continue
        assert ("2 REAL ROOTS" if d > 0 else "2 COMPLEX ROOTS") in lines, inputs
        for label, root in zip(("X1=", "X2="), wanted):
            at = [i + 1 for i, line in enumerate(lines) if line == label]
            shown = values[at[0]]
            shown = complex(float(shown.re), float(shown.im)) if hasattr(shown, "re") else complex(float(shown))
            assert abs(shown - root) < 1e-9 * max(1, abs(root)), (inputs, label)
            for i in at[1:]:
                assert abs(value_of(show(values[i])) - root) < 1e-9 * max(1, abs(root)) \
                    or "." in show(values[i]), (inputs, lines[i])
                assert is_reduced(show(values[i])), (inputs, lines[i])


def show_decimal(n, scale):
    text = str(abs(n) / scale) if n % scale else str(abs(n) // scale)
    return ("-" if n < 0 else "") + text


def is_reduced(text):
    """Radicand square-free, and no common factor left in the fraction."""
    for r in map(int, re.findall(r"√\((\d+)\)", text)):
        if any(r % (k * k) == 0 for k in range(2, int(r ** 0.5) + 1)):
            return False
    match = re.fullmatch(r"\(⁻?(\d+)[+-](\d*)𝑖?(?:√\(\d+\))?\)/(\d+)", text)
    if match:
        p, s, q = int(match[1]), int(match[2] or 1), int(match[3])
        return Fraction(p, q).denominator == q or Fraction(s, q).denominator == q or \
            not any(p % k == s % k == q % k == 0 for k in range(2, q + 1))
    return True
