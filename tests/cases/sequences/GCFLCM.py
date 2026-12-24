"""GCF & LCM. Expected values were worked out by hand from prime factors."""
from ti.harness import Case

BAD = ["USE WHOLE", "NUMBERS FROM"]

CASES = [
    Case("two numbers", [2, 12, 18], {"GCF=": "6", "LCM=": "36"}, hides=["NO COMMON"]),
    Case("three numbers", [3, 24, 36, 60], {"GCF=": "12", "LCM=": "360"}),
    Case("no common factor", [2, 8, 15], {"GCF=": "1", "LCM=": "120"}, ["NO COMMON FACTOR"]),
    Case("one divides the other", [2, 7, 91], {"GCF=": "7", "LCM=": "91"}),
    Case("common only in pairs", [3, 6, 10, 15], {"GCF=": "1", "LCM=": "30"}),
    Case("nine numbers", [9, 1, 2, 3, 4, 5, 6, 7, 8, 9], {"GCF=": "1", "LCM=": "2520"}),
    Case("equal numbers", [2, 13, 13], {"GCF=": "13", "LCM=": "13"}, kind="edge"),
    Case("LCM of 12 digits in full", [2, 999999, 1000000], {"GCF=": "1", "LCM=": "999999000000"}, kind="edge"),
    Case("largest input", [2, 999999999999, 999999999999], {"GCF=": "999999999999", "LCM=": "999999999999"},
         kind="edge"),
    Case("LCM too large", [3, 999999999999, 999999999998, 4], {"GCF=": "1"}, ["THE LCM HAS MORE"], ["LCM="],
         kind="edge"),
    Case("bad count", [1, "AGAIN", 10, "AGAIN", 2.5, "AGAIN", "𝑖"], shows=["ENTER A WHOLE"], kind="invalid"),
    Case("zero refused", [2, 0, "AGAIN", 2, 4, 0], shows=BAD, hides=["GCF="], kind="invalid"),
    Case("negative and decimal refused", [2, -4, "AGAIN", 2, 4.5], shows=BAD, hides=["GCF="], kind="invalid"),
    Case("too large refused", [2, 1000000000000, "AGAIN", 2, "9ᴇ99"], shows=BAD, hides=["GCF="], kind="invalid"),
    Case("complex refused", [2, "1+𝑖"], shows=BAD, hides=["GCF="], kind="invalid"),
    Case("run again, then main menu", [2, 4, 6, "AGAIN", 2, 9, 6, "MAIN MENU"], {"GCF=": ["2", "3"],
         "LCM=": ["12", "18"]}),
]
