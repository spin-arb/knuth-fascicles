#!/usr/bin/env python3
"""Independent recomputation of 20 seeded v4b exercise/answer pages.

Does not use the draft sidecars, items.tsv or segments.tsv. For each seeded record row it finds the
line opening 'n.' in the rendered draft (exercise region for exercises, answer region for answers)
to get the draft folio, takes the section offset as the most common (printed page - folio) over the
err4b rows of that section and region whose item number is found the same way, and compares
folio + offset with the record's page (a range in the record agrees if it contains the value).
Run from the repository root after build_units.py.
"""
import csv, glob, random, re
from collections import Counter

D = {"mpr": ("fasc5a", 6, (12, 26), (27, 50)), "7.2.2": ("fasc5b", 5, (27, 35), (36, 53)),
     "7.2.2.1": ("fasc5c", 6, (60, 119), (120, 252)), "7.2.2.2": ("fasc6a", 8, (133, 184), (185, 291))}
pages = {s: open(f"sources/cache/{v[0]}.txt", errors="replace").read().split("\f") for s, v in D.items()}


def folio(sec, n, region):
    f, front, ex, an = D[sec]
    lo, hi = ex if region == "ex" else an
    for fo in range(lo, hi + 1):
        for l in pages[sec][fo + front - 1].splitlines():
            if re.match(rf"\s*[x▶]?\s*{n}\.(\s|$)", l):
                return fo
    return None


err = []
for f in glob.glob("inventory/errata/err4b.textxt/*.tsv"):
    err += list(csv.DictReader(open(f), delimiter="\t"))
off = {}
for sec in D:
    for kind, region in (("ex", "ex"), ("ans", "an")):
        c = Counter()
        for r in err:
            m = re.fullmatch(rf"v4b:{re.escape(sec)}:{kind}-(\d+)(\(.*\))?", r["item"])
            if m:
                fo = folio(sec, int(m.group(1)), region)
                if fo:
                    c[int(r["page"]) - fo] += 1
        off[(sec, region)] = c.most_common(1)[0][0] if c else None
print("offsets:", off)
rows = []
for sec in D:
    for r in csv.DictReader(open(f"inventory/units/v4b/{sec}.exercises.tsv"), delimiter="\t"):
        if r["draft_item"] != "none":
            rows.append((sec, r))
random.seed(20261207)
ok = 0
for sec, r in random.sample(rows, 20):
    n = int(r["n"])
    region = random.choice(["ex", "an"])
    rec = r["page"] if region == "ex" else r["answer_page"]
    fo = folio(sec, n, region)
    o = off[(sec, region)]
    val = fo + o if fo is not None and o is not None else None
    nums = [int(x) for x in re.findall(r"\d+", rec)]
    agree = val is not None and nums and nums[0] <= val <= nums[-1]
    ok += agree
    print(f"{r['item']:24} {region:2} folio {fo} {o:+d} -> {val}  record {rec:9} {'agree' if agree else 'DIFFER'}")
print(f"{ok}/20 agree")
