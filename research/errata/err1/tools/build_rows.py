#!/usr/bin/env python3
"""Build inventory/errata/err1.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err1.textxt via entries.py; located and interpreted fields from
research/errata/err1/data/annotations.tsv. Ordinals 1-4 are Knuth's worked examples on page
0.666 and get no row. Standing: basis A (anchored by the index sheet, the entry's own words or a
paired entry) is observed; basis T (topic and page order) is provisional; unit 'unknown' is
unknown. Checks: vendored file SHA-256 against sources/registry.tsv, each non-example ordinal
annotated once, every concept id an existing record.
Usage: build_rows.py   (from the repository root)
"""
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err1.textxt"
OUT = "inventory/errata/err1.textxt"
ANN = "research/errata/err1/data/annotations.tsv"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ZONES = [("1-185", lambda p: p <= 185), ("186-462", lambda p: 186 <= p <= 462),
         ("465-616", lambda p: 465 <= p <= 616), ("623-630", lambda p: p >= 617)]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
INC = "later v1 printings (file note: most already made)"


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    assert hashlib.sha256(open(SRC, "rb").read()).hexdigest() == reg["err1.textxt"][6]
    ann = {}
    for r in csv.DictReader(open(ANN), delimiter="\t"):
        assert r["ord"] not in ann, r["ord"]
        ann[int(r["ord"])] = r
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    for n, e in enumerate(entries(SRC), 1):
        if e["page"] == "666":
            assert n <= 4
            continue
        a = ann.pop(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        assert a["basis"] in ("A", "T"), n
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        standing = "unknown" if a["unit"] == "unknown" else ("observed" if a["basis"] == "A" else "provisional")
        page = e["page"].rstrip(",")
        row = {"id": "err1.textxt:%d" % n, "printed_key": e["key"].split(" ", 1)[1],
               "kind": e["kind"], "date": e["date"], "work": "v1", "page": page,
               "location": e["loc"], "unit": a["unit"], "item": a["item"],
               "nature": a["nature"], "concepts": a["concepts"], "incorporated": INC,
               "standing": standing, "summary": a["summary"]}
        for z, f in ZONES:
            if f(int(page)):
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
