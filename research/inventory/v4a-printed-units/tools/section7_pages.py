#!/usr/bin/env python3
"""Printed Volume 4A pages 1-16 (publisher's free sample) against pf0a's rendered folios.

For each printed page, the opening words of its first and last body lines (running head and
copyright footer dropped) are normalised (letters only, lower case, with c, f, i, l removed
because the draft's Type-3 rendering drops or splits ligatures and 'c') and searched in each
pf0a folio normalised the same way. Output: data/section7-pages.tsv. Nothing is transcribed:
only page numbers and match lengths are written. Run from the repository root.
"""
import re
from pathlib import Path

C = Path("sources/cache")
OUT = Path("research/inventory/v4a-printed-units/data/section7-pages.tsv")


def norm(s):
    return re.sub(r"[cfil]", "", re.sub(r"[^a-z]", "", s.lower()))


def body(p):
    ls = [l for l in p.splitlines() if l.strip() and "Copyright" not in l and "Missing pages" not in l
          and "ISBN" not in l]
    if ls and re.search(r"COMBINATORIAL SEARCHING|CHAPTER SEVEN", ls[0]):
        ls = ls[1:]
    return ls


sample = (C / "v4A_i-16.txt").read_text(errors="replace").split("\f")
draft = (C / "fasc0a.txt").read_text(errors="replace").split("\f")
FRONT = 10
dn = {i + 1 - FRONT: norm(p) for i, p in enumerate(draft)}
rows = ["printed_page\tfirst_line_draft_folio\tlast_line_draft_folio\tkey_letters\tstanding"]
for k in range(16):
    ls = body(sample[16 + k])
    out = []
    for line in (ls[0], ls[-1]) if ls else ():
        key = norm(line)[:24]
        hits = [f for f, t in dn.items() if len(key) >= 12 and key in t]
        out.append((hits, len(key)))
    f0 = ",".join(map(str, out[0][0])) or "none"
    f1 = ",".join(map(str, out[1][0])) or "none"
    st = "observed" if len(out[0][0]) == 1 else "unknown"
    rows.append(f"{k + 1}\t{f0}\t{f1}\t{out[0][1]}/{out[1][1]}\t{st}")
OUT.write_text("\n".join(rows) + "\n")
print("\n".join(rows))
