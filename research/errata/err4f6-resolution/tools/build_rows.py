#!/usr/bin/env python3
"""Build inventory/errata/err4f6.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err4f6.textxt via entries.py; located and interpreted fields (unit, item,
nature, concepts, incorporated, standing, summary) from data/annotations.tsv. Ordinals 1-4 are
Knuth's worked examples on page 0.666 and get no row; ordinal 5 is the \\bugoverall entry
(page 0, whole fascicle). Rows are split by printed page zone. Checks: the vendored file's
SHA-256 against sources/registry.tsv, every non-example ordinal annotated exactly once, every
nature in the schema vocabulary, every concept id an existing record.
Usage: build_rows.py   (from the repository root)
"""
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err4f6.textxt"
OUT = "inventory/errata/err4f6.textxt"
ANN = "research/errata/err4f6-resolution/data/annotations.tsv"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ZONES = [("i-132", lambda p: not p.isdigit() or int(p) <= 132),     # front matter, text
         ("133-184", lambda p: 133 <= int(p) <= 184),                # exercises
         ("185-240", lambda p: 185 <= int(p) <= 240),                # answers 1-298
         ("241-293", lambda p: int(p) >= 241)]                       # answers 299-526, index
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert digest == reg["err4f6.textxt"][6], "vendored file differs from its pin"
    ann = {}
    for r in csv.DictReader(open(ANN), delimiter="\t", quoting=csv.QUOTE_NONE):
        assert int(r["ord"]) not in ann, r["ord"]
        ann[int(r["ord"])] = r
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    for n, e in enumerate(entries(SRC), 1):
        if e["page"] == "666":
            assert n <= 4
            continue
        a = ann.pop(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        assert a["standing"] in ("observed", "provisional"), n
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        page = e["page"].rstrip(",")
        row = {"id": "err4f6.textxt:%d" % n, "printed_key": e["key"].split(" ", 1)[1],
               "kind": e["kind"], "date": e["date"], "work": "v4f6", "page": page,
               "location": e["loc"], "unit": a["unit"], "item": a["item"],
               "nature": a["nature"], "concepts": a["concepts"],
               "incorporated": a["incorporated"], "standing": a["standing"],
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
