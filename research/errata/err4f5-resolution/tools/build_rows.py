#!/usr/bin/env python3
"""Build inventory/errata/err4f5.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err4f5.textxt via entries.py; located and interpreted fields from
data/annotations.tsv. Standing is computed against the drafts (sources/cache/fasc5{a,b,c}.txt,
see draftfind.py) with the offsets measured in the README:
  observed  - the annotation's pre-correction phrase occurs in the unit's draft within 3 folios
              of the predicted draft page; or the item is exercise/answer N and the draft's
              exercise N (inventory/units/pf5*/...exercises.tsv) sits within 2 folios (exercise)
              or 3 folios (answer) of the predicted page;
  provisional - otherwise (location rests on the printed page zone and the head alone).
Ordinals 1-4 are Knuth's worked examples on page 0.666 and get no row.
Checks: vendored SHA-256 against sources/registry.tsv; every non-example ordinal annotated once;
every concept id an existing record; natures from the schema vocabulary.
Usage: build_rows.py [--report]
"""
import csv
import hashlib
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402
from draftfind import pages  # noqa: E402

SRC = "sources/knuth/errata/err4f5.textxt"
OUT = "inventory/errata/err4f5.textxt"
ANN = "research/errata/err4f5-resolution/data/annotations.tsv"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
ZONES = [("front-29", lambda p: not p.isdigit() or int(p) <= 29),
         ("30-63", lambda p: 30 <= int(p) <= 63),
         ("64-182", lambda p: 64 <= int(p) <= 182),
         ("183-223", lambda p: 183 <= int(p) <= 223),
         ("224-384", lambda p: int(p) >= 224)]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
# unit -> (draft, text/exercise offset, answer offset, first printed answer page, exercise tsv)
DRAFT = {"v4f5:mpr": ("5a", 0, 155, 183, "inventory/units/pf5a/mpr.exercises.tsv"),
         "v4f5:7.2.2": ("5b", 26, 170, 206, "inventory/units/pf5b/7.2.2.exercises.tsv"),
         "v4f5:7.2.2.1": ("5c", 62, 104, 224, "inventory/units/pf5c/7.2.2.1.exercises.tsv")}
INC_BOOK = "v4b 1st printing (inferred: fascicle 5 folded into 4B; file does not say)"
INC_FASC = "not applicable (fascicle-only)"


def exercise_pages(path):
    out = {}
    for r in csv.DictReader(open(path), delimiter="\t"):
        a = re.match(r"\d+", r["answer_page"] or "")
        out[r["n"]] = (int(r["page"]), int(a.group()) if a else None)
    return out


def standing(a, page, cache):
    u = a["unit"]
    if u not in DRAFT or not page.isdigit():
        return "provisional", "no draft counterpart for this unit"
    d, off_t, off_a, first_ans, extsv = DRAFT[u]
    p = int(page)
    is_ans = p >= first_ans
    pred = p - (off_a if is_ans else off_t)
    if a["phrase"]:
        ph = re.sub(r"\s+", " ", a["phrase"]).lower()
        if d not in cache:
            cache[d] = pages(d)
        hits = [i + 1 - {"5a": 6, "5b": 5, "5c": 6}[d] for i, t in enumerate(cache[d]) if ph in t]
        near = [h for h in hits if abs(h - pred) <= 3]
        if near:
            return "observed", "pf%s draft p.%d has the old wording" % (d, near[0])
    m = re.search(r":(ex|ans)-(\d+)", a["item"])
    if m:
        if extsv not in cache:
            cache[extsv] = exercise_pages(extsv)
        e = cache[extsv].get(m.group(2))
        if e:
            if m.group(1) == "ex" and abs(e[0] - pred) <= 2:
                return "observed", "pf%s exercise %s on draft p.%d" % (d, m.group(2), e[0])
            if m.group(1) == "ans" and e[1] and abs(e[1] - pred) <= 3:
                return "observed", "pf%s answer %s on draft p.%d" % (d, m.group(2), e[1])
    return "provisional", "predicted draft p.%d; no match" % pred


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    digest = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert digest == reg["err4f5.textxt"][6], "vendored file differs from its pin"
    ann = {}
    for r in csv.DictReader(open(ANN), delimiter="\t"):
        assert int(r["ord"]) not in ann, r["ord"]
        ann[int(r["ord"])] = r
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    cache, report = {}, []
    for n, e in enumerate(entries(SRC), 1):
        if e["page"] == "666":
            assert n <= 4
            continue
        a = ann.pop(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        page = e["page"].rstrip(",")
        st, why = standing(a, page, cache)
        report.append((n, st, why))
        fasc_only = a["unit"] in ("v4f5:preface", "v4f5:front-matter", "v4f5:index") or page == "384"
        row = {"id": "err4f5.textxt:%d" % n, "printed_key": e["key"].split(" ", 1)[1],
               "kind": e["kind"], "date": e["date"], "work": "v4f5", "page": page,
               "location": e["loc"], "unit": a["unit"], "item": a["item"],
               "nature": a["nature"], "concepts": a["concepts"],
               "incorporated": INC_FASC if fasc_only else INC_BOOK,
               "standing": st, "summary": a["summary"]}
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
    with open("research/errata/err4f5-resolution/data/standing.tsv", "w") as fh:
        fh.write("ord\tstanding\tbasis\n")
        for r in report:
            fh.write("%d\t%s\t%s\n" % r)
    print("observed", sum(r[1] == "observed" for r in report), "of", len(report))


if __name__ == "__main__":
    main()
