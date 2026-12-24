"""Every program, launcher and generated file."""
import pytest

from ti.compiler import CompileError, check_file, compile_source
from ti.harness import coverage_problems, load_cases, run_case
from ti.project import ROOT, build, compile_all, launcher_problems, launcher_source, outputs, stale

PROJECT = compile_all()
CASES = [pytest.param(p, case, id=f"{p.file}: {case.name}") for p in PROJECT.programs if p.compiled
         for path in [ROOT / "tests/cases" / p.folder / f"{p.file}.py"] if path.exists()
         for case in load_cases(path)]


def test_registry():
    assert PROJECT.problems == []
    assert len(PROJECT.programs) == 90


@pytest.mark.parametrize("program", [p for p in PROJECT.programs if p.source.exists()], ids=lambda p: p.file)
def test_compiles(program):
    assert program.problems == []


@pytest.mark.parametrize("program, case", CASES)
def test_case(program, case):
    assert run_case(PROJECT.tokens, program.file, case) == []


def test_everything_is_ready_and_up_to_date():
    project = build()
    assert [x for p in project.everything for x in p.problems] == []
    files = outputs(project)
    old = [p.name for p, data in files.items() if not p.exists() or p.read_bytes() != data]
    assert old + [p.name for p in stale(files)] == [], "run python scripts/build.py"
    for p in project.everything:
        if p.published:
            assert check_file(p.binary.read_bytes(), p.file) == p.compiled.data


@pytest.mark.parametrize("count", [1, 6, 7, 10, 11, 15])
def test_launcher_pages(count):
    items = [(f"ITEM {i}", f"P{i}") for i in range(count)]
    source = launcher_source("TITLE", items, "MENU", "Test", "BACK")
    assert launcher_problems(compile_source("MENU", source), items, "BACK") == []


@pytest.mark.parametrize("source, message", [
    ("Dsip 3", "stray lowercase"),
    ("-3→A", "negative sign"),
    ("If A\nThen\nGoto 1\nEnd\nLbl 1", "leaks memory"),
    ("Goto 1", "no Lbl 1"),
    ("1→L₁(1)", "overwrites the user's L₁"),
    ("Degree", "changes the user's mode"),
    ("For(I,1,3)", "no End"),
    ("πR²→A", "own variables"),
    ("C/Y→A", "own variables"),
    ("PV→A", "own variables"),
    ('Disp "N!=",3', "compiles to ≠"),
    ('Disp "THIS TEXT IS TOO LONG"', "over 16 columns"),
])
def test_linter_catches(source, message):
    with pytest.raises(CompileError, match=message):
        compile_source("TEST", source)


def test_damaged_file_is_caught():
    blob = bytearray(compile_source("TEST", "Disp 1").file)
    blob[-3] ^= 1
    with pytest.raises(CompileError, match="checksum"):
        check_file(bytes(blob), "TEST")
