"""Run test cases against a compiled program and judge the results."""

from __future__ import annotations

import importlib.util
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path

from .interp import Cx, Frac, Machine, RunError, TIError, Unsupported, show

KINDS = ("normal", "edge", "invalid")


@dataclass
class Case:
    """One run of a program.

    inputs  what the user types or picks, in order. A menu choice is the option's exact text.
            When inputs run out, a menu with a QUIT option picks QUIT.
    expect  {"X1=": 2}: the value shown on the line after "X1=" must be 2 (number, complex,
            or exact text). A list checks repeated labels in order.
    shows   lines that must appear exactly.
    hides   text that must not appear anywhere.
    kind    "normal", "edge" or "invalid" (input the program must reject politely).
    """
    name: str
    inputs: list
    expect: dict = field(default_factory=dict)
    shows: list = field(default_factory=list)
    hides: list = field(default_factory=list)
    kind: str = "normal"
    tol: float = 1e-9
    max_steps: int = 20000


def load_cases(path: Path) -> list[Case]:
    spec = importlib.util.spec_from_file_location("cases_" + path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.CASES


def close(actual, wanted, tol):
    if isinstance(wanted, str):
        return show(actual).replace("⁻", "-").replace("𝑖", "i").strip() == wanted
    if isinstance(actual, Frac):
        actual = Decimal(actual.value.numerator) / actual.value.denominator
    if isinstance(actual, Cx):
        actual = complex(float(actual.re), float(actual.im))
    elif isinstance(actual, Decimal):
        actual = complex(float(actual))
    elif isinstance(actual, list):
        return isinstance(wanted, (list, tuple)) and len(actual) == len(wanted) and all(
            close(a, w, tol) for a, w in zip(actual, wanted))
    else:
        return False
    return abs(actual - wanted) <= tol * max(1e-3, abs(wanted)) if wanted else abs(actual) <= 1e-12


def run_case(programs: dict, name: str, case: Case) -> list[str]:
    """Problems found (empty means pass). Every case runs in four settings:
    Radian and Degree mode, and with 10- and 14-digit comparisons."""
    problems = []
    for degree in (False, True):
        for digits in (10, 14):
            where = f"{name}, {case.name!r} ({'degree' if degree else 'radian'}, {digits}-digit compare)"
            problems += [f"{where}: {p}" for p in _run_once(programs, name, case, degree, digits)]
    return problems


def _run_once(programs, name, case, degree, digits):
    machine = Machine(programs, case.inputs, compare_digits=digits, degree=degree, max_steps=case.max_steps)
    before = _user_data(machine)
    try:
        machine.run(name)
    except TIError as err:
        return [f"calculator error ERR:{err}; screen: {machine.lines}"]
    except Unsupported as err:
        return [f"the interpreter does not support {err}; add it to scripts/ti/interp.py with a test"]
    except RunError as err:
        return [str(err)]
    problems = []
    lines = [line.replace("⁻", "-").replace("𝑖", "i").strip() for line in machine.lines]
    for label, wanted in case.expect.items():
        found = [machine.values[i + 1] for i, line in enumerate(lines[:-1]) if line == label]
        wanted = wanted if isinstance(wanted, list) else [wanted]
        if len(found) != len(wanted):
            problems.append(f"{label!r} shown {len(found)} times, expected {len(wanted)}; screen: {lines}")
            continue
        for got, want in zip(found, wanted):
            if got is None or not close(got, want, case.tol):
                problems.append(f"{label} showed {show(got) if got is not None else None}, expected {want}")
    problems += [f"never showed {text!r}; screen: {lines}" for text in case.shows if text not in lines]
    problems += [f"should not show {text!r}" for text in case.hides if any(text in line for line in lines)]
    if _user_data(machine) != before:
        problems.append("changed the user's L₁ to L₆, Str1 to Str5 or [A] to [G]")
    return problems


def _user_data(m):
    return ([list(m.lists.get(f"L{s}", [])) for s in "₁₂₃₄₅₆"],
            [m.strings.get(f"Str{n}") for n in range(1, 6)],
            [[list(r) for r in m.matrices.get(f"[{c}]", [])] for c in "ABCDEFG"])


def coverage_problems(name: str, cases: list[Case]) -> list[str]:
    """The project's minimum: five normal examples, an edge case and an invalid input."""
    count = {k: sum(c.kind == k for c in cases) for k in KINDS}
    out = []
    if any(c.kind not in KINDS for c in cases):
        out.append(f"{name}: kind must be one of {KINDS}")
    if count["normal"] < 5:
        out.append(f"{name}: needs at least 5 normal cases, has {count['normal']}")
    for kind in ("edge", "invalid"):
        if not count[kind]:
            out.append(f"{name}: needs at least 1 {kind} case")
    if any(not (c.expect or c.shows) for c in cases):
        out.append(f"{name}: every case must check something with expect or shows")
    if len({c.name for c in cases}) != len(cases):
        out.append(f"{name}: case names must be unique")
    return out
