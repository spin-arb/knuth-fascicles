#!/usr/bin/env python3
"""Entries of one of Knuth's TeX-form errata files, in file order.

As research/errata/err4f4-resolution/tools/entries.py, but the closing date may have a one-digit
month or day (err4f6 prints "(16.4.04)" on two heads, lines 1392 and 1399); without this the
two entries merge. \\bugoverall (Knuth's "Important Changes Throughout!", a bug with page 0)
is an entry too. Lines beginning with % are not entries. Ordinals are 1-based over all
entries, so Knuth's worked examples on page 0.666 keep ordinals 1-4.
Output TSV: ordinal, kind, printed_key, date (yyyy-mm-dd), work, page, location, body_lines.
Usage: entries.py ERRATA.textxt
"""
import re
import sys

KIND = {"bugonpage": "bug", "bugoverall": "bug", "amendpage": "amendment",
        "improvepage": "improvement", "planforpage": "plan"}
HEAD = re.compile(r"^\\(bugonpage|bugoverall|amendpage|improvepage|planforpage)\s+(.*)$")
DATE = r"\((\d\d)\.(\d\d?)\.(\d\d?)\)\s*$"
TAIL = re.compile(r"^(\S+?)\.(\S+?),?\s+(.*)" + DATE, re.S)


def entries(path):
    lines = open(path, encoding="latin-1").read().split("\n")
    out, i = [], 0
    while i < len(lines):
        m = HEAD.match(lines[i])
        if not m:
            i += 1
            continue
        start, head = i, m.group(2)
        while not re.search(DATE, head):
            i += 1
            head += " " + lines[i].strip()
        work, page, loc, yy, mm, dd = TAIL.match(head).groups()
        year = (2000 if int(yy) < 60 else 1900) + int(yy)
        j = i + 1
        while j < len(lines) and not lines[j].startswith("\\endchange"):
            j += 1
        out.append(dict(kind=KIND[m.group(1)], key=(m.group(1) + " " + head).strip(),
                        work=work, page=page, loc=loc.strip(),
                        date="%d-%02d-%02d" % (year, int(mm), int(dd)),
                        line=start + 1, body=(i + 2, j)))
        i = j
    return out


if __name__ == "__main__":
    for n, e in enumerate(entries(sys.argv[1]), 1):
        print("\t".join(str(x) for x in (n, e["kind"], e["key"], e["date"], e["work"], e["page"],
                                         e["loc"], "%d-%d" % e["body"])))
