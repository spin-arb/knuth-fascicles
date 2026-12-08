#!/usr/bin/env python3
"""Re-read every verdict row against the vendored TeX and the inventory.

Checks: the vendored file matches its registry digest; each verdict id is an entry whose head
page maps into the draft zone named (pages-zones offsets) or is front/new material; the inventory
row now carries the verdict's standing. Run from the repository root.
"""
import csv
import glob
import hashlib
import sys

sys.path.insert(0, "research/errata/err4f5-resolution/tools")
import entries  # noqa: E402

SRC = "sources/knuth/errata/err4f5.textxt"
pin = [r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t") if r and r[0] == "err4f5.textxt"][0]
assert hashlib.sha256(open(SRC, "rb").read()).hexdigest() in pin, "vendored digest changed"
ents = entries.entries(SRC)
zones = list(csv.DictReader(open("research/inventory/v4f5-printed-units/data/page-zones.tsv"), delimiter="\t"))
inv = {}
for p in glob.glob("inventory/errata/err4f5.textxt/*.tsv"):
    for r in csv.DictReader(open(p), delimiter="\t"):
        inv[r["id"]] = r
bad = 0
ver = list(csv.DictReader(open("research/errata/err4f5-pf5-upgrade/data/verdicts.tsv"), delimiter="\t"))
for v in ver:
    o = int(v["id"].split(":")[1])
    e = ents[o - 1]
    r = inv[v["id"]]
    if r["page"] != e["page"] or r["standing"] != v["standing"]:
        bad += 1
        print("MISMATCH", v["id"], e["page"], r["page"], r["standing"], v["standing"])
    if v["rule"] in ("a", "b"):
        pg = int(e["page"])
        z = [z for z in zones if int(z["printed_pages"].split("-")[0]) <= pg <= int(z["printed_pages"].split("-")[1])]
        folios = [int(x) for x in v["draft_folio"].split("-")]
        mapped = pg - int(z[0]["offset"])
        if z[0]["draft"] != v["draft"] or min(abs(f - mapped) for f in folios) > 1:
            bad += 1
            print("ZONE", v["id"], pg, z[0]["draft"], mapped, v["draft"], v["draft_folio"])
print("verdicts", len(ver), "observed", sum(v["standing"] == "observed" for v in ver), "problems", bad)
sys.exit(1 if bad else 0)
