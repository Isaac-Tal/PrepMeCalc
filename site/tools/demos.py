#!/usr/bin/env python3
"""Record what each program shows on screen, for the demos on the website.

Runs the compiled programs in the project's own interpreter (scripts/ti) with inputs taken
from tests/cases, and writes site/data/demos.json. Run it again after changing a program:

    python site/tools/demos.py
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))

from ti.harness import load_cases  # noqa: E402
from ti.interp import Cx, Machine, Matrix, Str  # noqa: E402
from ti.project import build  # noqa: E402

WIDTH = 26

# The case to show, where the first one in the test file is not the most interesting.
PICK = {
    "QUAD": "simplified radical",
    "SIMILAR": "volumes 8 and 125",
    "RTTRI": "two legs with a radical",
    "GEOM3D": "rectangular prism",
    "FACTOR": "simple quadratic",
    "LINEEQ": "two points, fraction slope",
    "DISTANCE": "simplified radical",
    "COMPINT": "monthly",
    "PERMCOMB": "poker hands",
    "CONICS": "wide ellipse",
    "LINREG": "scattered points",
    "TRANSFRM": "reflect over the X-axis",
    "DIVISORS": "12",
}


class Recorder(Machine):
    """Keeps every state of the screen a person would see, in order."""

    def __post_init__(self):
        super().__post_init__()
        self.screen, self.frames = [], []

    def out(self, text, value=None):
        super().out(text, value)
        if value is not None and not isinstance(value, (Str, Matrix, list)):
            text = text.rjust(WIDTH)
        if isinstance(value, Matrix):
            # The calculator puts each row of a matrix on its own line.
            rows = text[1:-1].replace("][", "]|[").split("|")
            self.screen += [("[" if i == 0 else " ") + row + ("]" if i == len(rows) - 1 else "")
                            for i, row in enumerate(rows)]
            return
        self.screen.append(text[:WIDTH])

    def ask(self, prompt):
        if not self.queue:
            return super().ask(prompt)
        before = list(self.screen) + [prompt]
        text = super().ask(prompt)
        self.frames.append({"k": "ask", "s": before, "t": text.replace("-", "⁻") if text[:1] == "-" else text})
        self.screen[-1] = prompt + self.frames[-1]["t"]
        return text

    def menu(self, args):
        label = super().menu(args)
        title, options, choice = self.menus[-1]
        self.frames.append({"k": "menu", "s": [title] + options, "t": options.index(choice) + 1})
        self.screen = []
        return label

    def command(self, head, stmt):
        super().command(head, stmt)
        if head == "ClrHome":
            self.screen = []
        elif head == "Pause ":
            self.frames.append({"k": "page", "s": list(self.screen)})
            self.screen = []


def record(programs, name, inputs):
    machine = Recorder(programs, list(inputs))
    machine.run(name)
    frames = machine.frames
    # Stop at the result: the AGAIN / QUIT menu is the same everywhere.
    while frames and frames[-1]["k"] == "menu" and frames[-1]["s"][frames[-1]["t"]] == "QUIT":
        frames.pop()
    return frames


def main():
    programs = build(only={"-"}).tokens
    demos = {}
    for path in sorted((ROOT / "tests" / "cases").glob("*/*.py")):
        cases = load_cases(path)
        wanted = PICK.get(path.stem)
        case = next((c for c in cases if c.name == wanted), None) if wanted else cases[0]
        if case is None:
            sys.exit(f"{path.stem} has no case named {wanted!r}")
        demos[path.stem] = record(programs, path.stem, case.inputs)
    demos["PREPME"] = [{"k": "menu", "s": ["PREPMECALC", "ALGEBRA", "COORD GEOMETRY", "GEOMETRY", "TRIGONOMETRY",
                                           "STATISTICS", "MORE", "QUIT"], "t": 1}]
    out = ROOT / "site" / "data" / "demos.json"
    out.write_text(json.dumps(demos, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    chars = sorted({c for frames in demos.values() for f in frames for s in f["s"] for c in s})
    print(f"{len(demos)} demos, {out.stat().st_size} bytes, characters: {''.join(chars)}")


if __name__ == "__main__":
    main()
