#!/usr/bin/env python3
"""Build and test everything.

  python scripts/build.py            compile, test, and update every generated file
  python scripts/build.py --check    the same, but only report files that are out of date
  python scripts/build.py --only QUAD   test one program quickly; writes nothing
"""
import argparse
import sys

from ti.project import ROOT, build, outputs, stale


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--only", nargs="+", metavar="NAME")
    args = parser.parse_args()

    project = build(set(args.only) if args.only else None)
    problems = project.problems + [x for p in project.everything for x in p.problems]
    if args.only:
        unknown = set(args.only) - {p.file for p in project.programs}
        problems = [f"{n} is not in registry/" for n in sorted(unknown)]
        for p in project.programs:
            if p.file in args.only:
                problems += p.problems
                size = f", {p.compiled.memory} bytes on the calculator" if p.compiled else ""
                print(f"{p.file}: {p.status}, {p.cases} test cases{size}")
    for problem in problems:
        print("PROBLEM", problem, file=sys.stderr)
    if args.only:
        return bool(problems)

    files = outputs(project)
    changed = [p for p, data in files.items() if not p.exists() or p.read_bytes() != data]
    old = stale(files)
    if args.check:
        for path in changed + old:
            print("OUT OF DATE", path.relative_to(ROOT), file=sys.stderr)
        if changed or old:
            print("Run: python scripts/build.py", file=sys.stderr)
    else:
        for path in changed:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(files[path])
            print("wrote", path.relative_to(ROOT))
        for path in old:
            path.unlink()
            print("removed", path.relative_to(ROOT))
    ready = sum(p.published for p in project.programs)
    print(f"{ready} of 90 programs and {sum(p.published for p in project.launchers)} of 10 launchers ready")
    return bool(problems or (args.check and (changed or old)))


if __name__ == "__main__":
    sys.exit(main())
