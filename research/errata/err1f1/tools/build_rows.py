#!/usr/bin/env python3
"""Build inventory/errata/err1f1.textxt/*.tsv from the vendored errata file and annotations.

Head fields (printed_key, kind, date, page, location) come mechanically from
sources/knuth/errata/err1f1.textxt via entries.py; located and interpreted fields from
research/errata/err1f1/data/annotations.tsv. Ordinals 1-4 are the page-0.666 worked examples
and get no row. A row is `observed` when its page is confirmed on the 2004 draft's rendered text
(a probe string from the entry's old text occurs on that draft page; or the head's exercise,
answer, step or program-line locator was tested in the earlier page check), else `provisional`.
Needs sources/cache/fasc1.pages.json (see research/inventory/v1f1-mmix-draft/README.md).
Usage: build_rows.py
"""
import csv, hashlib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries  # noqa: E402

SRC = "sources/knuth/errata/err1f1.textxt"
OUT = "inventory/errata/err1f1.textxt"
ANN = "research/errata/err1f1/data/annotations.tsv"
CHECK = "research/errata/err1f1/data/probe-check.tsv"
PAGECHECK = "research/inventory/v1f1-mmix-draft/data/errata-pagecheck.tsv"
PAGES = "sources/cache/fasc1.pages.json"
HEADER = ["id", "printed_key", "kind", "date", "work", "page", "location", "unit", "item",
          "nature", "concepts", "incorporated", "standing", "summary"]
NATURES = set("typo math algorithm program exercise answer new-exercise history bibliography "
              "index cross-ref notation wording figure table new-text".split())
FRONT = {"ii": 1, "iii": 2, "iv": 3, "v": 4}


def zone(p):
    if not p.isdigit() or int(p) <= 51:
        return "pii-51"
    n = int(p)
    return "p52-93" if n <= 93 else ("p94-126" if n <= 126 else "p127-134")


def norm(s):
    return re.sub(r"\s+", " ", s).casefold()


def main():
    reg = {r[0]: r for r in csv.reader(open("sources/registry.tsv"), delimiter="\t")}
    want = reg["err1f1.textxt"][6]
    got = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
    assert got == want, ("vendored file differs from pin", got, want)
    pages = json.load(open(PAGES))
    byprinted = {d["printed"]: d["text"] for d in pages}
    byindex = {d["index"]: d["text"] for d in pages}
    agree = {r["id"] for r in csv.DictReader(open(PAGECHECK), delimiter="\t")
             if r["verdict"].startswith("agree")}
    concepts = {f[:-5] for f in os.listdir("inventory/concepts")}
    ann = {int(r["ordinal"]): r for r in csv.DictReader(open(ANN), delimiter="\t")}
    es = entries(SRC)
    assert len(es) == 114 and set(ann) == set(range(5, 115)), (len(es), sorted(set(range(5, 115)) - set(ann)))
    rows, check = {}, []
    for n, e in enumerate(es, 1):
        if n < 5:
            continue
        a = ann[n]
        assert a["nature"] in NATURES, (n, a["nature"])
        for c in filter(None, a["concepts"].split(",")):
            assert c == "none" or c in concepts, (n, c)
        rid = "err1f1.textxt:%d" % n
        page = e["page"]
        probe, pp = a["probe"], a["probe_page"]
        status = "no-probe"
        if probe:
            txt = byindex[FRONT[pp]] if pp in FRONT else byprinted.get(pp, "")
            status = "hit" if norm(probe) in norm(txt) else "miss"
        check.append((rid, page, pp, probe, status, "pagecheck-agree" if rid in agree else ""))
        standing = "observed" if (status == "hit" or rid in agree) else "provisional"
        assert pp == page or not pp or (pp == "" ), (n, pp, page)
        rows.setdefault(zone(page), []).append([
            rid, e["key"].split(None, 1)[1] if False else e["key"].split(" ", 1)[1], e["kind"],
            e["date"], e["work"], page, e["loc"], a["unit"], a["item"], a["nature"],
            a["concepts"], a["incorporated"], standing, a["summary"]])
    os.makedirs(OUT, exist_ok=True)
    for z, rs in rows.items():
        with open("%s/%s.tsv" % (OUT, z), "w", newline="") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(HEADER); w.writerows(rs)
    with open(CHECK, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["id", "page", "probe_page", "probe", "probe_result", "pagecheck"]); w.writerows(check)
    from collections import Counter
    print(Counter(c[4] for c in check), Counter(r[12] for z in rows.values() for r in z),
          {z: len(r) for z, r in rows.items()})


main()
