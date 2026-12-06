#!/usr/bin/env python3
"""Collect bmin.c outputs (files mid<n>.txt, all<n>.txt in DIR) into data/bmin-results.tsv,
comparing with the values printed in pf1b p.46-47. Usage: collect_results.py DIR"""
import os
import sys

PRINTED_ZMIN = [None, 4, 8, 14, 31, 63, 136, 315, 756, 1717, 4026, 9654, 21931]
PRINTED_ZMAX = {8: 6791, 12: 866283}
PRINTED_BASE = {8: (9700, 28678), 12: (648957, 4224195)}
d = sys.argv[1]
rows = ["function\tn\tvariables\tBmin\tBmax\toptimal_orderings\tprinted_Bmin\tprinted_Bmax\tagreement\toptimal_ordering_example\toptimal_profile"]
for mode, label in (("mid", "Z_n middle bit"), ("all", "n x n product base")):
    for n in range(1, 13):
        f = os.path.join(d, f"{mode}{n}.txt")
        if not os.path.exists(f) or not os.path.getsize(f):
            continue
        r = dict(line.split(" ", 1) for line in open(f).read().splitlines() if " " in line)
        if mode == "mid":
            pmin, pmax = PRINTED_ZMIN[n], PRINTED_ZMAX.get(n)
        else:
            pmin, pmax = PRINTED_BASE.get(n, (None, None))
        checks = [(int(r["Bmin"]) == pmin) if pmin else None, (int(r["Bmax"]) == pmax) if pmax else None]
        checks = [c for c in checks if c is not None]
        agree = "-" if not checks else ("agree" if all(checks) else "DISAGREE")
        rows.append("\t".join(map(str, [label, n, 2 * n, r["Bmin"], r["Bmax"], r["optimal_orderings"],
                                         pmin or "-", pmax or "-", agree, r["optimal_ordering"], r["optimal_profile"]])))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "bmin-results.tsv"), "w").write("\n".join(rows) + "\n")
print("\n".join(r.split("\t", 9)[0:1][0] + " | " + " | ".join(r.split("\t")[1:9]) for r in rows))
