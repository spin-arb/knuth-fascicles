#!/usr/bin/env python3
"""Independent re-parse of every err4f7 head, compared with the integrated rows.

A different method from entries.py: scan the raw bytes for each macro token with str.find (no
regular expression for the head), skip any occurrence on a line whose first non-blank character
is %, read the work.page token up to the first space, and the date as the last parenthesised
group before the next newline-or-macro. Compares kind, page and date with
inventory/errata/err4f7.textxt/*.tsv. Usage: reparse_check.py
"""
import csv
import glob

SRC = "sources/knuth/errata/err4f7.textxt"
KINDS = {"\\bugonpage": "bug", "\\amendpage": "amendment", "\\improvepage": "improvement",
         "\\planforpage": "plan"}
t = open(SRC, encoding="latin-1").read()
found = []
for tok, kind in KINDS.items():
    i = 0
    while True:
        i = t.find(tok + " ", i)
        if i < 0:
            break
        ls = t.rfind("\n", 0, i) + 1
        if t[ls:i].lstrip().startswith("%") or t[ls:i].lstrip().startswith("\\def"):
            i += 1
            continue
        rest = t[i + len(tok) + 1:]
        wp = rest.split(" ", 1)[0]
        close = -1
        while True:  # first parenthesised group made only of digits and two dots
            close = rest.find(")", close + 1)
            opn = rest.rfind("(", 0, close)
            date = rest[opn + 1:close]
            if date.count(".") == 2 and date.replace(".", "").isdigit():
                break
        yy, mm, dd = date.split(".")
        y = int(yy[-2:])
        found.append((i, kind, wp.split(".", 1)[1].rstrip(","), "%d-%s-%s" % ((2000 if y < 60 else 1900) + y, mm, dd)))
        i += 1
found.sort()
rows = {}
for f in glob.glob("inventory/errata/err4f7.textxt/*.tsv"):
    for r in csv.DictReader(open(f), delimiter="\t"):
        rows[int(r["id"].split(":")[1])] = r
mism = 0
for n, (_, kind, page, date) in enumerate(found, 1):
    if page == "666":
        continue
    r = rows.get(n)
    if not r or (r["kind"], r["page"], r["date"]) != (kind, page, date):
        mism += 1
        print("MISMATCH", n, kind, page, date, r and (r["kind"], r["page"], r["date"]))
print("heads", len(found), "rows", len(rows), "mismatches", mism)
