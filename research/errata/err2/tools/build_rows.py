#!/usr/bin/env python3
"""Build inventory/errata/err2.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err2.textxt via entries.py; located and interpreted fields from
research/errata/err2/data/annotations.psv ('|'-separated; no field may contain '|').
Ordinals 1-4 are Knuth's worked examples on page 0.666 and get no row. Checks: the vendored
file's SHA-256 against sources/registry.tsv; every non-example ordinal annotated exactly once;
natures from the schema vocabulary; concept ids existing records; every 'observed' unit falls in
the index core of that unit (min..max printed page of its algorithms/theorems in the pinned
Volume 2 index sheet) unless its basis says the head names the item.
Usage: build_rows.py
"""
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err2.textxt"
OUT = "inventory/errata/err2.textxt"
ANN = "research/errata/err2/data/annotations.psv"
APPC = "research/inventory/initial-research-surface/data/appc-index.tsv"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ZONES = [("3-190", 3, 190), ("198-330", 198, 330), ("354-505", 354, 505), ("537-737", 537, 737)]
INCORPORATED = "unknown (file note: most already made in recent printings)"
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())


def cores():
    c = {}
    for r in csv.DictReader(open(APPC), delimiter="\t"):
        if r["work"] != "v2":
            continue
        for p in r["pages"].replace("-", ",").split(","):
            p = int(p)
            zone = "text" if p < 537 else "ans"
            lo, hi = c.get((r["section"], zone), (p, p))
            c[(r["section"], zone)] = (min(lo, p), max(hi, p))
    return c


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    assert hashlib.sha256(open(SRC, "rb").read()).hexdigest() == reg["err2.textxt"][6], "pin"
    ann = {}
    for r in csv.DictReader(open(ANN), delimiter="|"):
        assert r["ord"] not in ann, r["ord"]
        ann[int(r["ord"])] = r
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    core = cores()
    out = {z: [] for z, _, _ in ZONES}
    warn = []
    for n, e in enumerate(entries(SRC), 1):
        if e["page"] == "666":
            assert n <= 4
            continue
        a = ann.pop(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        page = int(e["page"].rstrip(","))
        if a["standing"] == "observed" and not a["basis"].startswith("head"):
            sec = a["unit"].split(":")[1]
            lo, hi = core.get((sec, "text" if page < 537 else "ans"), (None, None))
            if lo is None or not lo <= page <= hi:
                warn.append((n, page, a["unit"], "observed outside index core"))
        row = {"id": "err2.textxt:%d" % n, "printed_key": e["key"].split(" ", 1)[1],
               "kind": e["kind"], "date": e["date"], "work": "v2", "page": str(page),
               "location": e["loc"], "unit": a["unit"], "item": a["item"],
               "nature": a["nature"], "concepts": a["concepts"], "incorporated": INCORPORATED,
               "standing": a["standing"], "summary": a["summary"]}
        for z, lo, hi in ZONES:
            if lo <= page <= hi:
                out[z].append(row)
                break
        else:
            raise SystemExit("page %d in no zone" % page)
    assert not ann, sorted(ann)
    os.makedirs(OUT, exist_ok=True)
    for z, rows in out.items():
        with open(os.path.join(OUT, "p%s.tsv" % z), "w") as fh:
            fh.write("\t".join(HEADER) + "\n")
            for r in rows:
                assert not any(c in r[h] for h in HEADER for c in "\t\n"), r["id"]
                fh.write("\t".join(r[h] for h in HEADER) + "\n")
        print(z, len(rows))
    for w in warn:
        print("WARN", *w)


if __name__ == "__main__":
    main()
