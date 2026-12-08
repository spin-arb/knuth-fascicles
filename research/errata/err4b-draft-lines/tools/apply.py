#!/usr/bin/env python3
"""Apply data/verdicts.tsv to inventory/errata/err4b.textxt/*.tsv: item and standing only.

Each verdict row names item_before/item_after and standing_before/standing_after; a row whose
current values equal neither the before nor the after values stops the run (no silent overwrite).
Idempotent. Usage (repository root): apply.py VERDICTS.tsv INVENTORY_DIR
"""
import csv
import glob
import os
import sys


def main():
    vpath, inv = sys.argv[1], sys.argv[2]
    V = {r["id"]: r for r in csv.DictReader(open(vpath), delimiter="\t")}
    seen = set()
    for f in sorted(glob.glob(os.path.join(inv, "*.tsv"))):
        rows = list(csv.DictReader(open(f), delimiter="\t"))
        header = list(rows[0].keys()) if rows else []
        changed = 0
        for r in rows:
            v = V.get(r["id"])
            if not v:
                continue
            seen.add(r["id"])
            for col in ("item", "standing"):
                before, after = v[col + "_before"], v[col + "_after"]
                if r[col] not in (before, after):
                    sys.exit("%s: %s is %r, expected %r or %r" % (r["id"], col, r[col], before, after))
                if r[col] != after:
                    r[col] = after
                    changed += 1
        if changed:
            with open(f, "w", newline="") as out:
                w = csv.DictWriter(out, fieldnames=header, delimiter="\t", lineterminator="\n")
                w.writeheader()
                w.writerows(rows)
        print("%s: %d field(s) changed" % (f, changed))
    missing = set(V) - seen
    if missing:
        sys.exit("verdict rows not in the inventory: %s" % sorted(missing))


if __name__ == "__main__":
    main()
