#!/usr/bin/env python3
"""Build inventory/errata/err4f1.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err4f1.textxt via entries.py; located and interpreted fields (unit, item,
nature, concepts, incorporated, summary) from research/errata/err4f1/data/annotations.tsv.
Ordinals 1-4 are Knuth's worked examples on page 0.666 and get no row. Rows are split by
printed page zone; standing comes from the annotation (location observed or provisional). Checks: the vendored file's SHA-256 against sources/registry.tsv, every
non-example ordinal annotated exactly once, every concept id an existing record.
Usage: build_rows.py
"""
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err4f1.textxt"
OUT = "inventory/errata/err4f1.textxt"
ANN = "research/errata/err4f1/data/annotations.tsv"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ZONES = [("i-69", lambda p: not p.isdigit() or int(p) <= 69),
         ("70-148", lambda p: 70 <= int(p) <= 148),
         ("149-186", lambda p: 149 <= int(p) <= 186),
         ("187-244", lambda p: int(p) >= 187)]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert digest == reg["err4f1.textxt"][6], "vendored file differs from its pin"
    ann = {}
    for r in csv.DictReader(open(ANN), delimiter="\t"):
        assert r["ord"] not in ann, r["ord"]
        ann[int(r["ord"])] = r
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    E = entries(SRC)
    for n, e in enumerate(E, 1):
        if e["page"] == "666":
            assert n <= 4
            continue
        a = ann.pop(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        key = e["key"].split(" ", 1)[1]
        page = e["page"].rstrip(",")
        row = {"id": "err4f1.textxt:%d" % n, "printed_key": key, "kind": e["kind"],
               "date": e["date"], "work": ("v4f0" if e["work"] == "4f0" else "v4f1"), "page": ("back cover" if page.startswith("{") else page), "location": e["loc"],
               "unit": a["unit"], "item": a["item"], "nature": a["nature"],
               "concepts": a["concepts"], "incorporated": a["incorporated"],
               "standing": a["standing"],
               "summary": a["summary"]}
        for z, f in ZONES:
            if f(page):
                out[z].append(row)
                break
    assert not ann, sorted(ann)
    os.makedirs(OUT, exist_ok=True)
    for z, rows in out.items():
        with open(os.path.join(OUT, "p%s.tsv" % z), "w") as fh:
            fh.write("\t".join(HEADER) + "\n")
            for r in rows:
                assert not any(c in r[h] for h in HEADER for c in "\t\n"), r["id"]
                fh.write("\t".join(r[h] for h in HEADER) + "\n")
        print(z, len(rows))


if __name__ == "__main__":
    main()
