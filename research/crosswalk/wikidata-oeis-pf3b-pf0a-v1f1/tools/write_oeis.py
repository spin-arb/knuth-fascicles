#!/usr/bin/env python3
"""Append the OEIS facets of data/oeis-placements.tsv to the concept records.

Usage: write_oeis.py REPO_ROOT data/oeis-placements.tsv data/oeis-20261208.json data/oeis-compare.txt
Writes only rows that tools/compare_oeis.py reported OK in data/oeis-compare.txt. Idempotent.
"""
import csv
import json
import re
import sys
import tomllib

PIN = "research/crosswalk/wikidata-oeis-pf3b-pf0a-v1f1/data/oeis-20261208.json"


def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def main(root, ppath, opath, cpath):
    o = json.load(open(opath))
    hits = {h["A"]: h for q in o["queries"] for h in q["hits"]}
    ok = {tuple(l.split()[1:3]) for l in open(cpath) if l.startswith("OK")}
    added = 0
    for r in csv.DictReader(open(ppath), delimiter="\t"):
        if (r["concept"], r["A"]) not in ok:
            print("NOT CHECKED", r["concept"], r["A"], file=sys.stderr)
            continue
        path = f"{root}/inventory/concepts/{r['concept']}.toml"
        text = open(path).read()
        rec = tomllib.loads(text)
        if ("oeis", r["A"]) in {(f["scheme"], f["code"]) for f in rec.get("facets", [])}:
            continue
        h = hits[r["A"]]
        line = [l for l in open(cpath) if l.startswith("OK") and l.split()[1:3] == [r["concept"], r["A"]]][0].split()
        basis = ("terms compared by tools/compare_oeis.py against the values stated in the record" if r["source"] == "record"
                 else "terms compared by tools/compare_oeis.py against tools/terms.py's computation from the record's own definition")
        ev = (f"OEIS {r['A']} '{h['name']}' (revision {h['revision']}, fetched {o['fetched']}, {PIN}); "
              f"{basis}, {line[3]} {line[4]} terms agree; match strength is a classification judgement: {r['note']}")
        new = f'  {{ scheme = "oeis", code = "{r["A"]}", match = "{r["match"]}", standing = "provisional", evidence = "{esc(ev)}" }}'
        m = re.search(r"^facets = \[(.*?)^\]", text, re.S | re.M)
        body = m.group(1).rstrip()
        sep = "," if body.strip() and not body.endswith(",") else ""
        text = text[:m.start()] + "facets = [" + body + sep + "\n" + new + "\n]" + text[m.end():]
        tomllib.loads(text)
        open(path, "w").write(text)
        added += 1
    print("oeis facets added", added, file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
