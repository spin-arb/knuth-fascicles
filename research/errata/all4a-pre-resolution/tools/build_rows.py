#!/usr/bin/env python3
"""Build inventory/errata/all4a-pre.ps.gz/*.tsv from the head table and the annotations.

Head fields (printed_key, kind, date, page, location) come from data/heads.tsv, which heads.py
extracts mechanically from the locally rendered, digest-checked archival list (see heads.py).
Located and interpreted fields come from data/annotations.psv: ord|spec|nature|concepts|summary.

spec, resolved against the Volume 4A page map below (from the free publisher sample's contents,
pinned in research/errata/err4a/data/sources.tsv):
  p         unit from the page map; item = the page (and the line, when the head is just
            `line N` or `lines N ...`);
  K-N       a lettered or numbered item (ex-5, alg-C, eq-13, fig-3, table-1, thm-F) of the
            unit given by the page map;
  S:K-N     an item of an explicitly named unit S (used for answer pages and appendices);
  S:p       an explicitly named unit with a page locator.
Text pages (before p.514) and the front and back matter are `observed`: the unit follows from
the printed page. Answer-page rows name their section by judgement (answer numbering restarts
and topic) and are `provisional`, unless the spec ends in `!`: then the same exercise number of
that section is changed in a text-page entry of this list in a matching way (see README).
A spec ending in `?` is `provisional` on any page. On a page where a section starts, an explicit
S may name the previous section (its exercises end on that page).
Checks: the cached PostScript (if present) matches its registry digest; every head except the
four page-0.666 worked examples is annotated exactly once; vocabularies; concept ids exist.
Usage: build_rows.py   (from the repository root)
"""
import csv
import hashlib
import os
import re

HEADS = "research/errata/all4a-pre-resolution/data/heads.tsv"
ANN = "research/errata/all4a-pre-resolution/data/annotations.psv"
CACHE = "sources/cache/all4a-pre.ps.gz"
SRC = "all4a-pre.ps.gz"
OUT = "inventory/errata/all4a-pre.ps.gz"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
INCORPORATED = "later printing (file note: all of these corrections have been made in subsequent printings)"
ROMAN = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100}
TEXT = [(1, "7"), (47, "7.1.1"), (96, "7.1.2"), (133, "7.1.3"), (202, "7.1.4"),
        (281, "7.2.1.1"), (319, "7.2.1.2"), (355, "7.2.1.3"), (390, "7.2.1.4"),
        (415, "7.2.1.5"), (440, "7.2.1.6"), (486, "7.2.1.7"), (514, None),
        (818, "appendix-a"), (822, "appendix-b"), (828, "appendix-c"), (830, "appendix-d"),
        (834, "index")]
ZONES = [("v-280", lambda p: p < 281), ("281-513", lambda p: 281 <= p <= 513),
         ("514-817", lambda p: 514 <= p <= 817), ("818-834", lambda p: p >= 818)]


def roman(s):
    v = [ROMAN[c] for c in s]
    return sum(-a if i + 1 < len(v) and a < v[i + 1] else a for i, a in enumerate(v))


def unit_of_page(page):
    if page[0] in ROMAN:
        return "preface" if roman(page) <= 10 else "notes-on-exercises"
    p, u = int(page), None
    for start, name in TEXT:
        if p >= start:
            u = name
    assert u is not None, "answer page %s needs an explicit section" % page
    return u


def page_item(page, loc):
    m = re.match(r"^lines? (-?\d+)\b", loc)
    if m and not re.match(r"^lines? -?\d+ (of|in|after|before)\b", loc):
        return "v4a:p%s:l%s" % (page, m.group(1))
    return "v4a:p%s" % page


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    if os.path.exists(CACHE):
        digest = hashlib.sha256(open(CACHE, "rb").read()).hexdigest()
        assert digest == reg[SRC][6], "cached PostScript differs from its pin"
    heads = list(csv.DictReader(open(HEADS), delimiter="\t"))
    ann = {}
    for line in open(ANN, encoding="utf-8"):
        f = line.rstrip("\n").split("|", 4)
        assert len(f) == 5, line
        assert int(f[0]) not in ann, f[0]
        ann[int(f[0])] = dict(zip("ord spec nature concepts summary".split(), f))
    concepts = {f[:-5] for f in os.listdir("inventory/concepts") if f.endswith(".toml")}
    out = {z: [] for z, _ in ZONES}
    stand = {"observed": 0, "provisional": 0}
    for h in heads:
        n = int(h["ord"])
        if h["page"] == "666":
            assert n <= 4
            continue
        a = ann.pop(n)
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in a["concepts"].split(","):
            assert c == "none" or c in concepts, (n, c)
        spec = a["spec"].rstrip("!?")
        anchored, doubtful = a["spec"].endswith("!"), a["spec"].endswith("?")
        page = h["page"]
        if ":" in spec:
            unit, rest = spec.split(":", 1)
        else:
            unit, rest = unit_of_page(page), spec
        item = page_item(page, h["location"]) if rest == "p" else "v4a:%s:%s" % (unit, rest)
        num = 0 if page[0] in ROMAN else int(page)
        answers = 514 <= num <= 817
        if not answers:
            starts = {str(st): nm for st, nm in TEXT}
            prev = unit_of_page(str(num - 1)) if num > 1 else None
            assert unit == unit_of_page(page) or (page in starts and unit == prev), (n, unit)
            assert not anchored, n
        standing = "provisional" if (answers and not anchored) or doubtful else "observed"
        stand[standing] += 1
        row = {"id": "%s:%d" % (SRC, n), "printed_key": h["printed_key"], "kind": h["kind"],
               "date": h["date"], "work": "v4a", "page": page, "location": h["location"],
               "unit": "v4a:" + unit, "item": item, "nature": a["nature"],
               "concepts": a["concepts"], "incorporated": INCORPORATED,
               "standing": standing, "summary": a["summary"]}
        for z, f in ZONES:
            if f(num):
                out[z].append(row)
                break
    assert not ann, sorted(ann)
    os.makedirs(OUT, exist_ok=True)
    for z, rows in out.items():
        with open(os.path.join(OUT, "p%s.tsv" % z), "w") as fh:
            fh.write("\t".join(HEADER) + "\n")
            for r in rows:
                assert not any(c in r[h] for h in HEADER for c in "\t\n\r"), r["id"]
                fh.write("\t".join(r[h] for h in HEADER) + "\n")
        print(z, len(rows))
    print(stand)


if __name__ == "__main__":
    main()
