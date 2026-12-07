#!/usr/bin/env python3
"""Widen the MPR answer pages that the err4b anchors do not fix to one page.

Answer 51 is wholly on pf5a folio 34 (lines 47-52 of 55; answer 52 opens on line 53, answer 53
on folio 35), and err4b puts its line 3 on 4B p.378: draft folio 34 is carried at +344 there, not
+343. The last +343 anchor before it is answer 18 (folio 29). So answers opening on folios 30-35
carried at a single +343 page are bounded only to [folio+343, folio+344] (research/verify/
v4b-units-second-reader/README.md). Run from the repository root.
"""
import csv
import sys

ITEMS = "research/verify/v4b-units-second-reader/data/draft-items.tsv"
SIDE = "inventory/units/v4b/mpr.exercises.tsv"
NOTE = ("; ans page widened to folio+343..folio+344: answer 51 (draft folio 34) is a +344 anchor "
        "(research/verify/v4b-units-second-reader)")

loc = {int(r["n"]): int(r["folio_first"]) for r in csv.DictReader(open(ITEMS), delimiter="\t")
       if r["draft"] == "pf5a" and r["kind"] == "answer"}
lines = open(SIDE).read().splitlines()
head = lines[0].split("\t")
out, changed = [lines[0]], []
for line in lines[1:]:
    r = dict(zip(head, line.split("\t")))
    n = int(r["n"])
    f = loc.get(n)
    if f is not None and 30 <= f <= 35 and r["answer_page"] == str(f + 343):
        r["answer_page"] = f"{f + 343}-{f + 344}"
        r["evidence"] += NOTE
        changed.append(n)
    out.append("\t".join(r[h] for h in head))
open(SIDE, "w").write("\n".join(out) + "\n")
print(len(changed), changed, file=sys.stderr)
