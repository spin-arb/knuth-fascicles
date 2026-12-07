#!/usr/bin/env python3
"""Independent recomputation of 20 seeded v4a exercise/answer pages.

Does not use the draft sidecars, items.tsv or segments.tsv. For each seeded record row it finds the
line opening 'n.' in the rendered draft (exercise region or answer region, folio bounds from the
draft unit's own page fields) to get the draft folio; the offset is that of the errata row of the
same section and region whose item, found the same way, lies on the nearest draft folio (ties:
the earlier folio); folio + offset is compared with the record's page (a range agrees if it
contains the value). Run from the repository root after build_units.py.
"""
import csv, glob, random, re, tomllib

FRONT = {"0b": 4, "0c": 6, "1a": 5, "1b": 8, "2a": 4, "2b": 4, "3a": 4, "3b": 5, "4a": 6, "4b": 5}
SEC = {"7.1.1": "0b", "7.1.2": "0c", "7.1.3": "1a", "7.1.4": "1b", "7.2.1.1": "2a", "7.2.1.2": "2b",
       "7.2.1.3": "3a", "7.2.1.4": "3b", "7.2.1.5": "3b", "7.2.1.6": "4a", "7.2.1.7": "4b"}
pages = {x: open(f"sources/cache/fasc{x}.txt", errors="replace").read().split("\f") for x in set(SEC.values())}


def r2(s):
    a = [int(v) for v in re.findall(r"\d+", s)]
    return a[0], a[-1]


bounds = {}
for sec, x in SEC.items():
    u = tomllib.load(open(f"inventory/units/pf{x}/{sec}.toml", "rb"))
    bounds[(sec, "ex")] = r2(u["exercise_pages"])
    bounds[(sec, "an")] = r2(u["answer_pages"])


def folio(sec, n, region):
    x = SEC[sec]
    lo, hi = bounds[(sec, region)]
    for fo in range(lo, hi + 1):
        i = fo + FRONT[x] - 1
        if 0 <= i < len(pages[x]):
            for l in pages[x][i].splitlines():
                if re.match(rf"\s*[x▶]?\s*{n}\.(\s|$)", l):
                    return fo
    return None


err = []
for f in glob.glob("inventory/errata/err4a.textxt/*.tsv") + glob.glob("inventory/errata/all4a-pre.ps.gz/*.tsv"):
    err += list(csv.DictReader(open(f), delimiter="\t"))
anch = {}
for r in err:
    m = re.fullmatch(r"v4a:([\d.]+):(ex|ans)-(\d+)(\(.*\))?", r["item"])
    if m and m.group(1) in SEC and r["page"].isdigit():
        region = "ex" if m.group(2) == "ex" else "an"
        fo = folio(m.group(1), int(m.group(3)), region)
        if fo is not None:
            anch.setdefault((m.group(1), region), []).append((fo, int(r["page"]) - fo))
rows = []
for sec in SEC:
    for r in csv.DictReader(open(f"inventory/units/v4a/{sec}.exercises.tsv"), delimiter="\t"):
        if r["draft_item"] != "none":
            rows.append((sec, r))
random.seed(20261207)
ok = 0
for sec, r in random.sample(rows, 20):
    n = int(r["n"])
    region = random.choice(["ex", "an"])
    rec = r["page"] if region == "ex" else r["answer_page"]
    fo = folio(sec, n, region)
    cand = sorted(anch.get((sec, region), []), key=lambda a: (abs(a[0] - fo), a[0])) if fo is not None else []
    o = cand[0][1] if cand else None
    val = fo + o if cand else None
    nums = [int(x) for x in re.findall(r"\d+", rec)]
    agree = val is not None and nums and nums[0] <= val <= nums[-1]
    ok += agree
    print(f"{r['item']:24} {region:2} folio {fo} {o if o is None else f'{o:+d}'} -> {val}  record {rec:9} {'agree' if agree else 'DIFFER'}")
print(f"{ok}/20 agree")
