#!/usr/bin/env python3
"""Apply verdict files to the all4a-pre inventory rows: standing, and unit/item where named.

Usage: apply.py INVENTORY_DIR VERDICTS [VERDICTS ...]   (idempotent; changes nothing else)
"""
import csv, glob, sys

ver = {}
for vf in sys.argv[2:]:
    for r in csv.DictReader(open(vf), delimiter="\t", quoting=csv.QUOTE_NONE):
        assert r["id"] not in ver, r["id"]
        ver[r["id"]] = r
seen = set()
for path in sorted(glob.glob(sys.argv[1].rstrip("/") + "/*.tsv")):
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
    with open(path, "w", newline="") as f:
        f.write("\t".join(cols) + "\n")
        for r in rows:
            f.write("\t".join(r[c] for c in cols) + "\n")
missing = set(ver) - seen
assert not missing, missing
print("applied", len(seen))
