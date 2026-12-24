#!/usr/bin/env python3
"""Try a program in the terminal: python scripts/run.py QUAD

Uses the project's interpreter, so it shows the logic and layout, not a real calculator screen.
Give inputs after the name to run without prompts: python scripts/run.py QUAD 1 -5 6 QUIT
"""
import sys

from ti.interp import Machine, RunError, TIError, Unsupported
from ti.project import build


class Terminal(Machine):
    def out(self, text, value=None):
        super().out(text, value)
        if not getattr(self, "asking", False):
            print("  " + (text if value is None or hasattr(value, "tokens") else text.rjust(26)))

    def ask(self, prompt):
        if not self.queue:
            self.queue.append(input("  " + prompt))
            self.asking = True
        try:
            return super().ask(prompt)
        finally:
            self.asking = False

    def menu(self, args):
        if not self.queue:
            print("\n  " + str(self.eval(args[0])))
            options = [str(self.eval(a)) for a in args[1::2]]
            for i, option in enumerate(options, 1):
                print(f"  {i}:{option}")
            picked = input("  > ").strip()
            self.queue.append(options[int(picked) - 1] if picked.isdigit() and 0 < int(picked) <= len(options)
                              else picked)
        return super().menu(args)

    def command(self, head, stmt):
        super().command(head, stmt)
        if head == "Pause ":
            print("  " + "-" * 26)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    machine = Terminal(build(only={"-"}).tokens, sys.argv[2:])
    try:
        machine.run(sys.argv[1].upper())
    except (TIError, RunError, Unsupported) as err:
        sys.exit(f"  {type(err).__name__}: {err}")
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
