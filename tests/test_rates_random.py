"""Random checks for the Percentages and Rates programs."""
import random
from fractions import Fraction

import pytest

from ti.interp import Machine, RunError
from ti.project import compile_all

# Tool menu choices for each program.
TOOLS = {
    "PERCENT": [["P% OF A"], ["A IS ?% OF B"], ["A IS P% OF ?"], ["UNDO INCREASE"], ["UNDO DECREASE"]],
    "PCTCHNG": [["FIND % CHANGE"], ["INCREASE BY %"], ["DECREASE BY %"], ["SUCCESSIVE"]],
    "GROWTH": [["FINAL VALUE"], ["START VALUE"], ["RATE"], ["TIME"]],
    "SIMPLINT": [["INTEREST"], ["PRINCIPAL"], ["RATE"], ["TIME"]],
    "COMPINT": [[*kind, tool] for kind in (["PERIODIC", 1], ["PERIODIC", 12], ["PERIODIC", 366], ["CONTINUOUS"])
                for tool in ("BALANCE", "PRINCIPAL", "RATE", "TIME")],
    "HALFLIFE": [[kind, tool] for kind in ("DOUBLING TIME", "HALF-LIFE") for tool in
                 ("FINAL AMOUNT", "START AMOUNT", "ELAPSED TIME", "DOUBLE/HALF", "PERIOD FROM %")],
    "DISTRATE": [["DISTANCE"], ["RATE"], ["TIME"], ["AVERAGE SPEED"]],
    "WORKRATE": [["TIME TOGETHER"], ["ONE WORKER"]],
    "MIXTURE": [[kind, tool] for kind in ("PERCENT MIX", "PRICE MIX") for tool in
                ("FINAL MIX", "ADD TO REACH", "SPLIT A TOTAL")],
    "UNITCONV": [["LENGTH"], ["AREA"], ["VOLUME"], ["MASS"], ["TEMPERATURE"], ["TIME"]],
    "RATIO": [["SIMPLIFY A:B"], ["SOLVE A:B=C:X"], ["SPLIT A TOTAL"]],
    "DENSITY": [["DENSITY"], ["MASS"], ["VOLUME"]],
}
ODD = [0, 0, 1, -1, 2, 7, 50, 100, -100, 99.9999999999, "1/3", "1ᴇ⁻13", "1ᴇ⁻29", "1ᴇ⁻31", "1ᴇ⁻99", "⁻1ᴇ⁻14",
       "1ᴇ11", "9ᴇ19", "9.9ᴇ29", "⁻9.9ᴇ29", "1ᴇ30", "9ᴇ99", "𝑖", "2-3𝑖", "5+1ᴇ⁻20𝑖"]


PARSED = {}  # parsed expressions, shared between runs to save time


class Fast(Machine):
    def __post_init__(self):
        super().__post_init__()
        self.cache = PARSED


class Feeder(Fast):
    """Keeps answering prompts, then finishes a list with 0, and always quits at the last menu."""
    def ask(self, prompt):
        self.asked = getattr(self, "asked", 0) + 1
        self.queue = [self.pick.choice(ODD) if self.asked < 9 else 0]
        return super().ask(prompt)


@pytest.mark.parametrize("name", TOOLS)
def test_odd_input_never_errors(name):
    programs = compile_all().tokens
    pick = random.Random(name)
    for tool in TOOLS[name]:
        for _ in range(1200 // len(TOOLS[name])):
            machine = Feeder(programs)
            machine.pick = pick
            choices = [c for c in tool if isinstance(c, str)]
            numbers = [c for c in tool if not isinstance(c, str)]
            plain_menu, plain_ask = machine.menu, machine.ask

            def menu(args):
                machine.queue = [choices.pop(0)] if choices else ["QUIT"]
                return plain_menu(args)

            def ask(prompt):
                if numbers:
                    machine.queue = [numbers.pop(0)]
                    return Machine.ask(machine, prompt)
                return plain_ask(prompt)

            machine.menu, machine.ask = menu, ask
            try:
                machine.run(name)
            except RunError:
                raise
            except Exception as err:
                raise AssertionError(f"{type(err).__name__} {err}: {tool} {machine.lines}") from err
            assert len(machine.menus) == len([c for c in tool if isinstance(c, str)]) + 1


def shown(programs, name, inputs):
    machine = Fast(programs, inputs).run(name)
    lines = machine.lines
    return {line: float(machine.values[i + 1]) for i, line in enumerate(lines[:-1])
            if line.endswith("=") and hasattr(machine.values[i + 1], "as_tuple")}


def near(a, b, tol=1e-9):
    return abs(a - b) <= tol * max(1, abs(b))


@pytest.mark.parametrize("seed", range(3))
def test_solving_back_gives_the_same_numbers(seed):
    programs = compile_all().tokens
    pick = random.Random(seed)
    for _ in range(60):
        start, rate, time = pick.randint(1, 9000), pick.randint(1, 300) / 10, pick.randint(1, 30)
        sign = pick.choice([1, -1])
        final = start * (1 + sign * rate / 100) ** time
        text = f"{final:.13g}"
        assert near(shown(programs, "GROWTH", ["FINAL VALUE", start, sign * rate, time])["FINAL VALUE="], final)
        assert near(shown(programs, "GROWTH", ["START VALUE", text, sign * rate, time])["START VALUE="], start)
        assert near(shown(programs, "GROWTH", ["RATE", text, start, time])["RATE %="], sign * rate)
        assert near(shown(programs, "GROWTH", ["TIME", text, start, sign * rate])["TIME="], time)
        n = pick.choice([1, 2, 4, 12, 52, 365])
        balance = start * (1 + rate / 100 / n) ** (n * time)
        text, kind = f"{balance:.13g}", ["PERIODIC", n]
        assert near(shown(programs, "COMPINT", [*kind, "BALANCE", start, rate, time])["BALANCE="], balance)
        assert near(shown(programs, "COMPINT", [*kind, "PRINCIPAL", text, rate, time])["PRINCIPAL="], start)
        assert near(shown(programs, "COMPINT", [*kind, "RATE", text, start, time])["RATE % /YR="], rate)
        assert near(shown(programs, "COMPINT", [*kind, "TIME", text, start, rate])["YEARS="], time)


@pytest.mark.parametrize("seed", range(3))
def test_work_and_mixtures_match_exact_fractions(seed):
    programs = compile_all().tokens
    pick = random.Random(seed)
    for _ in range(100):
        times = [pick.randint(1, 40) for _ in range(pick.randint(1, 5))]
        together = 1 / sum(Fraction(1, t) for t in times)
        machine = Fast(programs, ["TIME TOGETHER", *times, 0]).run("WORKRATE")
        assert near(float(machine.values[machine.lines.index("TIME TOGETHER=") + 1]), float(together))
        if "EXACT ANSWER=" in machine.lines:
            assert machine.lines[machine.lines.index("EXACT ANSWER=") + 1] == str(together), times
        p, q = pick.sample(range(101), 2)
        target, amount = pick.randint(min(p, q), max(p, q)), pick.randint(1, 500)
        first = Fraction(amount * (target - q), p - q)
        machine = Fast(programs, ["PERCENT MIX", "SPLIT A TOTAL", amount, p, q, target]).run("MIXTURE")
        assert near(float(machine.values[machine.lines.index("AMOUNT 1=") + 1]), float(first))
        if "EXACT ANSWER=" in machine.lines:
            assert machine.lines[machine.lines.index("EXACT ANSWER=") + 1] == str(first)
