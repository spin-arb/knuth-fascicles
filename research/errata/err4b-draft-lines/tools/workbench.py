#!/usr/bin/env python3
"""Reading aid: show an err4b entry and the draft folio its Volume 4B page maps to.

Map: research/inventory/v4b-printed-units/data/segments.tsv (one offset per section and region),
text tails past the last anchor at the region offset. Drafts: DRAFT_DIR/fasc{5a,5b,5c,6a}.txt
(zcat, err4f7-resolution/tools/fix_glyph_names.py, gs pdfwrite, pdftotext -layout), folio = PDF
page minus FRONT. Prints to stdout only; nothing is written to the repository.
Usage: workbench.py ORDINAL [SPREAD]   (DRAFT_DIR defaults to /tmp/drafts)
"""
import importlib.util
import os
import sys

SRC = "sources/knuth/errata/err4b.textxt"
FRONT = {"pf5a": 6, "pf5b": 5, "pf5c": 6, "pf6a": 8}
# (first 4B page, last 4B page, draft, offset); MPR answers on folios 30-35 and 41 are +344
MAP = [(1, 29, "pf5a", 0), (30, 64, "pf5b", 28), (65, 184, "pf5c", 64), (185, 369, "pf6a", 184),
       (370, 372, "pf5a", 343), (373, 378, "pf5a", 344), (379, 397, "pf5a", 343),
       (398, 415, "pf5b", 362), (416, 548, "pf5c", 296), (549, 655, "pf6a", 364)]
DIR = os.environ.get("DRAFT_DIR", "/tmp/drafts")


def entries():
    spec = importlib.util.spec_from_file_location(
        "entries", "research/errata/err4f6-resolution/tools/entries.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.entries(SRC)


def folio_of(page):
    for lo, hi, d, off in MAP:
        if lo <= page <= hi:
            return d, page - off
    return None, None


_cache = {}


def draft_page(d, folio):
    if d not in _cache:
        _cache[d] = open(os.path.join(DIR, "fasc%s.txt" % d[2:]), encoding="utf-8",
                         errors="replace").read().split("\f")
    i = folio + FRONT[d] - 1
    return _cache[d][i] if 0 <= i < len(_cache[d]) else ""


if __name__ == "__main__":
    o = int(sys.argv[1]); spread = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    e = entries()[o - 1]
    src = open(SRC, encoding="latin-1").read().split("\n")
    print("#### err4b.textxt:%d  %s" % (o, e["key"]))
    print("\n".join(src[e["line"] - 1:e["body"][1] + 1]))
    try:
        p = int(e["page"])
    except ValueError:
        sys.exit(0)
    d, f = folio_of(p)
    if d is None:
        print("(no draft counterpart mapped)")
        sys.exit(0)
    for g in range(f - spread, f + spread + 1):
        print("==== 4B p.%d -> %s folio %d" % (p, d, g))
        lines = [l[:92].rstrip() for l in draft_page(d, g).split("\n")]
        body = [l for l in lines if l[:86].strip()]  # margin-only lines are not text lines
        # drop the running head (first non-blank line) and the footer date (last)
        body = body[1:-1] if len(body) > 2 else body
        n = len(body)
        for k, l in enumerate(body):
            print("%3d %4d| %s" % (k + 1, k - n, l))


def find(d, folio, rx, spread=1):
    """(folio, top line, bottom line, text) for each line matching rx on folio +- spread."""
    import re
    out = []
    for g in range(folio - spread, folio + spread + 1):
        body = [l[:92].rstrip() for l in draft_page(d, g).split("\n")]
        body = [l for l in body if l[:86].strip()]
        body = body[1:-1] if len(body) > 2 else body
        n = len(body)
        for k, l in enumerate(body):
            if re.search(rx, l):
                out.append((g, k + 1, k - n, l.strip()))
    return out
