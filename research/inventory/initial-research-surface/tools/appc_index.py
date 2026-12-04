#!/usr/bin/env python3
"""Parse Knuth's "Index to Algorithms and Theorems" sheets (Appendix C of Volumes 1-3).

Input: `pdftotext -raw` output of the PDF rendered from the pinned 1-appc.ps.gz, 2-appc.ps.gz or
3-appc.ps.gz (sources/registry.tsv). Output TSV: work, kind, section, label, pages, raw.

Rendering conventions recovered (checked against the PDF image on 2026-12-04):
  - TeX's en dash in page ranges comes through as "{"  ->  "-";
  - a prime on the item letter comes through as a trailing or following-line "0" (A0 = A', A00 = A'');
  - the "fi" ligature is dropped ("De nition" = Definition);
  - an entry's page list may wrap onto the next line;
  - lone numbers and running heads are the sheet's own folios.
Usage: appc_index.py WORK RAW.txt > out.tsv
"""

import re
import sys

KINDS = r"(Algorithm|Program|Theorem|Lemma|Law|Corollary|Subroutine|Coroutine|Definition|Table|Equation)"
ENTRY = re.compile(KINDS + r"\s+(\d+(?:\.\d+)*)([A-Z][1-9]?)(\*|0{1,2})?\s*,?\s*(.*)$")


def norm(text):
    text = text.replace("De nition", "Definition").replace("{", "-")
    return text


def parse(work, raw):
    lines = [norm(l.strip()) for l in raw.splitlines()]
    # join a lone "0" / "00" (a displaced prime) and continuation lines onto their entry
    entries, cur = [], None
    for l in lines:
        if not l or l.startswith(("APPENDIX C", "INDEX TO ALGORITHMS")) or (re.fullmatch(r"\d+", l) and not re.fullmatch(r"0{1,2}", l)) \
                or re.fullmatch(r"\d+ APPENDIX C", l):
            continue
        if re.match(KINDS + r"\s", l):
            if cur:
                entries.append(cur)
            cur = l
        elif cur is not None:
            cur += ("" if re.fullmatch(r"0{1,2}", l) or l.startswith(",") else " ") + l
    if cur:
        entries.append(cur)
    out = []
    for e in entries:
        m = ENTRY.match(e)
        if not m:
            out.append((work, "unparsed", "", "", "", e))
            continue
        kind, sec, label, prime, rest = m.groups()
        prime = {"0": "′", "00": "″", "*": "*"}.get(prime or "", "")
        pages = rest.strip().rstrip(".").replace(" ", "")
        out.append((work, kind.lower(), sec, label + prime, pages, e))
    return out


if __name__ == "__main__":
    work, path = sys.argv[1:3]
    print("work\tkind\tsection\tlabel\tpages\traw")
    for row in parse(work, open(path, encoding="utf-8").read()):
        print("\t".join(row))
