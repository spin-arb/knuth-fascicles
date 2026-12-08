#!/usr/bin/env python3
"""Check (e): each reading's draft page carries its frozen key term in a local text rendering.

Renderings: the digest-checked fasc5b/fasc5c/fasc6a.ps.gz, glyph names repaired with
research/inventory/pf1a-bitwise/tools/repair_glyphs.py, gs pdfwrite, pdftotext -layout; never
committed. Draft page p is form-feed page p + OFF (running heads checked: 5b +4, 5c +5, 6a +7).
Usage: termcheck.py RENDER_DIR  (prints TSV rows to stdout)
"""
import csv, re, sys
OFF = {"pf5b": ("fasc5b", 4), "pf5c": ("fasc5c", 5), "pf6a": ("fasc6a", 7)}
TERM = {"conditional-probability": r"Pr\(|chain rule", "probability-space": r"probability space",
        "fkg-inequality": r"FKG", "polyomino": r"omino", "dynamic-variable-ordering": r"MRV|minimum length",
        "n-queens-problem": r"queen", "word-rectangle": r"word\s+rectangle|rectangle"}
pages = {}
for r in csv.DictReader(open("research/inventory/printed-pf5-pf6-draft-unknowns/data/readings.tsv"), delimiter="\t"):
    f, o = OFF[r["draft"]]
    if f not in pages:
        pages[f] = open(f"{sys.argv[1]}/{f}.txt").read().split("\f")
    p = int(r["page"])
    t = pages[f][p + o]
    head = [l for l in t.split("\n") if l.strip()][0]
    folio_ok = re.search(rf"(^\s*{p}\s)|(\s{p}\s*$)", head) is not None
    n = len(re.findall(TERM[r["concept"]], t, re.I))
    print("e", r["concept"], f"{r['draft']}:p{p}", "agree" if folio_ok and n else "disagree",
          f"running head folio {'matches' if folio_ok else 'MISMATCH'}; /{TERM[r['concept']]}/ x{n}", sep="\t")
