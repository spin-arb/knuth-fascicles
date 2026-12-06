#!/usr/bin/env python3
"""Build inventory/errata/err4f7.textxt/*.tsv from the vendored errata file and our notes.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err4f7.textxt via entries.py. Located and interpreted fields come from
research/errata/err4f7-resolution/data/notes.tsv, where unit '=' means v4f7:7.2.2.3 and standing
'A' (automatic) means: observed when the item is a numbered item of 7.2.2.3 (ex, ans, eq, thm,
lemma, alg, fig: their pf7a pages equal the printed pages, README) or the workbench found the
pre-correction text on that pf7a page (data/workbench.tsv, column old_found = yes); otherwise
provisional. 'obs'/'prov' are checks made by hand (README). Writes data/annotations.tsv (the
resolved notes) and the inventory rows, split by printed page zone.
Checks: the vendored file's SHA-256 against sources/registry.tsv; ordinals 1-4 (page 0.666) get no
row; every other ordinal annotated exactly once; every concept id an existing record.
Usage: build_rows.py   (run workbench.py first to refresh data/workbench.tsv)
"""
import csv
import hashlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err4f7.textxt"
OUT = "inventory/errata/err4f7.textxt"
INV = "research/errata/err4f7-resolution/data"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ROMAN = set("iii iv v vi vii viii ix x xi xii xiii".split())
ZONES = [("v-xiii", lambda p: p in ROMAN),
         ("1-112", lambda p: p.isdigit() and int(p) <= 112),
         ("113-157", lambda p: p.isdigit() and 113 <= int(p) <= 157),
         ("158-209", lambda p: p.isdigit() and 158 <= int(p) <= 209),
         ("210-261", lambda p: p.isdigit() and 210 <= int(p) <= 261),
         ("262-289", lambda p: p.isdigit() and int(p) >= 262)]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
NUMBERED = ("ex-", "ans-", "eq-", "thm-", "lemma-", "alg-", "fig-")
INCORPORATED = "unknown"  # no later printing of v4f7 is known to us (README)


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert digest == reg["err4f7.textxt"][6], "vendored file differs from its pin"
    wb = {int(r[0]): r for r in csv.reader(open(os.path.join(INV, "workbench.tsv")), delimiter="\t")}
    notes = {}
    for r in csv.DictReader(open(os.path.join(INV, "notes.tsv")), delimiter="\t"):
        assert int(r["ord"]) not in notes, r["ord"]
        notes[int(r["ord"])] = r
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    ann = []
    for n, e in enumerate(entries(SRC), 1):
        if e["page"] == "666":
            assert n <= 4
            continue
        a = notes.pop(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        unit = "v4f7:7.2.2.3" if a["unit"] == "=" else a["unit"]
        item = a["item"]
        if a["standing"] == "A":
            numbered = item.startswith("v4f7:7.2.2.3:") and item.split(":")[2].startswith(NUMBERED)
            standing = "observed" if numbered or wb[n][3] == "yes" else "provisional"
        else:
            standing = {"obs": "observed", "prov": "provisional"}[a["standing"]]
        assert ":" not in item or item.startswith(unit + ":") or item.startswith("v4f7:p"), (n, item)
        row = {"id": "err4f7.textxt:%d" % n, "printed_key": e["key"].split(" ", 1)[1],
               "kind": e["kind"], "date": e["date"], "work": "v4f7", "page": e["page"],
               "location": e["loc"], "unit": unit, "item": item, "nature": a["nature"],
               "concepts": a["concepts"], "incorporated": INCORPORATED, "standing": standing,
               "summary": a["summary"]}
        ann.append({"ord": n, "unit": unit, "item": item, "nature": a["nature"],
                    "concepts": a["concepts"], "incorporated": INCORPORATED, "standing": standing,
                    "summary": a["summary"], "unrecorded_targets": a.get("unrecorded_targets") or ""})
        for z, f in ZONES:
            if f(e["page"]):
                out[z].append(row)
                break
        else:
            raise AssertionError((n, e["page"]))
    assert not notes, sorted(notes)
    os.makedirs(OUT, exist_ok=True)
    for z, rows in out.items():
        with open(os.path.join(OUT, "p%s.tsv" % z), "w") as fh:
            fh.write("\t".join(HEADER) + "\n")
            for r in rows:
                assert not any(c in r[h] for h in HEADER for c in "\t\n"), r["id"]
                fh.write("\t".join(r[h] for h in HEADER) + "\n")
        print(z, len(rows))
    cols = ["ord", "unit", "item", "nature", "concepts", "incorporated", "standing", "summary",
            "unrecorded_targets"]
    with open(os.path.join(INV, "annotations.tsv"), "w") as fh:
        fh.write("\t".join(cols) + "\n")
        for r in ann:
            fh.write("\t".join(str(r[c]) for c in cols) + "\n")


if __name__ == "__main__":
    main()
