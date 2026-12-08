#!/usr/bin/env python3
"""Re-check data/verdicts.tsv against the vendored err1f1 file and the inventory rows.

Run from the repository root: python3 -I research/errata/err1f1-draft-images/tools/check.py
Asserts the vendored file's digest equals its registry pin, every verdict names an existing
row whose standing equals the verdict, and every `b` verdict's head names a page/line.
"""
import csv, glob, hashlib, re

reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
src = "sources/knuth/errata/err1f1.textxt"
assert hashlib.sha256(open(src, "rb").read()).hexdigest() == reg["err1f1.textxt"][6], "digest"
rows = {}
for p in glob.glob("inventory/errata/err1f1.textxt/*.tsv"):
    for r in csv.DictReader(open(p), delimiter="\t"):
        rows[r["id"]] = r
ver = list(csv.DictReader(open("research/errata/err1f1-draft-images/data/verdicts.tsv"), delimiter="\t"))
for v in ver:
    r = rows[v["id"]]
    assert r["standing"] == v["standing"], v["id"]
    page = re.match(r"1f1\.(\w+)", r["printed_key"]).group(1)
    assert page == v["draft_folio"], (v["id"], page, v["draft_folio"])
    if v["rule"] == "b":
        assert "line" in r["printed_key"], v["id"]
prov = [i for i, r in rows.items() if r["standing"] != "observed"]
print(f"{len(ver)}/{len(ver)} verdicts agree; err1f1 observed {len(rows)-len(prov)} of {len(rows)}; provisional {sorted(prov)}")
