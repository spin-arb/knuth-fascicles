#!/usr/bin/env python3
"""Apply data/verdicts.tsv to the err4a inventory rows: standing, and unit/item/summary where named.

Usage: apply.py VERDICTS INVENTORY_DIR   (idempotent; changes nothing else)
"""
import csv
import glob
import sys

SUMMARY = {
    "err4a.textxt:49": "The first answer 3 (the answer to exercise 3 of the Notes on the Exercises, the 3-sphere "
    "statement) is replaced by a new set of references: Poincare 1904, Bing 1958 and Perelman 2002 (arXiv).",
}
ver = {r["id"]: r for r in csv.DictReader(open(sys.argv[1]), delimiter="\t")}
seen = set()
for path in sorted(glob.glob(sys.argv[2].rstrip("/") + "/*.tsv")):
    with open(path, newline="") as f:
        rd = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        cols, rows = rd.fieldnames, list(rd)
    for r in rows:
        v = ver.get(r["id"])
        if not v:
            continue
        seen.add(r["id"])
        r["standing"] = v["standing"]
        for part in v["changed"].split(";"):
            if "=" in part:
                k, val = part.split("=", 1)
                r[k] = val
        if r["id"] in SUMMARY:
            r["summary"] = SUMMARY[r["id"]]
    with open(path, "w", newline="") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(r[c] for c in cols) + "\n")
missing = set(ver) - seen
assert not missing, missing
print("applied", len(seen))
