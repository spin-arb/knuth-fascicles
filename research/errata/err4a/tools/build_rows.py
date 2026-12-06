#!/usr/bin/env python3
"""Build inventory/errata/err4a.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err4a.textxt via entries.py (shared with err4f2); located and interpreted
fields from data/annotations.psv (ord|unit|item|standing|nature|concepts|summary). Ordinals 1-4
are Knuth's worked examples on page 0.666 and get no row. Checks: the vendored file's SHA-256
against sources/registry.tsv, every non-example ordinal annotated exactly once, every concept id
an existing record. Usage: build_rows.py   (from the repository root)
"""
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err4a.textxt"
OUT = "inventory/errata/err4a.textxt"
ANN = "research/errata/err4a/data/annotations.psv"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ROMAN = "ivxlcdm"
ZONES = [("v-280", lambda p: p[0] in ROMAN or int(p) <= 280),
         ("281-513", lambda p: 281 <= int(p) <= 513),
         ("514-817", lambda p: 514 <= int(p) <= 817),
         ("818-834", lambda p: int(p) >= 818)]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
INCORPORATED = "unknown (file note: most corrections already made in recent printings)"


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert digest == reg["err4a.textxt"][6], "vendored file differs from its pin"
    ann = {}
    for line in open(ANN, encoding="utf-8"):
        f = line.rstrip("\n").split("|")
        assert len(f) == 7, line
        assert int(f[0]) not in ann, f[0]
        ann[int(f[0])] = dict(zip("ord unit item standing nature concepts summary".split(), f))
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
        key = e["key"].split(" ", 1)[1]
        page = e["page"].rstrip(",")
        row = {"id": "err4a.textxt:%d" % n, "printed_key": key, "kind": e["kind"],
               "date": e["date"], "work": "v4a", "page": page, "location": e["loc"],
               "unit": a["unit"], "item": a["item"], "nature": a["nature"],
               "concepts": a["concepts"], "incorporated": INCORPORATED,
               "standing": a["standing"], "summary": a["summary"]}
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
