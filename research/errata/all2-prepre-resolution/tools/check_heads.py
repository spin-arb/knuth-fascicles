#!/usr/bin/env python3
"""Second, independent extraction of the all2-prepre heads with `pdftotext -layout` (poppler, not
pdfminer), compared with data/heads.tsv on page, date and bug mark.

In poppler's text the bug mark is an `x` glyph that may sit on the line before the head; a head
is a line starting `Page <p>` (or `x Page`; poppler may set several spaces after `Page`); its date `dd Mon yyyy` ends that line or one of the next two,
or, for the slanted improvement heads of this list, one of the three lines above it.
Usage (repository root): check_heads.py [sources/cache/all2-prepre.pdf]
"""
import csv
import re
import subprocess
import sys

MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
pdf = sys.argv[1] if len(sys.argv) > 1 else "sources/cache/all2-prepre.pdf"
txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True,
                     check=True).stdout.splitlines()
# an arabic page may run into the next word (poppler prints `Page 620Xnear` for p.620), and a
# stray glyph of a neighbouring formula may follow `Page` (`Pagep 641`)
P = re.compile(r"^\s*(x?)\s*Page[a-z]?\s+(\d+|[ivxlc]+\b)")
# poppler drops the Type 3 glyph c, so December and October print as `De` and `O t`
ALIAS = {"De": "Dec", "O t": "Oct"}
D = re.compile(r"(\d\d) (%s) (\d{4})\s*$" % "|".join(list(MONTHS) + list(ALIAS)))
got = []
for i, line in enumerate(txt):
    m = P.match(line)
    if not m:
        continue
    # the date ends the head line, or (where poppler splits a long head) one of the next two lines
    dm = None
    for k, t in enumerate(txt[i:i + 3]):
        if k and P.match(t):
            break
        dm = D.search(t)
        if dm:
            break
    if dm is None:
        # this list's slanted improvement heads print their date two or three lines above
        for t in reversed(txt[max(0, i - 3):i]):
            if P.match(t):
                break
            dm = D.search(t)
            if dm:
                break
    prev = txt[i - 1].rstrip() if i else ""
    # the mark may stand alone on the previous line, end it, or share it with the previous
    # entry's large summation sign (poppler prints that pair as `xX`)
    bug = bool(m.group(1)) or prev.strip() in ("x", "xX") or prev.endswith("  x")
    date = "%s-%02d-%s" % (dm.group(3), MONTHS[ALIAS.get(dm.group(2), dm.group(2))], dm.group(1)) if dm else "unknown"
    got.append((m.group(2), date, bug))
heads = [(r["page"], r["date"], r["kind"] == "bug")
         for r in csv.DictReader(open("research/errata/all2-prepre-resolution/data/heads.tsv"),
                                 delimiter="\t")]
print("pdfminer heads", len(heads), "poppler heads", len(got))
bad = 0
for k, (a, b) in enumerate(zip(heads, got), 1):
    if a != b:
        bad += 1
        print("disagree at", k, a, b)
if len(heads) != len(got):
    bad += 1
print("disagreements", bad)
sys.exit(1 if bad else 0)
