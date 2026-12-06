#!/usr/bin/env python3
"""Build inventory/errata/err4f3.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err4f3.textxt via entries.py; located and interpreted fields (unit, item,
nature, concepts, incorporated, standing, summary) from research/errata/err4f3/data/annotations.txt
(ord|item|nature|concepts|summary[|incorporated[|standing]]; unit = first two item parts, or the prefix of a page-form item written <unit>@v4f3:pN[:lK]).
Ordinals 1-4 are Knuth's worked examples on page 0.666 and get no row. Checks: the vendored
file's SHA-256 against sources/registry.tsv, every non-example ordinal annotated exactly once,
every concept id an existing record, every page-form item agrees with the head's page.
Usage: build_rows.py   (from the repository root)
"""
import csv
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err4f3.textxt"
OUT = "inventory/errata/err4f3.textxt"
ANN = "research/errata/err4f3/data/annotations.txt"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ROMAN = {"i": -4, "ii": -3, "iii": -2, "iv": -1}


def pnum(p):
    return ROMAN.get(p, None) if not p.isdigit() else int(p)


ZONES = [("ii-35", lambda n: n <= 35), ("36-86", lambda n: 36 <= n <= 86),
         ("87-109", lambda n: 87 <= n <= 109), ("110-143", lambda n: 110 <= n <= 143),
         ("144", lambda n: n >= 144)]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert digest == reg["err4f3.textxt"][6], "vendored file differs from its pin"
    ann = {}
    for line in open(ANN):
        if line.startswith("#") or not line.strip():
            continue
        f = line.rstrip("\n").split("|")
        assert 5 <= len(f) <= 7, line
        o = int(f[0])
        assert o not in ann, o
        ann[o] = f
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    for n, e in enumerate(entries(SRC), 1):
        if e["page"] == "666":
            assert n <= 4
            continue
        f = ann.pop(n)
        item, nature, cons, summ = f[1], f[2], f[3], f[4]
        inc = f[5] if len(f) > 5 and f[5] else "v4a 1st printing (file note)"
        standing = f[6] if len(f) > 6 else "observed"
        assert nature in NATURES, (n, nature)
        for c in cons.split(","):
            assert c == "none" or c in concepts, (n, c)
        if "@" in item:  # page-form item: <unit>@v4f3:pN[:lK]
            unit_id, item = item.split("@", 1)
            unit = "v4f3:" + unit_id
        else:
            unit = ":".join(item.split(":")[:2])
        assert item.startswith("v4f3:"), (n, item)
        page = e["page"].rstrip(",")
        m = re.match(r"v4f3:p(\d+|ii|iv)(:|$)", item)
        if m:
            assert m.group(1) == page, (n, item, page)
        row = {"id": "err4f3.textxt:%d" % n, "printed_key": e["key"].split(" ", 1)[1],
               "kind": e["kind"], "date": e["date"], "work": "v4f3", "page": page,
               "location": e["loc"], "unit": unit, "item": item, "nature": nature,
               "concepts": cons, "incorporated": inc, "standing": standing, "summary": summ}
        pn = pnum(page)
        for z, fn in ZONES:
            if fn(pn):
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
