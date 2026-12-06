#!/usr/bin/env python3
"""Entries of a Knuth TeX-form errata file, in file order, robust to a malformed date.

Like research/errata/err4f4-resolution/tools/entries.py, but an entry head is closed by the
first "(digits.dd.dd)" group, and a new macro on the same physical line also starts an entry.
err4f7.textxt line for ordinal 234 carries the date "(226.09.13)" (three-digit year) and its
\\endchange is followed on the same line by the next \\bugonpage head; the err4f4 parser merged
the two. Here the year is read from the last two digits and the anomaly is reported.
Output TSV: ordinal, kind, printed_key, date (yyyy-mm-dd), work, page, location, anomaly.
Usage: entries.py ERRATA.textxt
"""
import re
import sys

KIND = {"bugonpage": "bug", "amendpage": "amendment", "improvepage": "improvement",
        "planforpage": "plan"}
MACRO = re.compile(r"\\(bugonpage|amendpage|improvepage|planforpage)(?![A-Za-z])")
DATE = re.compile(r"\((\d+)\.(\d\d)\.(\d\d)\)")


def entries(path):
    text = open(path, encoding="latin-1").read()
    # drop TeX comment lines (commented-out entries are not entries)
    lines = [l for l in text.split("\n") if not l.lstrip().startswith("%")]
    text = "\n".join(lines)
    out = []
    for m in MACRO.finditer(text):
        # a macro must start a line or follow \endchange on the same line
        before = text[max(0, text.rfind("\n", 0, m.start()) + 1):m.start()]
        if before.strip() and not before.strip().endswith("\\endchange"):
            continue
        d = DATE.search(text, m.end())
        head = " ".join(text[m.end():d.end()].split())
        hm = re.match(r"(\S+?)\.(\S+?),?\s+(.*)$", head[: head.rfind("(")].strip() or head)
        work, page, loc = hm.groups() if hm else (head.split(".")[0], "", "")
        yy, mm, dd = d.groups()
        anomaly = "" if len(yy) == 2 else "date year '%s' is not two digits" % yy
        y2 = int(yy[-2:])
        year = (2000 if y2 < 60 else 1900) + y2
        if not hm:
            work, page = head.split()[0].split(".", 1)
            loc = ""
        out.append(dict(kind=KIND[m.group(1)], key=m.group(1) + " " + head, work=work,
                        page=page.rstrip(","), loc=loc.strip(),
                        date="%d-%s-%s" % (year, mm, dd), anomaly=anomaly,
                        line=text.count("\n", 0, m.start()) + 1))
    return out


if __name__ == "__main__":
    for n, e in enumerate(entries(sys.argv[1]), 1):
        print("\t".join(str(x) for x in (n, e["kind"], e["key"], e["date"], e["work"], e["page"],
                                         e["loc"], e["anomaly"])))
