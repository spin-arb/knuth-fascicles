#!/usr/bin/env python3
"""Append the OEIS facets of data/oeis-placements.tsv (relatedMatch, provisional) to the concept records.

Usage: write_oeis.py REPO_ROOT data/oeis-placements.tsv data/oeis-ids-20261208.json
Run after oeis_compare.py passes. Idempotent: an (oeis, A-number) facet already present is not added.
"""
import csv
import json
import re
import sys
import tomllib

PIN = "research/crosswalk/wikidata-oeis-7-1-boolean/data/oeis-ids-20261208.json"


def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def main(root, ppath, jpath):
    J = json.load(open(jpath))
    ent = {h["A"]: h for q in J["queries"] for h in q["hits"]}
    added = 0
    for r in csv.DictReader(open(ppath), delimiter="\t"):
        path = f"{root}/inventory/concepts/{r['concept']}.toml"
        text = open(path).read()
        rec = tomllib.loads(text)
        if ("oeis", r["A"]) in {(f["scheme"], f["code"]) for f in rec.get("facets", [])}:
            continue
        h = ent[r["A"]]
        ev = (f"entry name '{h['name']}' (offset {h['offset']}) read in the OEIS JSON fetched {J['fetched']} ({PIN}); "
              f"terms compared mechanically by tools/oeis_compare.py (data/oeis-compare-output.txt): {r['note']}; "
              f"match strength is a classification judgement")
        line = (f'  {{ scheme = "oeis", code = "{r["A"]}", match = "relatedMatch", standing = "provisional", '
                f'evidence = "{esc(ev)}" }}')
        m = re.search(r"^facets = \[(.*?)^\]", text, re.S | re.M)
        body = m.group(1).rstrip()
        sep = "," if body.strip() and not body.endswith(",") else ""
        text = text[:m.start()] + "facets = [" + body + sep + "\n" + line + "\n]" + text[m.end():]
        tomllib.loads(text)
        open(path, "w").write(text)
        added += 1
    print("oeis facets added", added, file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:])
