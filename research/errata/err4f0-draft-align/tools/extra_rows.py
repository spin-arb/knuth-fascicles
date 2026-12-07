#!/usr/bin/env python3
"""Repair and complete errata_align.py rows for err4f0 (two locator forms its regexes miss).

1. A head "new solution to exercise N" locates an answer, not an exercise: the row's candidates
   are replaced by the drafts' answer-N pages (locator 'answer').
2. A head naming "Algorithm X" without a step is added as locator 'algorithm', candidates the
   drafts' algorithm-head pages.
Reads only heads (locators). Usage: extra_rows.py RAW_TSV HEADS_TSV ERRATA_FILE WORK=ITEMS.json ...
"""
import csv
import json
import re
import sys


def main(raw, heads, efile, *specs):
    S = {w: json.load(open(p)) for w, p in (s.split("=", 1) for s in specs)}
    rows = list(csv.DictReader(open(raw), delimiter="\t"))
    out = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    cols = ["id", "printed_key", "page", "locator", "number", "candidates", "offsets"]
    out.writerow(cols)

    def emit(r, kind, n, cands):
        r = dict(r, locator=kind, number=n, candidates=";".join("%s:p%s" % c for c in cands))
        r["offsets"] = ",".join(str(x) for x in sorted({int(r["page"]) - int(p) for _, p in cands}))
        return r

    have = {r["id"] for r in rows}
    for r in rows:
        m = re.search(r"solution to exercise (\d+)", r["printed_key"])
        if m:
            n = m.group(1)
            r = emit(r, "answer", n, [(w, d["answers"]["all"]["first_page"][n]) for w, d in S.items()
                                      if n in d["answers"]["all"]["first_page"]])
        out.writerow([r[c] for c in cols])
    for line in open(heads):
        f = line.rstrip("\n").split("\t")
        if f[1] != efile or f[0] in have or f[11] == "example" or not f[8].isdigit():
            continue
        m = re.search(r"Algorithm ([A-Z])\b", f[3])
        if m:
            cands = [(w, a["page"]) for w, d in S.items() for a in d["algorithm_heads"] if a["letter"] == m.group(1)]
            r = emit({"id": f[0], "printed_key": f[3], "page": f[8]}, "algorithm", m.group(1), cands)
            out.writerow([r[c] for c in cols])


if __name__ == "__main__":
    main(*sys.argv[1:])
