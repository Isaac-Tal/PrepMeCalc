"""Divisors Calculator. Expected lists come from testing every whole number, not from prime factors."""
from ti.harness import Case

BAD = ["NUMBER FROM 1 TO", "99999999"]


def divisors(n):
    small = [d for d in range(1, int(n ** 0.5) + 1) if n % d == 0]
    return sorted({*small, *(n // d for d in small)})


def check(name, n, kind="normal", shows=(), hides=()):
    found = divisors(n)
    return Case(name, [n], {"HOW MANY=": len(found), "SUM=": sum(found), "SUM WITHOUT N=": sum(found) - n,
                "(ARROWS SCROLL)": [found]}, list(shows), list(hides), kind)


CASES = [
    Case("12", [12], {"HOW MANY=": 6, "SUM=": 28, "SUM WITHOUT N=": 16, "(ARROWS SCROLL)": [[1, 2, 3, 4, 6, 12]]},
         hides=["IS PRIME"]),
    check("360", 360),
    check("prime", 97, shows=["N IS PRIME"]),
    check("perfect number", 496),
    check("square", 3600),
    check("two larger primes", 101 * 103),
    Case("1", [1], {"HOW MANY=": 1, "SUM=": 1, "SUM WITHOUT N=": 0, "(ARROWS SCROLL)": [[1]]}, kind="edge",
         hides=["IS PRIME"]),
    check("2", 2, "edge", ["N IS PRIME"]),
    check("most divisors possible", 73513440, "edge"),
    check("largest prime allowed", 99999989, "edge", ["N IS PRIME"]),
    check("square of a large prime", 9973 ** 2, "edge"),
    check("largest input", 99999999, "edge"),
    Case("0 and negatives refused", [0, "AGAIN", -6], shows=BAD, hides=["SUM"], kind="invalid"),
    Case("decimals refused", [2.5, "AGAIN", 0.9999999999999], shows=BAD, hides=["SUM"], kind="invalid"),
    Case("too large refused", [100000000, "AGAIN", "1ᴇ99"], shows=BAD, hides=["SUM"], kind="invalid"),
    Case("complex refused", ["2𝑖"], shows=BAD, hides=["SUM"], kind="invalid"),
    Case("run again, then main menu", [6, "AGAIN", 7, "MAIN MENU"], {"SUM=": [12, 8]}),
]
