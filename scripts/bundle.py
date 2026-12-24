#!/usr/bin/env python3
"""Make ZIP files in dist/ for sending to someone. dist/ is never committed or released.

  python scripts/build.py && python scripts/bundle.py
"""
import zipfile

from ti.project import ROOT, build

NAMES = {"algebra": "Algebra", "coordinate-geometry": "Coordinate-Geometry", "geometry": "Geometry",
         "trigonometry": "Trigonometry", "statistics": "Statistics", "probability": "Probability",
         "rates": "Rates", "sequences": "Sequences", "advanced": "Advanced"}
DOCS = {"LICENSE.txt": "LICENSE", "INSTALL.md": "docs/INSTALL.md", "EXAM-POLICY.md": "docs/EXAM-POLICY.md"}


def directory(programs) -> str:
    out = ["PrepMeCalc program directory", ""]
    for p in programs:
        out.append(f"{p.file:<9} {p.name}: {p.description} ({p.compiled.memory} bytes)")
    out += ["", f"Total calculator memory: {sum(p.compiled.memory for p in programs):,} bytes",
            "Works on: TI-84 Plus CE and CE Python Edition."
            + (" Also TI-84 Plus and Silver Edition, OS 2.55MP."
               if all(p.compiled.mono_compatible for p in programs) else ""), ""]
    return "\r\n".join(out)


def write(name, files: dict) -> None:
    path = ROOT / "dist" / name
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for arcname, data in sorted(files.items()):
            info = zipfile.ZipInfo(arcname, (2026, 1, 1, 0, 0, 0))
            info.external_attr = 0o644 << 16
            z.writestr(info, data, zipfile.ZIP_DEFLATED)


def package(name, programs) -> None:
    files = {k: (ROOT / v).read_bytes() for k, v in DOCS.items()}
    files["PROGRAMS.txt"] = directory(programs).encode("utf-8")
    for p in programs:
        files[f"{p.file}.8xp"] = p.compiled.file
    names = {p.file for p in programs}
    missing = {d for p in programs for d in p.dependencies} - names
    if missing:
        raise SystemExit(f"{name}: missing dependencies {sorted(missing)}")
    write(name, files)
    print(f"{name}: {len(programs)} programs, {sum(p.compiled.memory for p in programs):,} bytes on the calculator")


def main():
    project = build()
    (ROOT / "dist").mkdir(exist_ok=True)
    for old in (ROOT / "dist").glob("*.zip"):
        old.unlink()
    ready = [p for p in project.everything if p.published]
    for c in project.categories:
        group = [p for p in ready if p.folder == c["folder"] or p.file == c["launcher"]["file"]]
        if group:
            package(f"PrepMeCalc-{NAMES[c['folder']]}.zip", group)
    package("PrepMeCalc-Complete.zip", ready)
    source = {p.relative_to(ROOT).as_posix(): p.read_bytes() for p in (ROOT / "src").rglob("*.bas")}
    write("PrepMeCalc-Source-Code.zip", source | {"LICENSE.txt": (ROOT / "LICENSE").read_bytes()})
    print("PrepMeCalc-Source-Code.zip")


if __name__ == "__main__":
    main()
