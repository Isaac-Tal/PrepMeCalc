"""Prime Factorization. Expected factorizations were multiplied out by hand or are products of known primes."""
from ti.harness import Case

BAD = ["USE A WHOLE", "NUMBER FROM 2 TO", "9999999999"]

CASES = [
    Case("360", [360], {"N=": 360, "FACTORS:": "2^3*3^2*5"}, hides=["IS PRIME"]),
    Case("84", [84], {"FACTORS:": "2^2*3*7"}),
    Case("prime squared", [49], {"FACTORS:": "7^2"}),
    Case("two primes past the first list", [1009 * 1013], {"FACTORS:": "1009*1013"}),
    Case("prime", [97], shows=["N IS PRIME"], hides=["FACTORS:"]),
    Case("product of 7, 11 and 13", [1001], {"FACTORS:": "7*11*13"}),
    Case("two-digit exponent", [2 ** 33], {"FACTORS:": "2^33"}, kind="edge"),
    Case("smallest input", [2], shows=["N IS PRIME"], kind="edge"),
    Case("ten different primes need two lines", [6469693230], shows=["2*3*5*7*11*13*", "17*19*23*29"], kind="edge"),
    Case("long factors need two lines", [99991 * 99989], shows=["99989*99991"], kind="edge"),
    Case("square of a large prime", [99991 ** 2], {"FACTORS:": "99991^2"}, kind="edge"),
    Case("largest 10-digit prime", [9999999967], shows=["N IS PRIME"], kind="edge"),
    Case("largest input", [9999999999], {"FACTORS:": "3^2*11*41*271*"}, ["9091"], kind="edge"),
    Case("0, 1 and negatives refused", [1, "AGAIN", 0, "AGAIN", -12], shows=BAD, hides=["FACTORS:", "N IS"],
         kind="invalid"),
    Case("decimals refused", [12.5, "AGAIN", 1.9999999999999, "AGAIN", 9999999999.5], shows=BAD, hides=["FACTORS:"],
         kind="invalid"),
    Case("too large refused", [10000000000, "AGAIN", "1ᴇ99"], shows=BAD, hides=["FACTORS:"], kind="invalid"),
    Case("complex refused", ["3+2𝑖"], shows=BAD, kind="invalid"),
    Case("run again, then main menu", [12, "AGAIN", 45, "MAIN MENU"], {"FACTORS:": ["2^2*3", "3^2*5"]}),
]
