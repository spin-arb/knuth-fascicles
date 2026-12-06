#!/usr/bin/env python3
"""Annotation workbench for err4f7: per entry, an automatic item guess from the head and a test of
whether the pre-correction text (left of the first \\becomes) occurs on the pf7a page the head names.

Printed v4f7 pages equal pf7a pages (README: 215 of 216 exercise/answer heads and all 9 equation
heads land on the same pf7a page). The pf7a text is a local rendering of the pinned fasc7a.ps.gz
(glyph-name repair as in research/inventory/prefascicles-5-7/LOG.md, failure 1); pass its
pdftotext -layout output. PDF page = folio + 14 for arabic folios.
Output TSV: ordinal, page, auto_item, old_found (yes/no/na), probe, head, body (one line, truncated).
The committed data/workbench.tsv keeps columns 1-6 only (no entry bodies).
Usage: workbench.py ERRATA.textxt PF7A.txt [MAXBODY]
"""
import re
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from entries import entries, DATE  # noqa: E402

ROMAN = {"v": 5, "vi": 6, "vii": 7, "viii": 8, "ix": 9, "x": 10, "xi": 11, "xii": 12, "xiii": 13}


def detex(s):
    s = re.sub(r"\\[a-zA-Z]+\s*", " ", s)
    s = re.sub(r"[{}$^_~\\]", " ", s)
    return " ".join(s.split())


def auto_item(page, loc):
    loc2 = loc.replace("{", "").replace("}", "")
    m = re.search(r"(?:exercises?)\s+(\d+)", loc2)
    if m:
        return "v4f7:7.2.2.3:ex-%s" % m.group(1)
    m = re.search(r"(?:answers?|anwer)\s+(\d+)", loc2)
    if m and "puzzles" not in loc2:
        return "v4f7:7.2.2.3:ans-%s" % m.group(1)
    m = re.search(r"\\eq\((\d+)\)|eq\((\d+)\)", loc)
    if m:
        return "v4f7:7.2.2.3:eq-%s" % (m.group(1) or m.group(2))
    m = re.search(r"Theorem (\w)", loc2)
    if m:
        return "v4f7:7.2.2.3:thm-%s" % m.group(1)
    m = re.search(r"Lemma (\w)", loc2)
    if m:
        return "v4f7:7.2.2.3:lemma-%s" % m.group(1)
    m = re.search(r"Algorithm (\w)|step ([A-Z])\d", loc2)
    if m:
        return "v4f7:7.2.2.3:alg-%s" % (m.group(1) or m.group(2))
    m = re.search(r"line \$?(-?\d+)", loc2)
    if m:
        return "v4f7:p%s:l%s" % (page, m.group(1))
    return "v4f7:p%s" % page


def pdfpage(page):
    if page in ROMAN:
        return ROMAN[page]
    return int(page) + 14 if page.isdigit() else None


def main():
    src, txt = sys.argv[1], sys.argv[2]
    maxbody = int(sys.argv[3]) if len(sys.argv) > 3 else 700
    text = open(src, encoding="latin-1").read()
    pages = open(txt).read().split("\f")
    norm = [" ".join(p.split()) for p in pages]
    E = entries(src)
    # body: from the head's closing date to the next \endchange
    pos = 0
    for n, e in enumerate(E, 1):
        k = text.find("\\" + e["key"].split(" ", 1)[0] + " " + e["work"] + "." + e["page"], pos)
        if k < 0:
            k = text.find("\\" + e["key"].split(" ", 1)[0], pos)
        d = DATE.search(text, k)
        end = text.find("\\endchange", d.end())
        body = text[d.end():end]
        pos = end
        probe, found = "", "na"
        if "\\becomes" in body:
            old = body.split("\\becomes")[0].split("\\nl")[-1]
            d = detex(old)
            words = re.findall(r"[A-Za-z][A-Za-z']+(?:\s+[A-Za-z][A-Za-z']+)*", d)
            words = sorted(words, key=len, reverse=True)
            nums = sorted(re.findall(r"\d[\d,.]{2,}\d", d), key=len, reverse=True)
            cand = (words[0][:40] if words and len(words[0]) >= 6 else
                    nums[0] if nums else words[0] if words and len(words[0]) >= 4 else "")
            if cand:
                probe = cand
                pp = pdfpage(e["page"])
                if pp:
                    near = " ".join(norm[max(0, pp - 2):pp + 1])
                    found = "yes" if probe in near else "no"
        if e["page"] == "666":
            continue
        print("\t".join([str(n), e["page"], auto_item(e["page"], e["loc"]), found, probe,
                         e["key"], " ".join(body.split())[:maxbody]]))


if __name__ == "__main__":
    main()
