#!/usr/bin/env python3
"""Build inventory/errata/err3.textxt/*.tsv from the vendored errata file and annotations.

Head fields come mechanically from sources/knuth/errata/err3.textxt via entries.py; located and
interpreted fields from research/errata/err3/data/annotations.tsv. Ordinals 1-4 are Knuth's worked
examples on page 0.666 and get no row. Run from the repository root.
"""
import csv, hashlib, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from entries import entries
SRC = "sources/knuth/errata/err3.textxt"
OUT = "inventory/errata/err3.textxt"
ANN = "research/errata/err3/data/annotations.tsv"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ZONES = [("46-251", lambda p: int(p) < 252), ("252-583", lambda p: 252 <= int(p) < 584),
         ("584-700", lambda p: 584 <= int(p) < 701), ("701-759", lambda p: int(p) >= 701)]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
STATED = {17: "later printings (stated: only the 2021 and 2022 printings had the error)",
          30: "later printings (stated: damaged only in some recent printings)",
          50: "later printings (stated: damaged only in some recent printings)"}
def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    assert hashlib.sha256(open(SRC, "rb").read()).hexdigest() == reg["err3.textxt"][6]
    ann = {int(r["ord"]): r for r in csv.DictReader(open(ANN), delimiter="\t")}
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    for n, e in enumerate(entries(SRC), 1):
        if e["page"] == "666":
            assert n <= 4; continue
        a = ann.pop(n)
        assert a["nature"] in NATURES, n
        assert a["concepts"] == "none" or all(c in concepts for c in a["concepts"].split(",")), n
        inc = STATED.get(n) or ("recent printings (file note)" if e["date"] < "2025" else "unknown")
        page = e["page"].rstrip(",")
        row = {"id": "err3.textxt:%d" % n, "printed_key": e["key"].split(" ", 1)[1], "kind": e["kind"],
               "date": e["date"], "work": "v3", "page": page, "location": e["loc"],
               "unit": a["unit"], "item": a["item"], "nature": a["nature"], "concepts": a["concepts"],
               "incorporated": inc, "standing": a["standing"], "summary": a["summary"]}
        for z, f in ZONES:
            if f(page):
                out[z].append(row); break
    assert not ann, sorted(ann)
    os.makedirs(OUT, exist_ok=True)
    for z, rows in out.items():
        with open(os.path.join(OUT, "p%s.tsv" % z), "w") as fh:
            fh.write("\t".join(HEADER) + "\n")
            for r in rows:
                assert not any(c in r[h] for h in HEADER for c in "\t\n"), r["id"]
                fh.write("\t".join(r[h] for h in HEADER) + "\n")
        print(z, len(rows))
main()
