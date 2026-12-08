#!/usr/bin/env python3
"""Extract the entry heads of Knuth's archival all1-prepre errata list (PostScript only).

Input: sources/cache/all1-prepre.pdf, rendered locally from the pinned, digest-checked
sources/cache/all1-prepre.ps.gz (`gunzip -k`, then `gs -q -sDEVICE=pdfwrite -o all1-prepre.pdf
all1-prepre.ps`). The list's fonts are Type 3 bitmaps, so a head is found by layout rather than by
font name: a row of glyphs (grouped by baseline) whose text begins `Page ` or `xPage `.

Kind follows the list's own typographic conventions, stated in its introduction (page 1):
  bug          head preceded by the x-mark glyph;
  plan         head followed by a dotted leader to the date;
  improvement  head set in the smaller type (glyph `P` advance 6.24pt instead of 7.8pt);
  amendment    otherwise.
The minus sign of negative line numbers is glyph (cid:0) in the head font; it is written `-`.

Output (stdout or --tsv PATH): ordinal, pdf page, kind, page, location, date (yyyy-mm-dd),
P-width, and the head as printed without the bug mark and plan leader dots (the kind column
carries those), minus as `-`, date in parentheses.
"""
import argparse
import re
import sys
from collections import defaultdict

from pdfminer.high_level import extract_pages
from pdfminer.layout import LTChar, LTAnno, LTTextContainer, LTTextLine

MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# Type 3 glyph codes that pdfminer cannot map: minus, the c at code 13, the f-ligatures, and the
# em dash (code 124, which pdfminer reads as a vertical bar).
GLYPH = {"(cid:0)": "-", "\r": "c", "(cid:11)": "ff", "(cid:12)": "fi", "(cid:13)": "fl",
         "(cid:14)": "ffi", "(cid:15)": "ffl", "|": "--", "{": "--"}
HEAD = re.compile(r"^(x?)Page ([0-9ivxlc]+)\b(.*)$")
DATE = re.compile(r"(\d\d) (Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec) (\d{4})\s*$")


def rows(page):
    chars = []
    def walk(o):
        if isinstance(o, LTChar):
            chars.append(o)
        elif hasattr(o, "__iter__"):
            for c in o:
                walk(c)
    walk(page)
    by = defaultdict(list)
    for c in chars:
        by[round(c.y0, 0)].append(c)
    # merge baselines within 1pt
    keys = sorted(by, reverse=True)
    merged = []
    for k in keys:
        if merged and abs(merged[-1][0] - k) <= 1.0:
            merged[-1][1].extend(by[k])
        else:
            merged.append([k, list(by[k])])
    for y, cs in merged:
        cs.sort(key=lambda c: c.x0)
        out, last = [], None
        for c in cs:
            t = c.get_text()
            t = GLYPH.get(t, t)
            if last is not None and c.x0 - last > 2.0:
                out.append(" ")
            out.append(t)
            last = c.x1
        yield "".join(out), cs


def heads(pdf):
    n = 0
    for pno, page in enumerate(extract_pages(pdf), 1):
        for text, cs in rows(page):
            m = HEAD.match(text)
            if not m:
                continue
            n += 1
            pw = next(c.width for c in cs if c.get_text() == "P")
            rest = m.group(3)
            dm = DATE.search(rest)
            date = "unknown"
            frag = None
            if dm:
                mon = dm.group(2)
                mon = MONTHS[mon]
                date = "%s-%02d-%s" % (dm.group(3), mon, dm.group(1))
                rest = rest[:dm.start()]
            elif re.search(r" \d\d \d{4}\s*$", rest):
                # a head that prints a day and year with no month
                frag = re.search(r"\d\d \d{4}\s*$", rest).group(0).strip()
                rest = re.sub(r" \d\d \d{4}\s*$", "", rest)
            dotted = bool(re.search(r"(\. ?){4,}\s*$", rest))
            loc = re.sub(r"(\s*\.)+\s*$", "", rest).strip() if dotted else rest.strip()
            if m.group(1):
                kind = "bug"
            elif dotted:
                kind = "plan"
            elif pw < 7.0:
                kind = "improvement"
            else:
                kind = "amendment"
            key = "Page %s %s" % (m.group(2), loc)
            if dm:
                key += " (%s)" % dm.group(0).strip()
            elif frag:
                key += " (%s)" % frag
            yield dict(ord=n, pdfpage=pno, kind=kind, page=m.group(2), loc=loc, date=date,
                       pw=round(pw, 2), key=key)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", nargs="?", default="sources/cache/all1-prepre.pdf")
    ap.add_argument("--tsv")
    a = ap.parse_args()
    out = open(a.tsv, "w") if a.tsv else sys.stdout
    out.write("ord\tpdfpage\tkind\tpage\tlocation\tdate\tpwidth\tprinted_key\n")
    for h in heads(a.pdf):
        out.write("%(ord)d\t%(pdfpage)d\t%(kind)s\t%(page)s\t%(loc)s\t%(date)s\t%(pw)s\t%(key)s\n" % h)


if __name__ == "__main__":
    main()
