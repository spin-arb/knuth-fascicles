#!/usr/bin/env python3
"""Compare each OEIS placement's record terms with the fetched entry's terms (frozen OEIS rule).

Usage: oeis_compare.py REPO_ROOT data/oeis-placements.tsv data/oeis-ids-20261208.json  (exit 1 on any miss)
A row's terms (the record's values for n = n0, n0+1, ...) must equal the entry's a(n0+shift), ...; the
cue must occur in the record's text; the entry's offset is taken from the fetched JSON.
"""
import csv
import json
import sys
import tomllib


def main(root, ppath, jpath):
    ent = {h["A"]: h for q in json.load(open(jpath))["queries"] for h in q["hits"]}
    bad = 0
    for r in csv.DictReader(open(ppath), delimiter="\t"):
        h = ent[r["A"]]
        off = int(str(h["offset"]).split(",")[0])
        data = [int(x) for x in h["data"].split(",") if x.strip()]
        want = [int(x) for x in r["terms"].split(",")]
        start = int(r["n0"]) + int(r["shift"]) - off
        got = data[start:start + len(want)]
        rec = open(f"{root}/inventory/concepts/{r['concept']}.toml").read()
        ok = got == want and r["cue"] in rec
        bad += not ok
        print(r["concept"], r["A"], "offset", off, "terms", "agree" if got == want else f"DISAGREE {got}",
              "cue", "found" if r["cue"] in rec else "MISSING")
    print("misses:", bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main(*sys.argv[1:])
