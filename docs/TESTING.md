# How testing works

## Status levels

| Status | Meaning |
|---|---|
| Planned | No source yet. |
| In Development | There is source, but it does not compile cleanly. |
| Tokenized | It compiles to a valid `.8xp`, but its tests are missing or fail. |
| Mathematically Verified | Every test case passes in the project's interpreter. |
| Emulator Tested | Someone ran this exact file in an emulator with a real TI operating system. |
| Hardware Tested | Someone ran this exact file on a physical calculator. |

The build works these out. Nobody sets them by hand, and only programs that are at least Mathematically Verified get a file in `programs/`.

## What the build checks

1. **Source:** a linter finds misspelled commands, missing labels, `Goto` out of a block (which leaks calculator memory), text too wide for the screen, and anything that would overwrite user data.
2. **File:** each `.8xp` is read back byte by byte. Signature, lengths, name, type, and checksum must be right.
3. **Math:** each program needs at least five normal cases, one edge case, and one invalid input. Expected answers come from independent work, not from the program's own output. Each case runs four times: Radian and Degree mode, each with 10-digit and 14-digit comparisons.
4. **Menus:** every launcher item is picked once to prove that it runs the right program.

Run it yourself with Python 3.10 or later:

```
pip install -r requirements.txt
python scripts/build.py
python -m pytest -n auto
```

## What the interpreter is not

`scripts/ti/interp.py` runs the tokens from the finished file with 14-digit decimal arithmetic. It is not a calculator. It cannot prove how the screen looks, how fast a program runs, or that TI's operating system agrees on every detail. That is why it never earns the "Emulator Tested" or "Hardware Tested" status.

## Recording a calculator test

Run the program on the calculator, try at least its normal, edge, and invalid cases, then add a record to `tests/device-tests.json`:

```json
{
  "QUAD": [
    {
      "kind": "hardware",
      "date": "YYYY-MM-DD",
      "model": "TI-84 Plus CE",
      "os": "the version shown under MEMORY, About",
      "tester": "your name",
      "result": "pass",
      "sha256": "copy this from programs.json"
    }
  ]
}
```

The hash ties the result to one exact file. If the program changes, its status drops back until someone tests the new file. Use `"kind": "emulator"` for an emulator, and `"result": "fail"` with a `"notes"` field for a failure. Never record a test that did not happen. This project does not include or link to calculator ROMs.

## To confirm on a real calculator

These come from references, not from a device. Check them first when hardware is available:

- `Disp X►Frac` as the last item in a `Disp`, in both MathPrint and Classic mode.
- Showing a complex number such as `H-Y𝑖` while MODE is set to REAL.
- Whether `Input "TEXT",Str0` needs the user to type quotation marks.
- `gcd(` with a zero argument. Programs avoid it.
- How long `QUAD` takes on `1, 1, -24999997`, its slowest case.
- **MAIN MENU** returning to a launcher, and **QUIT** leaving it.
- Exact values in `TRIGFUNC` and `UNITCIRC`, which count on `sub(` treating `√(` as one character.
- `R►Pθ(` in `LAWCOS`, in both Radian and Degree mode.
- Typing `π` at an `Input` prompt.
- Typing a list, or `L₁`, at an `Input` that stores to a named list (Statistics programs).
- Scrolling a long list shown with `Pause`.
- `imag(` on a list of real numbers, and `mean(` and `median(` with a frequency list.
- The `%` sign in program text.
- How long `PRIMEFAC` takes on 9999999967, its slowest case.
- `DIVISORS` on 73513440, which scrolls a list of 768 divisors.
- `SCINOT` adding 1,900 and 1,⁻900: `10^(⁻1800)` must give 0, not an error.
- `GEOM2D` uses a string variable as a prompt (`Input Str8,A`). Try it on a TI-84 Plus too.
- `expr(Str0)` with a function typed at `F(X)=`, including keys such as SIN, LN and √ (Advanced Mathematics programs).
- `Pause` showing a matrix, and `[J]►Frac` as the last item in a `Disp` (`MATRIX`).
- `POLYROOT` at degree 8, which may take a minute or more, and its list of complex roots in REAL mode.
- `COMPLEX` answers in REAL mode, and the factor pairs of 1000000 in `FACTOR`.
- `BINOMPRB` with N near 998, and the table that `TWOWAY` shows with `Pause`.
- How long `INTEGRAL` takes on `1/X` from 0 to 1, and `RIEMANN` on all four sums with 100 strips.
