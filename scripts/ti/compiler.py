"""Turn readable TI-BASIC source into real, tokenized .8xp files.

Tokenizing and file packing are done by the MIT-licensed `tivars` library.
This module adds the project's source format (comments and indentation), a
linter, and an independent check of the finished file's bytes.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from tivars.models import TI_84P, TI_84PCE
from tivars.types import TIProgram
from tivars.var import TIHeader

HEADER_COMMENT = "PrepMeCalc - MIT License"
LINE_WIDTH = 16  # columns on a TI-84 Plus; the CE has 26
MENU_ITEM_WIDTH = 14
MENU_MAX_ITEMS = 7

BLOCK_OPENERS = {"Then", "While ", "Repeat ", "For("}
MODE_TOKENS = {
    "Degree", "Radian", "Normal", "Sci", "Eng", "Float", "Fix ", "Real", "a+b𝑖", "r𝑒^θ𝑖",
    "Func", "Param", "Polar", "Seq", "Full", "Horiz", "G-T", "Sequential", "Simul",
}
ALLOWED_STRINGS = {"Str6", "Str7", "Str8", "Str9", "Str0"}
ALLOWED_MATRICES = {"[H]", "[I]", "[J]"}
STAT_COMMANDS = {
    "1-Var Stats ", "2-Var Stats ", "LinReg(ax+b) ", "LinReg(a+bx) ", "ExpReg ", "QuadReg ",
    "LnReg ", "PwrReg ", "CubicReg ", "QuartReg ",
}
BANNED = {
    "getKey": "getKey loops are slow and not testable here; use Menu( or Input",
    "Asm(": "no assembly", "AsmPrgm": "no assembly", "Asm84CEPrgm": "no assembly",
    "ClrAllLists": "would erase the user's lists", "Archive ": "changes the user's memory",
    "SetUpEditor ": "changes the user's list editor", "ClrDraw": "changes the user's graph screen",
}


# Names on the calculator's statistics and finance menus that programs here may read. Everything else
# with the same two token prefixes (R², PV, C/Y, ...) looks like ordinary algebra but is not.
STAT_VARS = {"[n]", "x̄", "ȳ", "Σx", "Σx²", "Σy", "Σy²", "Σxy", "Sx", "Sy", "σx", "σy", "minX", "maxX",
             "Med", "Q₁", "Q₃", "[a]", "[b]", "[r]", "r²"}


class CompileError(Exception):
    """Raised with every problem found, one per line."""


@dataclass
class Compiled:
    name: str
    data: bytes            # token bytes, without the 2-byte length
    file: bytes            # complete .8xp file
    modifies: list[str] = field(default_factory=list)
    calls: list[str] = field(default_factory=list)
    mono_compatible: bool = True

    @property
    def memory(self) -> int:
        """Bytes shown by the calculator's memory screen: tokens + name + 9 bytes of overhead."""
        return len(self.data) + len(self.name) + 9


def clean_source(text: str) -> list[tuple[int, str]]:
    """Drop comments, blank lines and indentation; keep original line numbers."""
    out = []
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if line and not line.startswith("//"):
            out.append((number, line))
    return out


def to_tokens(text: str) -> bytes:
    """Encode one line of source."""
    # The token sheet names 0xAC "pi", and minimal munching inside strings splits ⁻¹.
    text = text.replace("|π", "greek_pi").replace("π", r"\xAC")
    text = re.sub(r"(?<!sin)(?<!cos)(?<!tan)(?<!sinh)(?<!cosh)(?<!tanh)⁻¹", r"\\x0C", text)
    # In this project's source, statistics variables are written [a], [b], [r] and [n].
    text = text.replace("[a]", "[|a]").replace("[b]", "[|b]")
    text = re.sub(r"(^|:)(Pause|DelVar)(?=$|:)", r"\1\2 ", text)  # the token includes a space
    return TIProgram.encode(text)


def token_list(data: bytes):
    program = TIProgram(name="A")
    program.data = data
    return program.tokens()


# These look identical to plain lowercase letters on screen, so give them distinct names.
STAT_LETTERS = {b"\x62\x16": "[a]", b"\x62\x17": "[b]", b"\x62\x12": "[r]", b"\x62\x02": "[n]"}


def token_names(data: bytes) -> list[str]:
    """Token bytes as a list of token names."""
    return [STAT_LETTERS.get(t.bits, t.display).replace("\\'", "'") for t in token_list(data)]


def statements(tokens):
    """Split tokens into statements the way the calculator does: at newlines and unquoted colons."""
    current, quoted, out = [], False, []
    for tok in tokens:
        if tok == "\n" or (tok == ":" and not quoted):
            out.append(current)
            current, quoted = [], False
            continue
        if tok == '"':
            quoted = not quoted
        elif tok == "→":
            quoted = False
        current.append(tok)
    out.append(current)
    return out


def _literals(stmt):
    """String literals in a statement, as display text."""
    out, cur = [], None
    for tok in stmt:
        if tok == '"':
            if cur is None:
                cur = []
            else:
                out.append("".join(cur))
                cur = None
        elif tok == "→":
            break
        elif cur is not None:
            cur.append(tok)
    if cur is not None:
        out.append("".join(cur))
    return out


def _outside_strings(stmt):
    quoted = False
    for i, tok in enumerate(stmt):
        if tok == '"':
            quoted = not quoted
        elif tok == "→":
            quoted = False
            yield i, tok
        elif not quoted:
            yield i, tok


def _args(stmt):
    """Split a command's arguments at top-level commas."""
    out, cur, depth, quoted = [], [], 0, False
    for tok in stmt:
        if tok == '"':
            quoted = not quoted
        elif not quoted:
            if tok.endswith("(") or tok in "{[":
                depth += 1
            elif tok in ")}]":
                depth -= 1
                if depth < 0:
                    break
            elif tok == "," and depth == 0:
                out.append(cur)
                cur = []
                continue
        cur.append(tok)
    out.append(cur)
    return out


def _target(toks):
    """Name of the variable at the start of `toks`."""
    if not toks:
        return None
    if toks[0] == "ʟ":
        name = "ʟ"
        for t in toks[1:6]:
            if not re.fullmatch(r"[A-Z0-9θ]", t):
                break
            name += t
        return name
    if toks[0] == "dim(":
        return _target(toks[1:])
    return toks[0]


def lint(name: str, lines: list[tuple[int, str]]) -> tuple[list[str], set[str], set[str]]:
    problems: list[str] = []
    modifies: set[str] = set()
    calls: set[str] = set()
    labels: dict[str, int] = {}
    jumps: list[tuple[int, str]] = []
    stack: list[int] = []

    def bad(number, message):
        problems.append(f"{name} line {number}: {message}")

    for number, text in lines:
        for typed, token in (("!=", "≠"), (">=", "≥"), ("<=", "≤")):
            if typed in text:
                bad(number, f"{typed} compiles to {token}, even inside text; type {token} or put a space between")
        try:
            tokens = token_names(to_tokens(text))
        except ValueError as err:
            bad(number, f"not valid TI-BASIC: {err}")
            continue
        raw = token_list(to_tokens(text))
        for i, tok in _outside_strings(tokens):
            if raw[i].bits[0] in (0x62, 0x63) and tok not in STAT_VARS:
                bad(number, f"{tok} compiles to one of the calculator's own variables, not to algebra; "
                            f"write RR for R squared, C/(Y) for C divided by Y, VP for P times V")
        for stmt in statements(tokens):
            if not stmt:
                continue
            head, rest = stmt[0], stmt[1:]
            if head in BLOCK_OPENERS:
                stack.append(number)
            elif head == "End":
                if not stack:
                    bad(number, "End without a block")
                else:
                    stack.pop()
            elif head == "Lbl ":
                label = "".join(rest)
                if label in labels:
                    bad(number, f"duplicate label {label}")
                labels[label] = number
                if stack:
                    bad(number, "Lbl inside a block")
                if not re.fullmatch(r"[A-Z0-9θ]{1,2}", label):
                    bad(number, f"label {label!r} must be 1 or 2 letters or digits")
            elif head in ("Goto ", "Menu("):
                if stack:
                    bad(number, f"{head.strip()} inside a block leaks memory; use `If …:Goto` outside blocks")
                if head == "Goto ":
                    jumps.append((number, "".join(rest)))
                else:
                    args = _args(rest)
                    jumps += [(number, "".join(a)) for a in args[2::2]]
                    if len(args) % 2 == 0:
                        bad(number, "Menu( needs a title and then text,label pairs")
                    if len(args[1::2]) > MENU_MAX_ITEMS:
                        bad(number, f"more than {MENU_MAX_ITEMS} menu items (TI-84 Plus limit)")
                    texts = _literals(stmt)
                    if texts and len(texts[0]) > LINE_WIDTH and args[0][0] == '"':
                        bad(number, f"menu title over {LINE_WIDTH} columns: {texts[0]}")
                    for item in texts[1:]:
                        if len(item) > MENU_ITEM_WIDTH:
                            bad(number, f"menu item over {MENU_ITEM_WIDTH} columns: {item}")
            if head in ("Disp ", "Input ", "Pause "):
                for text_ in _literals(stmt):
                    if len(text_) > LINE_WIDTH:
                        bad(number, f"text over {LINE_WIDTH} columns: {text_}")
            if head == "prgm":
                calls.add("".join(rest))

            # What does this statement overwrite?
            targets = [_target(stmt[i + 1:]) for i, t in _outside_strings(stmt) if t == "→"]
            if head == "Input ":
                args = _args(rest)
                targets.append(_target(args[-1]))
            elif head == "Prompt ":
                targets += [_target(a) for a in _args(rest)]
            elif head == "DelVar ":
                targets.append(_target(rest))
            elif head in ("For(", "IS>(", "DS<("):
                targets.append(_target(rest))
            elif head in ("ClrList ", "SortA(", "SortD("):
                targets += [_target(a) for a in _args(rest)]
            elif head == "Fill(":
                targets.append(_target(_args(rest)[1]))
            elif head in STAT_COMMANDS:
                targets.append("statistics variables")
            for target in targets:
                if not target:
                    continue
                modifies.add(target)
                if target.startswith("ʟ") and not target.startswith("ʟPM"):
                    bad(number, f"list {target} must be named ʟPM…")
                elif re.fullmatch(r"L[₁-₆]", target):
                    bad(number, f"overwrites the user's {target}; use a named list ʟPM…")
                elif target.startswith("Str") and target not in ALLOWED_STRINGS:
                    bad(number, f"overwrites {target}; use Str6 to Str0")
                elif re.fullmatch(r"\[[A-J]\]", target) and target not in ALLOWED_MATRICES:
                    bad(number, f"overwrites {target}; use [H], [I] or [J]")
                elif re.match(r"[YXru-w][₀-₉]", target):
                    bad(number, f"overwrites the user's equation {target}")
                elif target == "θ":
                    bad(number, "θ is reserved; use A to Z")

            previous = None
            for i, tok in _outside_strings(stmt):
                if tok in MODE_TOKENS:
                    bad(number, f"{tok.strip()} changes the user's mode")
                if tok in BANNED:
                    bad(number, f"{tok.strip()}: {BANNED[tok]}")
                if tok == "-" and (i == 0 or previous is None or previous.endswith("(")
                                   or previous in set("+-*/^,{=<>≤≥≠[→⁻") | {" and ", " or ", " xor ", "ᴇ"}
                                   or (i == 1 and head.endswith(" "))):
                    bad(number, "use the negative sign ⁻ here, not the minus sign -")
                if re.fullmatch(r"[a-z]", tok):
                    bad(number, f"stray lowercase letter {tok!r}: misspelled command? (statistics: [a] [b] [r] [n])")
                previous = tok

    for number in stack:
        bad(number, "block has no End")
    for number, label in jumps:
        if label not in labels:
            bad(number, f"no Lbl {label}")
    return problems, modifies, calls


def compile_source(name: str, text: str) -> Compiled:
    """Lint, tokenize and package one program. Raises CompileError."""
    if not re.fullmatch(r"[A-Z][A-Z0-9]{0,7}", name):
        raise CompileError(f"{name}: calculator names are 1 to 8 characters, A-Z then A-Z or 0-9")
    lines = clean_source(text)
    if not lines:
        raise CompileError(f"{name}: source is empty")
    problems, modifies, calls = lint(name, lines)
    if problems:
        raise CompileError("\n".join(problems))
    data = to_tokens("\n").join(to_tokens(line) for _, line in lines)
    limit, mono = TI_84P.OS("2.55"), True
    for token in token_list(data):
        if token.since > limit:
            mono = False
        if token.since > TI_84PCE.OS("5.3"):
            raise CompileError(f"{name}: {token.display} needs a CE OS newer than 5.3")
    program = TIProgram(name=name)
    program.data = data
    program.version = program.get_version()
    blob = program.export(header=TIHeader(comment=HEADER_COMMENT)).bytes()
    check_file(blob, name, data)
    return Compiled(name, data, blob, sorted(modifies), sorted(calls), mono)


def check_file(blob: bytes, name: str, data: bytes | None = None) -> bytes:
    """Verify an .8xp file byte by byte, without using tivars. Returns its token bytes."""
    def need(ok, what):
        if not ok:
            raise CompileError(f"{name}.8xp: {what}")

    word = lambda at: int.from_bytes(blob[at:at + 2], "little")
    need(len(blob) >= 76, "file is too short")
    need(blob[:11] == b"**TI83F*\x1a\x0a" + blob[10:11], "wrong signature")
    need(word(53) == len(blob) - 57, "wrong data-section length")
    need(word(len(blob) - 2) == sum(blob[55:-2]) & 0xFFFF, "wrong checksum")
    need(word(55) == 13, "wrong entry header length")
    need(blob[59] == 5, "entry is not an unprotected program")
    need(blob[60:68].rstrip(b"\0") == name.encode(), "wrong program name inside the file")
    need(blob[69] == 0, "program is marked archived")
    size = word(57)
    need(size == word(70) == len(blob) - 74, "wrong entry length")
    need(word(72) == size - 2, "wrong token length")
    tokens = blob[74:-2]
    need(data is None or tokens == data, "token bytes changed during packing")
    return tokens


def compile_path(path: Path) -> Compiled:
    return compile_source(path.stem, path.read_text(encoding="utf-8"))
