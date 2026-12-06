#!/usr/bin/env python3
"""Compare pf0b Tables 3-5 rows (p.33) and answer 123 (p.75) with OEIS entries fetched 2026-12-06
(data/oeis/*.json, the OEIS JSON search response, kept verbatim). Identification only: each line
says which printed values equal which terms, with the offset used."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from tables_small import PRINTED
D = os.path.join(os.path.dirname(__file__), "..", "data", "oeis")

def seq(a):
    d = json.load(open(os.path.join(D, a + ".json")))
    r = d[0] if isinstance(d, list) else d["results"][0]
    return [int(v) for v in r["data"].split(",")], r["name"], r.get("offset", "")

checks = [  # (A-number, printed values, OEIS offset start index, what)
    ("A000609", PRINTED[3]["threshold"], 0, "Table 3 threshold, n = 0..6"),
    ("A000370", PRINTED[5]["arbitrary"], 0, "Table 5 arbitrary, n = 0..6"),
    ("A008840", PRINTED[4]["both"][1:], 0, "Table 4 both (monotone self-dual), n = 1..6 against terms 1..6"),
    ("A001532", PRINTED[5]["both"][1:] + [135, 2470], 0, "Table 5 both, n = 1..6, then answer 123's 135 (n = 7) and 2470 (n = 8)"),
    ("A102896", [h // 2 for h in PRINTED[3]["Horn"]], 0, "half of Table 3 Horn, n = 0..6 (Horn = 2 x Moore families)"),
]
for a, vals, start, what in checks:
    s, name, off = seq(a)
    k = next((i for i in range(len(s)) if s[i:i + len(vals)] == vals), None)
    print(f"{'ok  ' if k is not None else 'DIFF'} {a} ({name[:70]}; offset {off}): {what}: "
          + (f"equal to terms {k}..{k + len(vals) - 1} of the data list" if k is not None else f"no match; data {s[:10]}"))
s, _, _ = seq("A000609")
print(f"     A000609 term for n = 9 (threshold functions of 9 variables): {s[9]}")
