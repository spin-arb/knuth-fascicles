#!/usr/bin/env python3
"""Build inventory/errata/err4f0.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err4f0.textxt via entries.py; located and interpreted fields (unit, item,
nature, concepts, incorporated, summary) from research/errata/err4f0/data/annotations.psv
(pipe-separated: ord|unit|item|nature|concepts|incorporated|summary|unrecorded_targets).
Ordinals 1-4 are Knuth's worked examples on page 0.666 and get no row. Rows are split by
printed page zone. Checks: the vendored file's SHA-256 against sources/registry.tsv, every
non-example ordinal annotated exactly once, every concept id an existing record.
Usage: build_rows.py   (run from the repository root)
"""
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err4f0.textxt"
OUT = "inventory/errata/err4f0.textxt"
ANN = "research/errata/err4f0/data/annotations.psv"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]


def num(p):
    return int(p) if p.isdigit() else None


ZONES = [("front-46", lambda p: num(p) is None or num(p) <= 46),
         ("47-96", lambda p: 47 <= num(p) <= 96),
         ("97-134", lambda p: 97 <= num(p) <= 134),
         ("135-200", lambda p: 135 <= num(p) <= 200),
         ("201-index", lambda p: num(p) >= 201)]
# Rows whose unit rests on an inference beyond the head line and the draft page alignment:
# the chapter-introduction unit has no pinned draft, so its pages are inferred by exclusion
# (pages before 7.1.1's first page 47, and the answers before 7.1.1's first answer page 154);
# the front-matter section holding pages ix-x is not identified; page 102 lies in the zone
# 7.1.2 text inferred from the draft offset.
PROVISIONAL = set(range(13, 31)) | set(range(55, 63)) | {10, 11, 12, 47}
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert digest == reg["err4f0.textxt"][6], "vendored file differs from its pin"
    ann = {}
    for r in csv.DictReader(open(ANN), delimiter="|", fieldnames=[
            "ord", "unit", "item", "nature", "concepts", "incorporated", "summary",
            "unrecorded_targets"]):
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
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        key = e["key"].split(" ", 1)[1]
        page = e["page"].rstrip(",")
        if page.startswith("{"):
            page = "cover"
        row = {"id": "err4f0.textxt:%d" % n, "printed_key": key, "kind": e["kind"],
               "date": e["date"], "work": "v4f0", "page": page, "location": e["loc"],
               "unit": a["unit"], "item": a["item"], "nature": a["nature"],
               "concepts": a["concepts"], "incorporated": a["incorporated"],
               "standing": "provisional" if n in PROVISIONAL else "observed",
               "summary": a["summary"]}
        for z, f in ZONES:
            if f(page):
                out[z].append(row)
                break
        else:
            raise SystemExit("no zone for %s" % row["id"])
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
