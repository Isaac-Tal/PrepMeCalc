"""A TI-BASIC interpreter that runs the token bytes inside a compiled .8xp file.

It exists to check program logic and mathematics automatically. It is not a
calculator emulator: it does not run TI's operating system, and passing here is
recorded as "Mathematically Verified", never as "Emulator Tested".

Modelled: 14-digit decimal arithmetic, 10-digit comparisons, the error types
programs can trigger, menus, input, and the home screen as a list of lines.
Where references disagree about the real calculator, it takes the stricter
reading and raises an error. Unknown tokens raise Unsupported, never a guess.
"""

from __future__ import annotations

import math
import random
import re
from dataclasses import dataclass, field
from decimal import (ROUND_FLOOR, ROUND_HALF_UP, Context, Decimal, DivisionByZero,
                     InvalidOperation, Overflow)
from fractions import Fraction

from .compiler import statements, to_tokens, token_names

CTX = Context(prec=14, rounding=ROUND_HALF_UP, Emin=-99, Emax=99, capitals=1,
              traps=[Overflow, DivisionByZero, InvalidOperation])
WIDE = Context(prec=30, rounding=ROUND_HALF_UP)
D = Decimal
ZERO, ONE = D(0), D(1)
PI = D("3.1415926535898")
PAGE_LINES = 7
CE_WIDTH = 26


class TIError(Exception):
    """An error the calculator itself would show, such as DIVIDE BY 0."""


class Unsupported(Exception):
    """The interpreter does not model this token yet."""


class RunError(Exception):
    """The run broke a project rule or the test ran out of input."""


@dataclass(frozen=True)
class Cx:
    re: Decimal
    im: Decimal


@dataclass(frozen=True)
class Frac:
    """Result of ►Frac, only for display."""
    value: Fraction


@dataclass(frozen=True)
class Str:
    tokens: tuple

    def __str__(self):
        return "".join(self.tokens)


class Matrix(list):
    """A list of rows."""


class _Jump(Exception):
    def __init__(self, label):
        self.label = label


class _Return(Exception):
    pass


class _Stop(Exception):
    pass


# --- numbers ---------------------------------------------------------------

def fix(x: Decimal) -> Decimal:
    """Round to a calculator real: 14 digits, |exponent| < 100."""
    if not x.is_finite():
        raise TIError("OVERFLOW")
    x = x.normalize(Context(prec=14, rounding=ROUND_HALF_UP, traps=[]))
    if x and x.adjusted() > 99:
        raise TIError("OVERFLOW")
    if x and x.adjusted() < -99:
        return ZERO
    return x if x else ZERO


def from_float(x: float) -> Decimal:
    if math.isinf(x) or math.isnan(x):
        raise TIError("OVERFLOW")
    return fix(D(repr(x)))


def num(re_, im=ZERO):
    return Cx(fix(re_), fix(im)) if fix(im) else fix(re_)


def parts(x):
    if isinstance(x, Cx):
        return x.re, x.im
    if isinstance(x, Decimal):
        return x, ZERO
    raise TIError("DATA TYPE")


def real(x) -> Decimal:
    if isinstance(x, Decimal):
        return x
    raise TIError("DATA TYPE")


def integer(x) -> int:
    x = real(x)
    if x != x.to_integral_value():
        raise TIError("DOMAIN")
    return int(x)


def add(a, b):
    (p, q), (r, s) = parts(a), parts(b)
    return num(WIDE.add(p, r), WIDE.add(q, s))


def neg(a):
    p, q = parts(a)
    return num(-p, -q)


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    (p, q), (r, s) = parts(a), parts(b)
    if not q and not s:
        return fix(WIDE.multiply(p, r))
    return num(WIDE.subtract(WIDE.multiply(p, r), WIDE.multiply(q, s)),
               WIDE.add(WIDE.multiply(p, s), WIDE.multiply(q, r)))


def div(a, b):
    (p, q), (r, s) = parts(a), parts(b)
    if not r and not s:
        raise TIError("DIVIDE BY 0")
    if not q and not s:
        return fix(WIDE.divide(p, r))
    m = r * r + s * s
    return num(WIDE.divide(p * r + q * s, m), WIDE.divide(q * r - p * s, m))


def absolute(x):
    p, q = parts(x)
    return abs(p) if not q else fix(WIDE.sqrt(p * p + q * q))


def to_c(x) -> complex:
    p, q = parts(x)
    return complex(float(p), float(q))


def from_c(z: complex):
    re_, im = from_float(z.real), from_float(z.imag)
    size = max(abs(re_), abs(im))
    re_ = ZERO if abs(re_) < size * D("1e-14") else re_
    im = ZERO if abs(im) < size * D("1e-14") else im
    return num(re_, im)


def compare(a, b, digits):
    ctx = Context(prec=digits, rounding=ROUND_HALF_UP)
    return ctx.plus(a) - ctx.plus(b)


def to_frac(value):
    """What ►Frac does to one number: a fraction if a simple one fits, else the number itself."""
    if isinstance(value, Decimal) and value != value.to_integral_value():
        f = Fraction(value).limit_denominator(9999)
        if fix(WIDE.divide(D(f.numerator), D(f.denominator))) == value or \
                abs(Fraction(value) - f) <= abs(f) * Fraction(1, 10 ** 12):
            return Frac(f)
    return value


def show(x) -> str:
    """Format a value as the home screen does in Normal Float mode, using ASCII '-' and 'E'."""
    if isinstance(x, Str):
        return str(x)
    if isinstance(x, Frac):
        return f"{x.value.numerator}/{x.value.denominator}"
    if isinstance(x, Matrix):
        return "[" + "".join("[" + " ".join(show(v) for v in row) + "]" for row in x) + "]"
    if isinstance(x, list):
        return "{" + " ".join(show(v) for v in x) + "}"
    if isinstance(x, Cx):
        im = show(x.im)
        re_ = show(x.re) if x.re else ""
        return re_ + ("+" if re_ and im[0] != "-" else "") + im + "i"
    r = Context(prec=10, rounding=ROUND_HALF_UP).plus(x)
    if not r:
        return "0"
    r = r.normalize()
    exp = r.adjusted()
    if -3 <= exp <= 9:
        text = format(r, "f")
        return text.replace("0.", ".", 1) if text.lstrip("-").startswith("0.") else text
    digits = "".join(map(str, r.as_tuple().digits))
    return ("-" if r < 0 else "") + digits[0] + ("." + digits[1:] if digits[1:] else "") + f"E{exp}"


# --- machine ---------------------------------------------------------------

@dataclass
class Machine:
    """One calculator. `programs` maps a program name to its token bytes."""
    programs: dict
    inputs: list = field(default_factory=list)
    compare_digits: int = 10
    max_steps: int = 20000
    degree: bool = False
    seed: int = 1

    def __post_init__(self):
        self.queue = list(self.inputs)
        # Leftovers from earlier use, so that relying on a fresh variable fails the test.
        self.vars = {c: D("7.31") for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZθ"}
        self.lists = {f"L{s}": [D(9), D(8), D(7)] for s in "₁₂₃₄₅₆"}
        self.strings = {f"Str{n}": Str(tuple("JUNK")) for n in range(10)}
        self.matrices = {f"[{c}]": Matrix([[D(5), D(6)], [D(7), D(8)]]) for c in "ABCDEFGHIJ"}
        self.stats: dict = {}
        self.ans = D("7.31")
        self.lines: list[str] = []   # everything shown on the home screen
        self.menus: list[tuple] = []  # (title, options, choice)
        self.values: list = []        # (line index, value) for each number shown
        self.page = 0
        self.steps = 0
        self.random = random.Random(self.seed)
        self.cache: dict = {}
        self.finished = False

    # screen
    def out(self, text, value=None):
        if isinstance(value, Str) and len(text) > CE_WIDTH:
            raise RunError(f"text is cut off on a CE screen: {text}")
        self.page += 1
        if self.page > PAGE_LINES:
            raise RunError(f"more than {PAGE_LINES} lines without Pause or ClrHome, at: {text}")
        self.lines.append(text)
        self.values.append(value)

    def ask(self, prompt):
        if not self.queue:
            raise RunError(f"program asked for more input at {prompt!r}")
        text = str(self.queue.pop(0))
        self.out(prompt + text)
        return text

    def run(self, name: str):
        """Run to the end. Raises TIError if the calculator would show an error."""
        try:
            self.call(name)
        except _Stop:
            pass
        if self.queue:
            raise RunError(f"input never used: {self.queue}")
        self.finished = True
        return self

    def call(self, name):
        if name not in self.programs:
            raise TIError("UNDEFINED")
        tokens = token_names(self.programs[name])
        code = statements(tokens)
        labels, match, after_else = {}, {}, {}
        stack = []
        for i, s in enumerate(code):
            if not s:
                continue
            if s[0] == "Lbl ":
                labels.setdefault("".join(s[1:]), i)
            elif s[0] in ("Then", "While ", "Repeat ", "For("):
                stack.append([i, None])
            elif s[0] == "Else":
                stack[-1][1] = i
            elif s[0] == "End":
                start, other = stack.pop()
                match[start] = (other, i)
                if other is not None:
                    after_else[other] = i
        pc, blocks = 0, []
        try:
            while pc < len(code):
                self.steps += 1
                if self.steps > self.max_steps:
                    raise RunError(f"over {self.max_steps} steps: endless loop or too slow on a calculator")
                pc = self.step(name, code, pc, blocks, match, after_else)
                if isinstance(pc, str):
                    if pc not in labels:
                        raise TIError("LABEL")
                    pc = labels[pc]
        except _Return:
            pass

    def step(self, name, code, pc, blocks, match, after_else):
        stmt = code[pc]
        if not stmt:
            return pc + 1
        head = stmt[0]
        if head == "If ":
            truth = self.truth(stmt[1:])
            following = code[pc + 1] if pc + 1 < len(code) else []
            if following and following[0] == "Then":
                other, end = match[pc + 1]
                if truth:
                    blocks.append(("then", None))
                    return pc + 2
                if other is not None:
                    blocks.append(("then", None))
                    return other + 1
                return end + 1
            return pc + 1 if truth else pc + 2
        if head == "Else":
            blocks.pop()
            return after_else[pc] + 1
        if head == "While ":
            if self.truth(stmt[1:]):
                blocks.append(("while", pc))
                return pc + 1
            return match[pc][1] + 1
        if head == "Repeat ":
            blocks.append(("repeat", pc))
            return pc + 1
        if head == "For(":
            args = self.split(stmt[1:])
            var = args[0][0]
            first, last = real(self.eval(args[1])), real(self.eval(args[2]))
            by = real(self.eval(args[3])) if len(args) > 3 else ONE
            if not by:
                raise TIError("INCREMENT")
            self.vars[var] = first
            if (by > 0 and first > last) or (by < 0 and first < last):
                return match[pc][1] + 1
            blocks.append(("for", (pc, var, last, by)))
            return pc + 1
        if head == "End":
            kind, info = blocks.pop()
            if kind == "while":
                return info
            if kind == "repeat":
                if not self.truth(code[info][1:]):
                    blocks.append((kind, info))
                    return info + 1
            elif kind == "for":
                start, var, last, by = info
                self.vars[var] = add(self.vars[var], by)
                if (by > 0 and self.vars[var] <= last) or (by < 0 and self.vars[var] >= last):
                    blocks.append((kind, info))
                    return start + 1
            return pc + 1
        if head == "Lbl ":
            return pc + 1
        if head == "Goto ":
            return "".join(stmt[1:])
        if head == "Menu(":
            return self.menu(self.split(stmt[1:]))
        if head in ("IS>(", "DS<("):
            args = self.split(stmt[1:])
            var, limit = args[0][0], real(self.eval(args[1]))
            self.vars[var] = add(self.vars[var], ONE if head[0] == "I" else -ONE)
            skip = self.vars[var] > limit if head[0] == "I" else self.vars[var] < limit
            return pc + (2 if skip else 1)
        if head == "Return":
            raise _Return
        if head == "Stop":
            raise _Stop
        self.command(head, stmt)
        return pc + 1

    def menu(self, args):
        title = str(self.eval(args[0]))
        options = [str(self.eval(a)) for a in args[1::2]]
        labels = ["".join(a) for a in args[2::2]]
        if self.queue:
            choice = str(self.queue.pop(0))
        elif "QUIT" in options:
            choice = "QUIT"
        else:
            raise RunError(f"no choice given for menu {title!r}: {options}")
        if choice not in options:
            raise RunError(f"menu {title!r} has no option {choice!r}: {options}")
        self.menus.append((title, options, choice))
        self.page = 0
        return labels[options.index(choice)]

    def command(self, head, stmt):
        rest = stmt[1:]
        if head == "prgm":
            self.call("".join(rest))
        elif head == "ClrHome":
            self.page = 0
        elif head == "Disp ":
            for arg in self.split(rest):
                self.display(arg)
        elif head == "Pause ":
            if rest:
                self.display(self.split(rest)[0])
            self.page = 0
        elif head == "Output(":
            args = self.split(rest)
            row, col = integer(self.eval(args[0])), integer(self.eval(args[1]))
            if not (1 <= row <= 8 and 1 <= col <= 16):
                raise RunError(f"Output( at {row},{col} is off a TI-84 Plus screen")
            value = self.eval(args[2])
            if col - 1 + len(show(value)) > 16:
                raise RunError(f"Output( text wraps on a TI-84 Plus screen: {show(value)}")
            self.lines.append(show(value))
            self.values.append(value)
        elif head == "Input ":
            args = self.split(rest)
            if not rest:
                raise Unsupported("Input with no variable")
            prompt = str(self.eval(args[0])) if len(args) == 2 else "?"
            self.read(args[-1], self.ask(prompt))
        elif head == "Prompt ":
            for arg in self.split(rest):
                self.read(arg, self.ask("".join(arg) + "=?"))
        elif head == "DelVar ":
            self.delete(rest)
        elif head == "ClrList ":
            for arg in self.split(rest):
                self.lists["".join(arg)] = []
        elif head in ("SortA(", "SortD("):
            args = ["".join(a) for a in self.split(rest)]
            lists = [self.get_list(a) for a in args]
            order = sorted(range(len(lists[0])), key=lambda i: real(lists[0][i]), reverse=head == "SortD(")
            for key, values in zip(args, lists):
                if len(values) != len(order):
                    raise TIError("DIM MISMATCH")
                self.lists[key] = [values[i] for i in order]
        elif head == "Fill(":
            args = self.split(rest)
            value, target = self.eval(args[0]), "".join(args[1])
            if target in self.matrices:
                self.matrices[target] = Matrix([[value] * len(r) for r in self.matrices[target]])
            else:
                self.lists[target] = [value] * len(self.get_list(target))
        elif head in ("1-Var Stats ", "2-Var Stats ", "LinReg(ax+b) ", "LinReg(a+bx) ", "ExpReg "):
            self.regress(head, [self.eval(a) for a in self.split(rest)])
        else:
            self.expression(stmt)

    def display(self, arg):
        if arg and arg[-1] == "►Frac":
            value = self.eval(arg[:-1])
            value = Matrix([[to_frac(v) for v in r] for r in value]) if isinstance(value, Matrix) else to_frac(value)
        else:
            value = self.eval(arg)
        self.out(show(value), value)

    def read(self, target, text):
        key = "".join(target)
        if key.startswith("Str"):
            # Outside quotes, so "sin(X)" becomes the function that the SIN key types, not three letters.
            tokens = token_names(to_tokens(text))
            self.strings[key] = Str(tuple(tokens))
            return
        # A person types ⁻ where a test writes -3, so accept both.
        text = re.sub(r"(^|[(,{*/^+ᴇ])-", r"\1⁻", re.sub(r"(?<=\d)E(?=[-\d])", "ᴇ", text))
        self.store(target, self.eval(token_names(to_tokens(text))))

    def expression(self, stmt):
        quoted, cut = False, None
        for i, tok in enumerate(stmt):
            if tok == '"':
                quoted = not quoted
            elif tok == "→":
                cut = i
                break
        value = self.eval(stmt if cut is None else stmt[:cut])
        if cut is not None:
            self.store(stmt[cut + 1:], value)
        if not (cut is not None and isinstance(value, Str)):
            self.ans = value

    def store(self, target, value):
        key = "".join(target)
        if len(target) == 1 and re.fullmatch("[A-Zθ]", key):
            parts(value)
            self.vars[key] = value
        elif target[0] == "dim(":
            inner = "".join(target[1:]).rstrip(")")
            if isinstance(value, list):
                rows, cols = (integer(v) for v in value)
                old = self.matrices.get(inner, Matrix())
                self.matrices[inner] = Matrix([[old[r][c] if r < len(old) and c < len(old[0]) else ZERO
                                                for c in range(cols)] for r in range(rows)])
            else:
                size = integer(value)
                if not 0 <= size <= 999:
                    raise TIError("INVALID DIM")
                old = self.lists.get(inner, [])
                self.lists[inner] = (old + [ZERO] * size)[:size]
        elif key.startswith("Str") and len(target) == 1:
            if not isinstance(value, Str):
                raise TIError("DATA TYPE")
            self.strings[key] = value
        elif target[0] == "ʟ" or re.match("L[₁-₆]", target[0]):
            name, rest = self.list_name(target)
            if not rest:
                if isinstance(value, Matrix) or not isinstance(value, list):
                    raise TIError("DATA TYPE")
                self.lists[name] = list(value)
                return
            index = integer(self.eval(self.split(rest[1:])[0]))
            parts(value)
            items = self.lists.setdefault(name, [])
            if not 1 <= index <= len(items) + 1:
                raise TIError("INVALID DIM")
            items[index - 1:index] = [value]
        elif target[0] in self.matrices or re.fullmatch(r"\[[A-J]\]", target[0]):
            if len(target) == 1:
                if not isinstance(value, Matrix):
                    raise TIError("DATA TYPE")
                self.matrices[key] = Matrix([list(r) for r in value])
            else:
                r, c = (integer(self.eval(a)) for a in self.split(target[2:]))
                m = self.matrices.get(target[0])
                if not m or not (1 <= r <= len(m) and 1 <= c <= len(m[0])):
                    raise TIError("INVALID DIM")
                m[r - 1][c - 1] = real(value)
        else:
            raise Unsupported(f"store to {key}")

    def delete(self, target):
        key = "".join(target)
        if key.startswith("Str"):
            self.strings.pop(key, None)
        elif key in self.vars:
            self.vars[key] = ZERO
        elif key in self.matrices:
            del self.matrices[key]
        else:
            self.lists.pop(key, None)

    @staticmethod
    def list_name(toks):
        if toks[0] != "ʟ":
            return toks[0], toks[1:]
        n = 1
        while n < len(toks) and n <= 5 and re.fullmatch("[A-Z0-9θ]", toks[n]):
            n += 1
        return "".join(toks[:n]), toks[n:]

    def get_list(self, key):
        if key not in self.lists:
            raise TIError("UNDEFINED")
        return list(self.lists[key])

    @staticmethod
    def split(toks):
        """Split arguments at top-level commas, stopping at an unmatched ')'."""
        out, cur, depth, quoted = [], [], 0, False
        for tok in toks:
            if tok == '"':
                quoted = not quoted
            elif not quoted:
                if tok.endswith("(") or tok in ("{", "["):
                    depth += 1
                elif tok in (")", "}", "]"):
                    if depth == 0:
                        break
                    depth -= 1
                elif tok == "," and depth == 0:
                    out.append(cur)
                    cur = []
                    continue
            cur.append(tok)
        out.append(cur)
        return out

    def truth(self, toks):
        return real(self.eval(toks)) != 0

    def eval(self, toks):
        key = tuple(toks)
        tree = self.cache.get(key)
        if tree is None:
            tree = self.cache[key] = Parser(key).parse()
        return tree(self)

    def regress(self, head, args):
        if head == "1-Var Stats ":
            xs = expand(args[0], args[1] if len(args) > 1 else None)
            s = summary(xs)
            srt = sorted(xs)
            half = len(srt) // 2
            self.stats.update({"[n]": D(len(xs)), "x̄": s["mean"], "Σx": s["sum"], "Σx²": s["sum2"],
                               "Sx": s["sd"], "σx": s["sigma"], "minX": srt[0], "maxX": srt[-1],
                               "Med": median(srt)})
            if half:
                self.stats.update({"Q₁": median(srt[:half]), "Q₃": median(srt[-half:])})
            return
        xs, ys = expand(args[0], None), expand(args[1], None)
        if len(xs) != len(ys):
            raise TIError("DIM MISMATCH")
        if head == "2-Var Stats ":
            for v, data in (("x", xs), ("y", ys)):
                s = summary(data)
                self.stats.update({{"x": "x̄", "y": "ȳ"}[v]: s["mean"], f"Σ{v}": s["sum"],
                                   f"Σ{v}²": s["sum2"], f"S{v}": s["sd"], f"σ{v}": s["sigma"]})
            self.stats["Σxy"] = fix(sum((a * b for a, b in zip(xs, ys)), ZERO))
            self.stats["[n]"] = D(len(xs))
            return
        if head == "ExpReg ":
            if min(ys) <= 0:
                raise TIError("DOMAIN")
            ys = [WIDE.ln(y) for y in ys]
        n = D(len(xs))
        if n < 2:
            raise TIError("STAT")
        mx, my = WIDE.divide(sum(xs), n), WIDE.divide(sum(ys), n)
        sxx = sum((x - mx) ** 2 for x in xs)
        syy = sum((y - my) ** 2 for y in ys)
        sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
        if sxx < D("1e-24"):
            raise TIError("DIVIDE BY 0")
        slope = WIDE.divide(sxy, sxx)
        base = my - slope * mx
        if head == "LinReg(ax+b) ":
            self.stats.update({"[a]": fix(slope), "[b]": fix(base)})
        elif head == "LinReg(a+bx) ":
            self.stats.update({"[a]": fix(base), "[b]": fix(slope)})
        else:
            self.stats.update({"[a]": fix(WIDE.exp(base)), "[b]": fix(WIDE.exp(slope))})
        if syy > D("1e-24"):
            r = fix(WIDE.divide(sxy, WIDE.sqrt(sxx * syy)))
            self.stats.update({"[r]": r, "r²": fix(r * r)})


def expand(values, freq):
    if not isinstance(values, list) or isinstance(values, Matrix):
        raise TIError("DATA TYPE")
    values = [real(v) for v in values]
    if freq is not None:
        if len(freq) != len(values):
            raise TIError("DIM MISMATCH")
        values = [v for v, f in zip(values, freq) for _ in range(integer(f))]
    if not values:
        raise TIError("STAT")
    return values


def median(srt):
    n = len(srt)
    return fix((srt[(n - 1) // 2] + srt[n // 2]) / 2)


def summary(xs):
    n, total = len(xs), sum(xs, ZERO)
    mean = WIDE.divide(total, D(n))
    dev = sum(((x - mean) ** 2 for x in xs), ZERO)
    return {"mean": fix(mean), "sum": fix(total), "sum2": fix(sum((x * x for x in xs), ZERO)),
            "var": fix(dev / (n - 1)) if n > 1 else None,
            "sd": fix(WIDE.sqrt(dev / (n - 1))) if n > 1 else None,
            "sigma": fix(WIDE.sqrt(dev / n))}


# --- expressions -----------------------------------------------------------

def each(fn, *args):
    """Apply fn to numbers, spreading over lists (and matrices for one argument)."""
    if any(isinstance(a, Str) for a in args):
        raise TIError("DATA TYPE")
    if len(args) == 1 and isinstance(args[0], Matrix):
        return Matrix([[fn(v) for v in row] for row in args[0]])
    if any(isinstance(a, Matrix) for a in args):
        raise TIError("DATA TYPE")
    lists = [a for a in args if isinstance(a, list)]
    if not lists:
        return fn(*args)
    size = len(lists[0])
    if any(len(a) != size for a in lists):
        raise TIError("DIM MISMATCH")
    return [fn(*(a[i] if isinstance(a, list) else a for a in args)) for i in range(size)]


def op_add(a, b):
    if isinstance(a, Str) and isinstance(b, Str):
        if not a.tokens or not b.tokens:
            raise TIError("INVALID DIM")   # the calculator refuses to join an empty string
        return Str(a.tokens + b.tokens)
    if isinstance(a, Matrix) and isinstance(b, Matrix):
        if len(a) != len(b) or len(a[0]) != len(b[0]):
            raise TIError("DIM MISMATCH")
        return Matrix([[add(x, y) for x, y in zip(r, s)] for r, s in zip(a, b)])
    return each(add, a, b)


def op_sub(a, b):
    if isinstance(b, Matrix):
        return op_add(a, each(neg, b))
    return each(sub, a, b)


def op_mul(a, b):
    if isinstance(a, Matrix) and isinstance(b, Matrix):
        if len(a[0]) != len(b):
            raise TIError("DIM MISMATCH")
        return Matrix([[fix(sum((x * y for x, y in zip(row, col)), ZERO)) for col in zip(*b)] for row in a])
    if isinstance(a, Matrix) and not isinstance(b, list):
        return each(lambda v: mul(v, b), a)
    if isinstance(b, Matrix) and not isinstance(a, list):
        return each(lambda v: mul(a, v), b)
    return each(mul, a, b)


def power(a, b):
    if isinstance(b, Decimal) and b == b.to_integral_value() and abs(b) < 10 ** 6:
        n = int(b)
        if not any(parts(a)):
            if n == 0:
                raise TIError("DOMAIN")
            if n < 0:
                raise TIError("DIVIDE BY 0")
            return ZERO
        if isinstance(a, Decimal):
            return fix(Context(prec=30, traps=[]).power(a, n))
        return from_c(to_c(a) ** n)
    if isinstance(a, Decimal) and isinstance(b, Decimal):
        if a > 0:
            return fix(Context(prec=30, traps=[]).power(a, b))
        if a == 0:
            if b < 0:
                raise TIError("DIVIDE BY 0")
            return ZERO
        raise TIError("NONREAL ANS")
    return from_c(to_c(a) ** to_c(b))


def op_pow(a, b):
    if isinstance(a, Matrix):
        n = integer(b)
        if len(a) != len(a[0]):
            raise TIError("INVALID DIM")
        if n < 0:
            raise TIError("DOMAIN")
        out = identity(len(a))
        for _ in range(n):
            out = op_mul(out, a)
        return out
    return each(power, a, b)


def root(n, x):
    x, n = real(x), real(n)
    if x < 0:
        if n == n.to_integral_value() and int(n) % 2:
            return neg(root(n, -x))
        raise TIError("NONREAL ANS")
    if not n:
        raise TIError("DIVIDE BY 0")
    return nice_root(x, n)


def nice_root(x, n):
    value = fix(Context(prec=30, traps=[]).power(x, WIDE.divide(ONE, n))) if x else ZERO
    near = value.to_integral_value()
    return near if n == int(n) and 0 < n < 50 and near ** int(n) == x else value


def square_root(x):
    if isinstance(x, Cx):
        return from_c(to_c(x) ** 0.5)
    if x < 0:
        raise TIError("NONREAL ANS")
    return fix(WIDE.sqrt(x))


def factorial(x):
    x = real(x)
    if x < 0 or x > 69 or (2 * x) % 1:
        raise TIError("DOMAIN")
    return fix(D(math.factorial(int(x)))) if x % 1 == 0 else from_float(math.gamma(float(x) + 1))


def choose(n, r, ordered):
    n, r = integer(n), integer(r)
    if n < 0 or r < 0:
        raise TIError("DOMAIN")
    return fix(D(math.perm(n, r) if ordered else math.comb(n, r)))


def rel(test):
    def run(m, a, b):
        if isinstance(a, Str) or isinstance(b, Str):
            if not (isinstance(a, Str) and isinstance(b, Str)):
                raise TIError("DATA TYPE")
            same = a == b
            if test(0) and not test(1):
                return D(int(same))
            if test(1) and test(-1):
                return D(int(not same))
            raise TIError("DATA TYPE")

        def one(x, y):
            if isinstance(x, Cx) or isinstance(y, Cx):
                if test(1) != test(-1):
                    raise TIError("DATA TYPE")
                same_ = parts(x) == parts(y)
                return D(int(test(0) if same_ else test(1)))
            return D(int(test(compare(x, y, m.compare_digits))))
        return each(one, a, b)
    return run


REL = {"=": rel(lambda d: d == 0), "≠": rel(lambda d: d != 0), "<": rel(lambda d: d < 0),
       ">": rel(lambda d: d > 0), "≤": rel(lambda d: d <= 0), "≥": rel(lambda d: d >= 0)}
LOGIC = {" and ": lambda a, b: a and b, " or ": lambda a, b: a or b, " xor ": lambda a, b: bool(a) != bool(b)}


def rad(m, x):
    return float(x) * math.pi / 180 if m.degree else float(x)


def unrad(m, x):
    return from_float(math.degrees(x) if m.degree else x)


def snap(x):
    """Trig results of exact angles: the calculator returns 0 where a float leaves ~1E-16."""
    return ZERO if abs(x) < 2e-13 else from_float(x)


def trig(fn):
    def run(m, a):
        def one(x):
            angle = rad(m, real(x))
            if fn == "tan":
                if abs(math.cos(angle)) < 2e-13:
                    raise TIError("DOMAIN")
                return snap(math.tan(angle))
            return snap(getattr(math, fn)(angle))
        return each(one, a)
    return run


def inverse(fn):
    def run(m, a):
        def one(x):
            x = real(x)
            if fn != "atan" and abs(x) > 1:
                raise TIError("DOMAIN")
            return unrad(m, getattr(math, fn)(float(x)))
        return each(one, a)
    return run


def plain(fn):
    return lambda m, *args: each(fn, *args)


def realfn(fn):
    return lambda m, *args: each(lambda *xs: fn(*(real(x) for x in xs)), *args)


def ti_round(x, n=D(9)):
    n = integer(n)
    if not 0 <= n <= 9:
        raise TIError("DOMAIN")
    p, q = parts(x)
    unit = D(1).scaleb(-n)
    wide = Context(prec=130, rounding=ROUND_HALF_UP)
    return num(p.quantize(unit, ROUND_HALF_UP, wide), q.quantize(unit, ROUND_HALF_UP, wide))


def logarithm(base10):
    def one(x):
        if isinstance(x, Decimal):
            if x == 0:
                raise TIError("DOMAIN")
            if x < 0:
                raise TIError("NONREAL ANS")
            return fix(WIDE.log10(x) if base10 else WIDE.ln(x))
        z = to_c(x)
        value = complex(math.log(abs(z)), math.atan2(z.imag, z.real))
        return from_c(value / math.log(10) if base10 else value)
    return one


def whole_pair(fn):
    def one(a, b):
        a, b = integer(a), integer(b)
        # References disagree about 0, so programs must handle it themselves.
        if not (0 < a < 10 ** 12 and 0 < b < 10 ** 12):
            raise TIError("DOMAIN")
        return fix(D(fn(a, b)))
    return one


def remainder(a, b):
    a, b = integer(a), integer(b)
    if b == 0:
        raise TIError("DIVIDE BY 0")
    if a < 0 or b < 0:
        raise TIError("DOMAIN")
    return D(a % b)


def flat(values):
    if isinstance(values, Matrix) or not isinstance(values, list):
        raise TIError("DATA TYPE")
    if not values:
        raise TIError("INVALID DIM")
    return values


def total(values):
    out = ZERO
    for v in values:
        out = add(out, v)
    return out


def extreme(pick):
    def run(m, a, b=None):
        if b is None:
            return pick(real(v) for v in flat(a))
        return each(lambda x, y: pick(real(x), real(y)), a, b)
    return run


def span(args):
    if len(args) == 3:
        start, stop = integer(args[1]), integer(args[2])
        if start < 1 or stop < start:
            raise TIError("DOMAIN")
        return start, stop
    return None


def fold(fn):
    def run(m, *args):
        values, rng = flat(args[0]), span(args)
        return fn(values[rng[0] - 1:rng[1]] if rng else values)
    return run


def product(values):
    out = ONE
    for v in values:
        out = mul(out, v)
    return out


def stat(which):
    def run(m, values, freq=None):
        xs = expand(values, freq)
        if which == "mean":
            return summary(xs)["mean"]
        if which == "median":
            return median(sorted(xs))
        if len(xs) < 2:
            raise TIError("STAT" if which else "DOMAIN")
        return summary(xs)["sd" if which == "stdDev" else "var"]
    return run


def substring(m, s, start, length):
    if not isinstance(s, Str):
        raise TIError("DATA TYPE")
    start, length = integer(start), integer(length)
    if start < 1 or length < 1:
        raise TIError("DOMAIN")
    if start + length - 1 > len(s.tokens):
        raise TIError("INVALID DIM")
    return Str(s.tokens[start - 1:start - 1 + length])


def in_string(m, s, part, start=ONE):
    a, b, at = s.tokens, part.tokens, integer(start) - 1
    for i in range(at, len(a) - len(b) + 1):
        if a[i:i + len(b)] == b:
            return D(i + 1)
    return ZERO


def dim(m, x):
    if isinstance(x, Matrix):
        return [D(len(x)), D(len(x[0]))]
    if isinstance(x, list):
        return D(len(x))
    raise TIError("DATA TYPE")


def square(x):
    if not isinstance(x, Matrix):
        raise TIError("DATA TYPE")
    if len(x) != len(x[0]):
        raise TIError("INVALID DIM")
    return x


def identity(n):
    return Matrix([[ONE if r == c else ZERO for c in range(n)] for r in range(n)])


def reduce_rows(x, full=True):
    """Row-reduce with partial pivoting in 14-digit arithmetic. Returns (matrix, determinant factor)."""
    if not isinstance(x, Matrix):
        raise TIError("DATA TYPE")
    a, row, factor = [list(r) for r in x], 0, ONE
    for col in range(len(a[0])):
        if row == len(a):
            break
        pivot = max(range(row, len(a)), key=lambda r: abs(a[r][col]))
        if abs(a[pivot][col]) <= D("1e-13"):
            for r in range(row, len(a)):
                a[r][col] = ZERO
            continue
        if pivot != row:
            a[row], a[pivot] = a[pivot], a[row]
            factor = -factor
        lead = a[row][col]
        factor = mul(factor, lead)
        a[row] = [div(v, lead) for v in a[row]]
        for r in range(0 if full else row + 1, len(a)):
            if r != row and a[r][col]:
                k = a[r][col]
                a[r] = [sub(v, mul(k, w)) for v, w in zip(a[r], a[row])]
        row += 1
    return Matrix(a), factor, row


def row_op(name):
    """*row(value,m,r)  row+(m,r,s)  *row+(value,m,r,s)  rowSwap(m,r,s): change a copy of the matrix."""
    def run(m, *args):
        k, args = (real(args[0]), args[1:]) if name[0] == "*" else (ONE, args)
        if not isinstance(args[0], Matrix):
            raise TIError("DATA TYPE")
        a, rows = Matrix([list(r) for r in args[0]]), [integer(r) - 1 for r in args[1:]]
        if any(not 0 <= r < len(a) for r in rows):
            raise TIError("INVALID DIM")
        if name == "*row(":
            a[rows[0]] = [mul(k, v) for v in a[rows[0]]]
        elif name == "rowSwap(":
            a[rows[0]], a[rows[1]] = a[rows[1]], a[rows[0]]
        else:
            a[rows[1]] = [add(mul(k, v), w) for v, w in zip(a[rows[0]], a[rows[1]])]
        return a
    return run


def det(m, x):
    _, factor, rank = reduce_rows(square(x))
    return factor if rank == len(x) else ZERO


def invert(x):
    n = len(square(x))
    joined = Matrix([list(r) + list(i) for r, i in zip(x, identity(n))])
    if reduce_rows(x)[2] < n:
        raise TIError("SINGULAR MATRIX")
    return Matrix([r[n:] for r in reduce_rows(joined)[0]])


def augment(m, a, b):
    if isinstance(a, Matrix) and isinstance(b, Matrix):
        if len(a) != len(b):
            raise TIError("DIM MISMATCH")
        return Matrix([list(r) + list(s) for r, s in zip(a, b)])
    return flat(a) + flat(b)


def normal_cdf(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


def normalcdf(m, lo, hi, mu=ZERO, sigma=ONE):
    if real(sigma) <= 0:
        raise TIError("DOMAIN")
    a, b = float((lo - mu) / sigma), float((hi - mu) / sigma)
    if a > 0:
        a, b = -b, -a
        return from_float(normal_cdf(b) - normal_cdf(a))
    return from_float(normal_cdf(b) - normal_cdf(a))


def inv_norm(m, area, mu=ZERO, sigma=ONE):
    from statistics import NormalDist
    if not 0 < real(area) < 1 or real(sigma) <= 0:
        raise TIError("DOMAIN")
    return from_float(NormalDist(float(mu), float(sigma)).inv_cdf(float(area)))


def binom(cumulative):
    def run(m, n, p, k=None):
        n, p = integer(n), real(p)
        if n < 0 or not 0 <= p <= 1:
            raise TIError("DOMAIN")

        def exact(j):
            return D(math.comb(n, j)) * Context(prec=30).power(p, j) * Context(prec=30).power(1 - p, n - j) \
                if not (p in (0, 1)) else D(int(j == n * p))

        def one(x):
            x = integer(x)
            if x < 0:
                raise TIError("DOMAIN")
            return fix(sum((exact(j) for j in range(0 if cumulative else x, min(x, n) + 1)), ZERO))
        return each(one, k) if k is not None else [one(D(j)) for j in range(n + 1)]
    return run


def expr(m, s):
    if not isinstance(s, Str) or not s.tokens:
        raise TIError("DATA TYPE")
    return m.eval(s.tokens)


def randint(m, lo, hi, n=None):
    lo, hi = integer(lo), integer(hi)
    pick = lambda: D(m.random.randint(min(lo, hi), max(lo, hi)))
    return pick() if n is None else [pick() for _ in range(integer(n))]


def polar(which):
    def run(m, a, b):
        def one(x, y):
            x, y = real(x), real(y)
            if which == "r":
                return absolute(Cx(x, y))
            if which == "θ":
                return unrad(m, math.atan2(float(y), float(x)))
            fn = math.cos if which == "x" else math.sin
            return fix(x * snap(fn(rad(m, y))))
        return each(one, a, b)
    return run


FUNCS = {
    "(": lambda m, x: x,
    "√(": plain(square_root), "³√(": plain(lambda x: root(D(3), x)),
    "abs(": plain(absolute), "int(": plain(lambda x: fix(real(x).to_integral_value(ROUND_FLOOR))),
    "iPart(": realfn(lambda x: fix(D(int(x)))), "fPart(": realfn(lambda x: fix(x - int(x))),
    "not(": realfn(lambda x: D(int(x == 0))), "round(": plain(ti_round),
    "ln(": plain(logarithm(False)), "log(": plain(logarithm(True)),
    "𝑒^(": lambda m, a: each(lambda x: fix(WIDE.exp(x)) if isinstance(x, Decimal) else from_c(
        math.e ** to_c(x)), a),
    "₁₀^(": plain(lambda x: power(D(10), x)),
    "logBASE(": plain(lambda x, b: div(logarithm(False)(x), logarithm(False)(b))),
    "sin(": trig("sin"), "cos(": trig("cos"), "tan(": trig("tan"),
    "sin⁻¹(": inverse("asin"), "cos⁻¹(": inverse("acos"), "tan⁻¹(": inverse("atan"),
    "sinh(": realfn(lambda x: from_float(math.sinh(x))), "cosh(": realfn(lambda x: from_float(math.cosh(x))),
    "tanh(": realfn(lambda x: from_float(math.tanh(x))),
    "gcd(": plain(whole_pair(math.gcd)), "lcm(": plain(whole_pair(math.lcm)), "remainder(": plain(remainder),
    "max(": extreme(max), "min(": extreme(min),
    "sum(": fold(total), "prod(": fold(product),
    "mean(": stat("mean"), "median(": stat("median"), "stdDev(": stat("stdDev"), "variance(": stat("variance"),
    "dim(": dim, "length(": lambda m, s: D(len(s.tokens)), "sub(": substring, "inString(": in_string,
    "expr(": expr, "augment(": augment, "cumSum(": lambda m, a: [total(flat(a)[:i + 1]) for i in range(len(a))],
    "ΔList(": lambda m, a: [sub(q, p) for p, q in zip(a, a[1:])],
    "real(": plain(lambda x: parts(x)[0]), "imag(": plain(lambda x: parts(x)[1]),
    "conj(": plain(lambda x: num(parts(x)[0], -parts(x)[1])),
    "angle(": lambda m, a: each(lambda x: unrad(m, math.atan2(*reversed([float(v) for v in parts(x)]))), a),
    "det(": det, "identity(": lambda m, n: identity(integer(n)),
    "rref(": lambda m, x: reduce_rows(x)[0], "ref(": lambda m, x: reduce_rows(x, False)[0],
    **{name: row_op(name) for name in ("*row(", "row+(", "*row+(", "rowSwap(")},
    "normalcdf(": normalcdf, "invNorm(": inv_norm,
    "normalpdf(": lambda m, x, mu=ZERO, s=ONE: from_float(
        math.exp(-float((x - mu) / s) ** 2 / 2) / float(s) / math.sqrt(2 * math.pi)),
    "binompdf(": binom(False), "binomcdf(": binom(True), "randInt(": randint,
    "R►Pr(": polar("r"), "R►Pθ(": polar("θ"), "P►Rx(": polar("x"), "P►Ry(": polar("y"),
}
# Functions whose first argument is re-evaluated with a changing variable.
LAZY = {"seq(", "nDeriv(", "fnInt(", "solve("}
POSTFIX = {"²", "³", "⁻¹", "!", "°", "ʳ", "ᵀ"}
STAT_VARS = {"[n]", "x̄", "ȳ", "Σx", "Σx²", "Σy", "Σy²", "Σxy", "Sx", "Sy", "σx", "σy", "minX", "maxX",
             "Med", "Q₁", "Q₃", "[a]", "[b]", "[r]", "r²"}


def postfix(tok):
    def run(m, x):
        if tok == "ᵀ":
            if not isinstance(x, Matrix):
                raise TIError("DATA TYPE")
            return Matrix([list(c) for c in zip(*x)])
        if tok == "⁻¹":
            return invert(x) if isinstance(x, Matrix) else each(lambda v: div(ONE, v), x)
        if tok in "²³":
            return op_pow(x, D(2 if tok == "²" else 3))
        if tok == "!":
            return each(factorial, x)
        if tok == "°":
            return x if m.degree else each(lambda v: fix(WIDE.divide(real(v) * PI, D(180))), x)
        return each(lambda v: fix(WIDE.divide(real(v) * 180, PI)), x) if m.degree else x
    return run


def lazy(name, body, var, args):
    def run(m):
        saved = m.vars[var]

        def f(x):
            m.vars[var] = x if isinstance(x, Decimal) else from_float(x)
            return body(m)
        try:
            values = [a(m) for a in args]
            if name == "seq(":
                x, stop = real(values[0]), real(values[1])
                by = real(values[2]) if len(values) > 2 else ONE
                if not by:
                    raise TIError("INCREMENT")
                out = []
                while (by > 0 and x <= stop) or (by < 0 and x >= stop):
                    out.append(f(x))
                    x = add(x, by)
                if not out:
                    raise TIError("DOMAIN")
                if len(out) > 999:
                    raise TIError("INVALID DIM")
                return out
            if name == "nDeriv(":
                x, h = real(values[0]), real(values[1]) if len(values) > 1 else D("0.001")
                return div(sub(f(add(x, h)), f(sub(x, h))), mul(D(2), h))
            if name == "fnInt(":
                return integrate(f, real(values[0]), real(values[1]))
            return find_root(f, *values)
        finally:
            m.vars[var] = saved
    return run


def integrate(f, a, b):
    """Adaptive 7/15-point Gauss-Kronrod, the method TI documents for fnInt(."""
    xk = [0.991455371120812639206854697526329, 0.949107912342758524526189684047851,
          0.864864423359769072789712788640926, 0.741531185599394439863864773280788,
          0.586087235467691130294144445693013, 0.405845151377397166906606412076961,
          0.207784955007898467600689403773245, 0.0]
    wk = [0.022935322010529224963732008058970, 0.063092092629978553290700663189204,
          0.104790010322250183839876322541518, 0.140653259715525918745189590510238,
          0.169004726639267902826583426598550, 0.190350578064785409913256402421014,
          0.204432940075298892414161999234649, 0.209482141084727828012999174891714]
    wg = [0.129484966168869693270611432679082, 0.279705391489276667901467771423780,
          0.381830050505118944950369775488975, 0.417959183673469387755102040816327]

    def piece(lo, hi, tol, depth):
        mid, half = (lo + hi) / 2, (hi - lo) / 2
        k = g = 0.0
        for i, x in enumerate(xk):
            for s in ((x,) if x == 0 else (x, -x)):
                y = float(real(f(mid + half * s)))
                k += wk[i] * y
                if i % 2:
                    g += wg[i // 2] * y
        if abs(k - g) * abs(half) <= tol or depth == 0:
            return k * half
        return piece(lo, mid, tol / 2, depth - 1) + piece(mid, hi, tol / 2, depth - 1)
    return from_float(piece(float(a), float(b), 1e-9, 12))


def find_root(f, guess, bounds=None):
    lo, hi = (float(real(v)) for v in bounds) if bounds else (-1e99, 1e99)
    g = lambda x: float(real(f(x)))
    x = float(real(guess))
    if g(x) == 0:
        return from_float(x)
    step = max(abs(x), 1) * 0.01
    while step < 1e12:
        for y in (x - step, x + step):
            y = min(max(y, lo), hi)
            if g(x) * g(y) <= 0:
                a, b = min(x, y), max(x, y)
                for _ in range(200):
                    c = (a + b) / 2
                    if g(a) * g(c) <= 0:
                        b = c
                    else:
                        a = c
                return from_float((a + b) / 2)
        step *= 1.6
    raise TIError("NO SIGN CHNG")


class Parser:
    """Recursive-descent parser following TI's order of operations. Builds closures taking a Machine."""

    def __init__(self, toks):
        self.toks, self.i = toks, 0

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else None

    def next(self):
        tok = self.peek()
        self.i += 1
        return tok

    def syntax(self):
        text = "".join(self.toks)
        return TIError(f"SYNTAX in {text!r} at token {self.i + 1}")

    def parse(self):
        tree = self.logic_or()
        if self.peek() is not None:
            tok = self.peek()
            if len(tok) > 1 and tok not in POSTFIX and tok not in LOGIC and not tok.startswith("►"):
                raise Unsupported(tok)
            raise self.syntax()
        return tree

    def chain(self, lower, table):
        left = lower()
        while self.peek() in table:
            left = self.binary(table[self.next()], left, lower())
        return left

    @staticmethod
    def binary(fn, a, b):
        return lambda m: fn(m, a(m), b(m))

    @staticmethod
    def logic(name):
        return lambda m, a, b: each(lambda x, y: D(int(bool(LOGIC[name](real(x), real(y))))), a, b)

    def logic_or(self):
        return self.chain(self.logic_and, {k: self.logic(k) for k in (" or ", " xor ")})

    def logic_and(self):
        return self.chain(self.relation, {" and ": self.logic(" and ")})

    def relation(self):
        return self.chain(self.sums, REL)

    def sums(self):
        return self.chain(self.terms, {"+": lambda m, a, b: op_add(a, b), "-": lambda m, a, b: op_sub(a, b)})

    def terms(self):
        left = self.counts()
        while True:
            tok = self.peek()
            if tok in ("*", "/"):
                self.next()
                fn = (lambda m, a, b: op_mul(a, b)) if tok == "*" else \
                    (lambda m, a, b: op_mul(a, invert(b)) if isinstance(b, Matrix) else
                     each(lambda v: div(v, b), a) if isinstance(a, Matrix) and not isinstance(b, list)
                     else each(div, a, b))
                left = self.binary(fn, left, self.counts())
            elif self.starts_value(tok):
                left = self.binary(lambda m, a, b: op_mul(a, b), left, self.counts())
            else:
                return left

    def counts(self):
        table = {name: (lambda m, a, b, o=o: each(lambda n, r: choose(n, r, o), a, b))
                 for name, o in ((" nPr ", True), (" nCr ", False))}
        return self.chain(self.negation, table)

    def negation(self):
        if self.peek() == "⁻":
            self.next()
            inner = self.negation()
            return lambda m: each(neg, inner(m))
        return self.powers()

    def powers(self):
        left = self.postfixed()
        while self.peek() in ("^", "ˣ√"):
            tok = self.next()
            if self.peek() == "⁻":
                self.next()
                value = self.postfixed()
                right = (lambda v: lambda m: each(neg, v(m)))(value)
            else:
                right = self.postfixed()
            left = self.binary((lambda m, a, b: op_pow(a, b)) if tok == "^" else
                               (lambda m, a, b: each(root, a, b)), left, right)
            while self.peek() in POSTFIX:
                fn, value = postfix(self.next()), left
                left = (lambda f, v: lambda m: f(m, v(m)))(fn, value)
        return left

    def postfixed(self):
        value = self.atom()
        while self.peek() in POSTFIX:
            value = (lambda f, v: lambda m: f(m, v(m)))(postfix(self.next()), value)
        return value

    def starts_value(self, tok):
        return tok is not None and (
            re.fullmatch(r"[0-9.A-Zθπ𝑒𝑖]", tok) is not None or tok in FUNCS or tok in LAZY or tok in STAT_VARS
            or tok in ("ᴇ", "Ans", "rand", "{", "[", "ʟ", '"') or tok.startswith("Str")
            or re.fullmatch(r"L[₁-₆]|\[[A-J]\]", tok) is not None)

    def close(self, end=")"):
        if self.peek() == end:
            self.next()
        elif self.peek() is not None:
            raise self.syntax()

    def args(self, end=")"):
        out = [self.logic_or()]
        while self.peek() == ",":
            self.next()
            out.append(self.logic_or())
        self.close(end)
        return out

    def number(self):
        text = ""
        while self.peek() is not None and self.peek() in "0123456789.":
            text += self.next()
        exponent = ""
        if self.peek() == "ᴇ":
            self.next()
            if self.peek() == "⁻":
                self.next()
                exponent = "-"
            while self.peek() is not None and self.peek() in "0123456789":
                exponent += self.next()
            if exponent in ("", "-"):
                raise self.syntax()
        if text.count(".") > 1 or text == ".":
            raise self.syntax()
        value = fix(D((text or "1") + ("E" + exponent if exponent else "")))
        return lambda m: value

    def atom(self):
        tok = self.peek()
        if tok is None:
            raise self.syntax()
        if tok in "0123456789." or tok == "ᴇ":
            return self.number()
        self.next()
        if re.fullmatch("[A-Zθ]", tok):
            return lambda m: m.vars[tok]
        if tok == "π":
            return lambda m: PI
        if tok == "𝑒":
            return lambda m: D("2.718281828459")
        if tok == "𝑖":
            return lambda m: Cx(ZERO, ONE)
        if tok == "Ans":
            return lambda m: m.ans
        if tok == "rand":
            return lambda m: from_float(m.random.random())
        if tok == '"':
            text = []
            while self.peek() is not None:
                t = self.next()
                if t == '"':
                    break
                text.append(t)
            value = Str(tuple(text))
            return lambda m: value
        if tok.startswith("Str") and len(tok) == 4:
            def string(m):
                if tok not in m.strings:
                    raise TIError("UNDEFINED")
                return m.strings[tok]
            return string
        if tok == "{":
            items = self.args("}")
            return lambda m: [self.item(a(m)) for a in items]
        if tok == "[":
            rows = []
            while self.peek() == "[":
                self.next()
                rows.append(self.args("]"))
            self.close("]")

            def build(m):
                out = Matrix([[real(a(m)) for a in row] for row in rows])
                if len({len(r) for r in out}) != 1:
                    raise TIError("DIM MISMATCH")
                return out
            return build
        if tok == "ʟ" or re.fullmatch("L[₁-₆]", tok):
            name, rest = Machine.list_name(self.toks[self.i - 1:])
            self.i = len(self.toks) - len(rest)
            if self.peek() == "(":
                self.next()
                at = self.args()[0]

                def element(m):
                    values, k = m.get_list(name), integer(at(m))
                    if not 1 <= k <= len(values):
                        raise TIError("INVALID DIM")
                    return values[k - 1]
                return element
            return lambda m: m.get_list(name)
        if re.fullmatch(r"\[[A-J]\]", tok):
            if self.peek() == "(":
                self.next()
                row, col = self.args()

                def cell(m):
                    r, c = integer(row(m)), integer(col(m))
                    x = self.matrix(m, tok)
                    if not (1 <= r <= len(x) and 1 <= c <= len(x[0])):
                        raise TIError("INVALID DIM")
                    return x[r - 1][c - 1]
                return cell
            return lambda m: self.matrix(m, tok)
        if tok in LAZY:
            body = self.logic_or()
            if self.next() != ",":
                raise self.syntax()
            var = self.next()
            if not re.fullmatch("[A-Zθ]", var or "") or self.next() != ",":
                raise self.syntax()
            return lazy(tok, body, var, self.args())
        if tok in FUNCS:
            fn, args = FUNCS[tok], self.args()

            def call(m):
                try:
                    return fn(m, *(a(m) for a in args))
                except (TypeError, AttributeError) as err:
                    raise TIError(f"ARGUMENT or DATA TYPE in {tok}: {err}") from err
            return call
        if tok in STAT_VARS:
            def statistic(m):
                if m.stats.get(tok) is None:
                    raise TIError("UNDEFINED")
                return m.stats[tok]
            return statistic
        if len(tok) > 1 and tok not in POSTFIX:
            raise Unsupported(tok)
        raise self.syntax()

    @staticmethod
    def item(value):
        parts(value)
        return value

    @staticmethod
    def matrix(m, name):
        if name not in m.matrices:
            raise TIError("UNDEFINED")
        return m.matrices[name]
