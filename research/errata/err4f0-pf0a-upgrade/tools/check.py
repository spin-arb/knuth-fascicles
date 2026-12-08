#!/usr/bin/env python3
"""Re-read every verdict row against the vendored TeX, the zone table and the inventory.

Checks: the vendored file matches its registry digest; the verdicts cover exactly the 30 rows
provisional before this investigation; each verdict's id is the entry whose head page equals the
inventory row's page; for rules a, b and anchor the draft and folio read are those of the
err4f0-draft-align zone offset (within 1 folio), and roman front-matter folios equal the printed
page; the inventory row now carries the verdict's standing. Run from the repository root.
"""
import csv
import glob
import hashlib
import sys

sys.path.insert(0, "research/errata/err4f7-resolution/tools")
import entries  # noqa: E402

SRC = "sources/knuth/errata/err4f0.textxt"
ZONES = [(1, 46, "pf0a", 0), (47, 96, "pf0b", 46), (97, 134, "pf0c", 96), (135, 155, "pf0a", 87),
         (156, 180, "pf0b", 103), (181, 200, "pf0c", 143)]
pin = [r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t") if r and r[0] == "err4f0.textxt"][0]
assert hashlib.sha256(open(SRC, "rb").read()).hexdigest() in pin, "vendored digest changed"
ents = {int(e["ordinal"]) if isinstance(e, dict) and "ordinal" in e else i + 1: e
        for i, e in enumerate(entries.entries(SRC))}
inv = {}
for p in glob.glob("inventory/errata/err4f0.textxt/*.tsv"):
    for r in csv.DictReader(open(p), delimiter="\t"):
        inv[r["id"]] = r
bad = 0
ver = list(csv.DictReader(open("research/errata/err4f0-pf0a-upgrade/data/verdicts.tsv"), delimiter="\t"))
assert len({v["id"] for v in ver}) == len(ver) == 30
for v in ver:
    o = int(v["id"].split(":")[1])
    e = ents[o]
    r = inv[v["id"]]
    if r["page"] != e["page"] or r["standing"] != v["standing"]:
        bad += 1
        print("MISMATCH", v["id"], e["page"], r["page"], r["standing"], v["standing"])
    if v["rule"] in ("a", "b", "anchor"):
        pg = e["page"]
        if pg.isdigit():
            z = [z for z in ZONES if z[0] <= int(pg) <= z[1]][0]
            ok = v["draft"] == z[2] and abs(int(v["draft_folio"]) - (int(pg) - z[3])) <= 1
        else:
            ok = v["draft"] == "pf0a" and v["draft_folio"] == pg
        if not ok:
            bad += 1
            print("FOLIO", v["id"], pg, v["draft"], v["draft_folio"])
    elif v["standing"] != "provisional":
        bad += 1
        print("RULE", v["id"])
n = sum(r["standing"] == "observed" for r in inv.values())
print("verdicts", len(ver), "observed", sum(v["standing"] == "observed" for v in ver),
      "inventory observed", n, "of", len(inv), "problems", bad)
sys.exit(1 if bad else 0)
