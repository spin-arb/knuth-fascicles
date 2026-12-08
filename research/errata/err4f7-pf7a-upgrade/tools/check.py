#!/usr/bin/env python3
"""Re-read every verdict row against the vendored TeX and the inventory.

Checks: the vendored file matches its registry digest; the verdicts cover exactly the 47 rows that
were provisional before this investigation (listed in data/verdicts.tsv); each verdict's id is an
entry whose head page equals the inventory row's page; for rules a, b and anchor the draft folio
read equals the printed page (pf7a and printed v4f7 share pagination, err4f7-resolution); the
inventory row now carries the verdict's standing. Run from the repository root.
"""
import csv
import glob
import hashlib
import sys

sys.path.insert(0, "research/errata/err4f7-resolution/tools")
import entries  # noqa: E402

SRC = "sources/knuth/errata/err4f7.textxt"
pin = [r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t") if r and r[0] == "err4f7.textxt"][0]
assert hashlib.sha256(open(SRC, "rb").read()).hexdigest() in pin, "vendored digest changed"
ents = entries.entries(SRC)
inv = {}
for p in glob.glob("inventory/errata/err4f7.textxt/*.tsv"):
    for r in csv.DictReader(open(p), delimiter="\t"):
        inv[r["id"]] = r
bad = 0
ver = list(csv.DictReader(open("research/errata/err4f7-pf7a-upgrade/data/verdicts.tsv"), delimiter="\t"))
assert len({v["id"] for v in ver}) == len(ver) == 47
for v in ver:
    o = int(v["id"].split(":")[1])
    e = ents[o - 1]
    r = inv[v["id"]]
    if r["page"] != e["page"] or r["standing"] != v["standing"]:
        bad += 1
        print("MISMATCH", v["id"], e["page"], r["page"], r["standing"], v["standing"])
    if v["rule"] in ("a", "b", "anchor"):
        first = v["draft_folio"].split("-")[0]
        if v["draft"] != "pf7a" or first != e["page"]:
            bad += 1
            print("FOLIO", v["id"], e["page"], v["draft"], v["draft_folio"])
    elif v["standing"] != "provisional":
        bad += 1
        print("RULE", v["id"])
n = sum(r["standing"] == "observed" for r in inv.values())
print("verdicts", len(ver), "observed", sum(v["standing"] == "observed" for v in ver),
      "inventory observed", n, "of", len(inv), "problems", bad)
sys.exit(1 if bad else 0)
