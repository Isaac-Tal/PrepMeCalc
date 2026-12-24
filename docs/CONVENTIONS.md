# Program conventions

Read this before writing a program. `src/algebra/QUAD.bas` is the reference: copy its structure. The build enforces the rules marked ✔.

## Adding a program

1. Find its entry in `registry/<category>.json`. The filename and menu text are already chosen. ✔
2. Write `src/<category>/<FILENAME>.bas`.
3. Write `tests/cases/<category>/<FILENAME>.py`.
4. Run `python scripts/build.py --only FILENAME` until it passes. Try it by hand with `python scripts/run.py FILENAME`.
5. Run `python scripts/build.py` and `python -m pytest`, then commit everything, including generated files.

Generated files are `programs/`, `programs.json`, `PROGRESS.md`, `docs/VARIABLES.md`, `src/launchers/`, and the marked parts of `README.md` and `docs/EXAM-POLICY.md`. Never edit them. If they conflict in a merge, take either side and run `python scripts/build.py` again. Launchers add a program by themselves once it passes.

If the interpreter reports an unsupported token, add it to `scripts/ti/interp.py` with a test in `tests/test_interp.py`. Do not work around it, and never loosen a check to make a program pass.

## Source format

- One statement per line. Lines that start with `//` are comments, and indentation is ignored.
- Start with the same header as `QUAD.bas`: name, what it does, copyright, and the meaning of each variable.
- Type tokens as the calculator shows them: `→ ≤ ≥ ≠ √( ² ³ ⁻¹ π θ ʟ ᴇ 𝑖 ►Frac sin⁻¹( 𝑒^(`.
- `⁻` is the negative sign and `-` is subtraction. `⁻3` and `5-3` are right; `-3` is an error on the calculator. ✔
- `!=`, `>=` and `<=` turn into `≠`, `≥` and `≤`, even inside text, so a label such as `"N!="` would show `N≠`. Write `"N! ="`. ✔
- Some algebra is spelled like the calculator's own variables: `R²`, `PV`, `FV`, `PMT`, `P/Y`, `C/Y`, `I%`. Write `RR`, `VP`, `C/(Y)` and so on. ✔ `Q²`, `S²` and the other letters are safe.
- Statistics results are written `[a] [b] [r] [n] x̄ Sx σx Σx Med Q₁ Q₃`.
- Use only tokens that the TI-84 Plus also has, when you can. `toString(`, `piecewise(`, `Wait`, and colors are CE-only, and using one marks the program "CE only".

## Screens

Design for 16 columns. The CE has 26, but the TI-84 Plus has 16.

- Fixed text and prompts: at most 16 columns. Prompts read best at 12 or fewer. ✔
- Menus: title up to 16 columns, items up to 14, at most 7 items. ✔
- At most 7 lines between `ClrHome` or `Pause` stops, counting input lines. ✔
- Text built while running can reach 26 columns. ✔ Show a decimal too, since the TI-84 Plus cuts off long text.
- Everything in capitals. Labels end with `=`, and the value goes on the next line: `Disp "AREA=",A`.
- Show units or meaning in the label where there is room.
- No splash screens, animation, or `getKey`. ✔

The flow is always the same:

```
Lbl 1
ClrHome
Disp "PROGRAM TITLE","FORMULA OR HINT"
Input "A=",A
...
Lbl 8
Pause
DelVar ʟPM
Menu("PROGRAM TITLE","AGAIN",1,"MAIN MENU",9,"QUIT",0)
Lbl 9
Return
Lbl 0
Stop
```

`Return` goes back to a launcher and `Stop` leaves everything. Use exactly the texts `AGAIN`, `MAIN MENU`, and `QUIT`. A program with several tools starts with its own `Menu(`, and `AGAIN` goes back to it.

## The user's data

| Use freely | Never change |
|---|---|
| `A` to `Z` | `θ` ✔ |
| Lists named `ʟPM` plus up to 3 characters, such as `ʟPMX` | `L₁` to `L₆`, other named lists ✔ |
| `Str6` to `Str0` | `Str1` to `Str5` ✔ |
| `[H]`, `[I]`, `[J]` | `[A]` to `[G]` ✔ |
| | Y= equations, MODE settings, graph screen ✔ |

Delete temporary lists, strings, and matrices before the final menu. Reading the user's `L₁` is fine if the prompt says so. Regression and `1-Var Stats` commands overwrite the statistics variables; that is allowed.

Variables hold leftovers from earlier programs. Set every variable before reading it. The tests fill them with junk to catch this.

## Degrees and radians

Never switch modes. These give the same answer in either mode:

- Angle in degrees: `sin(X°)`. Angle in radians: `sin(Xʳ)`.
- Inverse, answer in degrees: `90sin⁻¹(X)/sin⁻¹(1)`, `90cos⁻¹(X)/sin⁻¹(1)`, `45tan⁻¹(X)/tan⁻¹(1)`. For radians, use `π/2` or `π/4` in place of `90` or `45`.
- Ask for the unit with a menu when a program supports both.

## Numbers

- Never round before the final display. Let the calculator show its usual 10 digits; do not add `round(` just to look tidy.
- Show the decimal answer first. Then show the exact one on its own page titled `EXACT…`, if it is different and small enough.
- Fractions: `Disp "X=",X►Frac`. `►Frac` works only at the end of a `Disp`.
- The calculator stores 14 digits, but `=`, `<`, and the others compare only about 10. For large whole numbers write `If A-B=0`, not `If A=B`. For a whole-number test write `If fPart(X)=0`, not `If X=int(X)`.
- After subtracting nearly equal decimals, treat a tiny result as 0, relative to the size of the inputs. See `D` in `QUAD.bas`.
- `gcd(` and `lcm(` need whole numbers from 1 up to 1ᴇ12. Handle 0 yourself.
- Joining an empty string is an error on the calculator. Start with `" "` and trim with `sub(`.

Whole number `L` (0 up to 1ᴇ13) to text in `Str6`:

```
" "→Str6
Repeat L=0
  sub("0123456789",round(10fPart(L/10),0)+1,1)+Str6→Str6
  int(L/10)→L
End
sub(Str6,1,length(Str6)-1)→Str6
```

## Bad input

The user must never see a calculator error. Check before calculating: division by zero, square roots and logs of negatives, impossible shapes, lengths ≤ 0, probabilities outside 0 to 1, counts that are not whole numbers, and complex numbers where `imag(` is not 0. Say what is wrong in plain words, then go to the final menu. Say `NO SOLUTION` and `INFINITELY MANY` + `SOLUTIONS` in exactly those words.

## Blocks and Goto

A `Goto` or `Menu(` inside `If-Then`, `For(`, `While`, or `Repeat` leaks memory every time. ✔ Use a plain `If` with the `Goto` on the next line, outside any block:

```
If A=0
Goto 4
```

## Memory

All 90 programs and the menus should fit together in the CE's 154,000 bytes of RAM with room to spare. **Aim for 1,300 bytes or less.** `QUAD` is larger because it builds exact radicals as text. The build refuses anything over 2,500. ✔

## Tests

Write cases as in `tests/cases/algebra/QUAD.py`. The full description of a case is in `scripts/ti/harness.py`.

- At least 5 `normal`, 1 `edge`, and 1 `invalid`. ✔ Cover every menu option and every message.
- Work out expected answers independently, by hand or with a Python formula. Never paste what the program printed.
- Inputs are listed in order, and a menu choice is the item's exact text. The final `QUIT` is automatic.
- Where random inputs are possible, add a randomized test like `tests/test_quad_random.py`.
- The build limits a case to 20,000 steps. A calculator is slow, so aim for under 1,500.

## Exam notes

Set `exam_note` in the registry if the program solves equations, manipulates expressions, or produces equations. Otherwise use `null`. When unsure, set it.

Set `not_solver` to a short reason only if you are certain that the program just calculates with what the user enters. It must not find a missing value from a result, simplify radicals, or produce an equation. The README lists these programs. When unsure, leave it out. A program cannot have both. ✔ Check it again whenever the program gains a feature.
