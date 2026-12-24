# Contributing

Thank you for helping. You do not need a calculator to contribute.

## Report a problem

Open an [issue](https://github.com/Isaac-Tal/PrepMeCalc/issues) with the program name, what you typed, what it showed, what you expected, and your calculator model and OS version.

## Test on a calculator

This is the most useful help. Follow [Recording a calculator test](docs/TESTING.md#recording-a-calculator-test).

## Change or add a program

```
git clone https://github.com/Isaac-Tal/PrepMeCalc
cd PrepMeCalc
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python scripts/run.py QUAD       # try a program in the terminal
```

1. Read [docs/CONVENTIONS.md](docs/CONVENTIONS.md). It covers names, screens, variables, and accuracy.
2. Edit the source in `src/` and its cases in `tests/cases/`. When a program changes, raise `version` and set `updated` in `registry/`.
3. Run `python scripts/build.py`, then `python -m pytest`.
4. Commit the source and the generated files together, and open a pull request.

Edit `.bas` files as text. They are the project's source format, so the build turns them into `.8xp` files; do not paste them into TI Connect CE.

| Command | What it does |
|---|---|
| `python scripts/build.py` | Compiles and tests everything, then updates generated files |
| `python scripts/build.py --only QUAD` | Checks one program and writes nothing |
| `python scripts/build.py --check` | Fails if a generated file is out of date |
| `python scripts/run.py QUAD` | Runs a program in the terminal |
| `python scripts/bundle.py` | Makes ZIP files in `dist/`, which stays out of the repository |

## Rules

- Submit only your own work, under the MIT License. Do not copy programs from other sites.
- Do not add calculator ROMs or TI software.
- Never claim a test that did not happen.
