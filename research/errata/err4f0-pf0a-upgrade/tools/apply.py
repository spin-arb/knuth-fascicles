#!/usr/bin/env python3
"""Apply data/verdicts.tsv to the err4f0 inventory rows: standing, and summary where named.

Usage: apply.py VERDICTS INVENTORY_DIR   (idempotent; changes nothing else)
"""
import csv
import glob
import sys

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
            key, _, val = part.partition("=")
            if key in ("summary", "concepts") and val:
                r[key] = val
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, cols, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
        w.writeheader()
        w.writerows(rows)
missing = set(ver) - seen
assert not missing, missing
print("applied", len(seen))
