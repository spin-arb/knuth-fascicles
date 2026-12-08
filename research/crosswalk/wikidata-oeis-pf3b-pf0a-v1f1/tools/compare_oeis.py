#!/usr/bin/env python3
"""Compare each OEIS placement's entry terms with the terms computed by tools/terms.py (source
'terms') or the values stated in the record (source 'record'). Usage: compare_oeis.py data/oeis-placements.tsv
data/terms.tsv data/oeis-20261208.json   (exits 1 on any disagreement)"""
import csv
import json
import sys

RECORD = {"sum-product-equation": [2, 3, 4, 6, 24, 114, 174, 444]}


def main(ppath, tpath, opath):
    terms = {}
    for l in open(tpath):
        if not l.startswith("#"):
            c, _, off, t = l.rstrip("\n").split("\t")
            terms[c] = (int(off), [int(x) for x in t.split(",")])
    hits = {h["A"]: h for q in json.load(open(opath))["queries"] for h in q["hits"]}
    bad = 0
    for r in csv.DictReader(open(ppath), delimiter="\t"):
        h = hits[r["A"]]
        data = h["data"].split(",")
        data = [int(x) for x in (data[:-1] if len(h["data"]) >= 200 else data)]  # the pin keeps 200 chars
        off = int(h["offset"].split(",")[0])
        if r["source"] == "record":
            mine, moff = RECORD[r["concept"]], off
        else:
            moff, mine = terms[r["concept"]]
        # align on index n: OEIS a(off + i) = data[i]; mine b(moff + j) = mine[j]
        lo, hi = max(off, moff), min(off + len(data), moff + len(mine))
        a = data[lo - off:hi - off]
        b = mine[lo - moff:hi - moff]
        ok = a == b and len(a) >= 8
        bad += not ok
        print("OK " if ok else "BAD", r["concept"], r["A"], f"n={lo}..{hi - 1}", f"{len(a)} terms compared")
    print("disagreements:", bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(*sys.argv[1:])
