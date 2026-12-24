"""Z-Score Calculator. Probabilities come from published normal tables, extended with Python's erfc."""
from math import erfc, sqrt

from ti.harness import Case

X, Z, B, P = "Z FROM X", "X FROM Z", "AREA BETWEEN", "X FROM % BELOW"


def below(z):
    return erfc(-z / sqrt(2)) / 2


CASES = [
    Case("one and a half above", [X, 100, 10, 115], {"Z=": 1.5, "P(BELOW X)=": 0.9331927987, "P(ABOVE X)=": 0.0668072013},
         tol=1e-8),
    Case("below the mean", [X, 500, 100, 400], {"Z=": -1, "P(BELOW X)=": 0.1586552539, "P(ABOVE X)=": 0.8413447461},
         tol=1e-8),
    Case("X from Z", [Z, 500, 100, 1.2], {"X=": 620}),
    Case("X from negative Z", [Z, 20, 4, -2.5], {"X=": 10}),
    Case("within one deviation", [B, 50, 5, 45, 55], {"Z FROM=": -1, "Z TO=": 1, "P(BETWEEN)=": 0.6826894921}, tol=1e-8),
    Case("ends in the other order", [B, 0, 1, 2, -1], {"Z FROM=": -1, "Z TO=": 2, "P(BETWEEN)=": below(2) - below(-1)},
         tol=1e-8),
    Case("97.5th percentile", [P, 100, 15, 97.5], {"Z=": 1.959963985, "X=": 100 + 15 * 1.959963985}, tol=1e-8),
    Case("at the mean", [X, 7, 2, 7], {"Z=": 0, "P(BELOW X)=": 0.5, "P(ABOVE X)=": 0.5}, kind="edge"),
    Case("median percentile", [P, 7, 2, 50], {"Z=": 0, "X=": 7}, kind="edge"),
    Case("far tail keeps its digits", [X, 0, 1, 8], {"P(ABOVE X)=": below(-8), "P(BELOW X)=": 1}, kind="edge"),
    Case("empty interval", [B, 0, 1, 1, 1], {"P(BETWEEN)=": 0}, kind="edge"),
    Case("SD zero", [X, 5, 0, 5], shows=["SD MUST BE"], kind="invalid"),
    Case("SD negative", [Z, 5, -1, 5], shows=["SD MUST BE"], kind="invalid"),
    Case("SD tiny", [X, 5, "1ᴇ⁻90", 5], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("percent 0", [P, 5, 1, 0], shows=["% MUST BE"], kind="invalid"),
    Case("percent 100", [P, 5, 1, 100], shows=["% MUST BE"], kind="invalid"),
    Case("percent almost 0", [P, 5, 1, "1ᴇ⁻99"], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("complex", [X, "𝑖", 1, 3], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("huge", [X, "1ᴇ90", 1, 3], shows=["USE REAL NUMBERS"], kind="invalid"),
    Case("run again", [X, 0, 1, 2, "AGAIN", X, 0, 2, 2, "MAIN MENU"], {"Z=": [2, 1]}),
]
