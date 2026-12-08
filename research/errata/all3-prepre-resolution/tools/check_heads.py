#!/usr/bin/env python3
"""Second, independent extraction of the all3-prepre heads with `pdftotext -layout` (poppler, not
pdfminer), compared with data/heads.tsv on page, date and bug mark.

In poppler's text the bug mark is an `x` glyph that may sit on the line before the head; a head
is a line starting `Page <p>` (or `x Page`); its date `dd Mon yyyy` ends that line or one of the next two.
Usage (repository root): check_heads.py [sources/cache/all3-prepre.pdf]
"""
import csv
import re
import subprocess
import sys

MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
pdf = sys.argv[1] if len(sys.argv) > 1 else "sources/cache/all3-prepre.pdf"
txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True,
                     check=True).stdout.splitlines()
P = re.compile(r"^\s*(x?)\s*Page ([0-9ivxlc]+)\b")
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
    prev = txt[i - 1].rstrip() if i else ""
    # the mark may stand alone on the previous line, end it, or share it with the previous
    # entry's large summation sign (poppler prints that pair as `xX`)
    bug = bool(m.group(1)) or prev.strip() in ("x", "xX") or prev.endswith("  x")
    date = "%s-%02d-%s" % (dm.group(3), MONTHS[ALIAS.get(dm.group(2), dm.group(2))], dm.group(1)) if dm else "unknown"
    got.append((m.group(2), date, bug))
heads = [(r["page"], r["date"], r["kind"] == "bug")
         for r in csv.DictReader(open("research/errata/all3-prepre-resolution/data/heads.tsv"),
                                 delimiter="\t")]
print("pdfminer heads", len(heads), "poppler heads", len(got))
# Align the two sequences on (page, date) (poppler splits a few heads over lines where its page
# number or date is lost; those heads are listed for reading on the page image, not counted as
# agreement), then compare the bug mark on every aligned head.
import difflib
# Heads where poppler's layout loses or misplaces the bug mark (a display in the entry's body pulls
# the mark onto another line) or splits the head; each was read on a Ghostscript page image on
# 2026-12-08 (pdf pages 8, 16, 24, 27, 28, 29, 31, 33, 37) and agrees with pdfminer's head table:
# every one is a bug head with the page and date shown there.
IMAGE_DECIDED = {75, 76, 189, 286, 334, 342, 358, 388, 406, 415, 458, 460, 461}
sm = difflib.SequenceMatcher(a=[h[:2] for h in heads], b=[g[:2] for g in got], autojunk=False)
bad, unmatched = 0, []
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal":
        for i, j in zip(range(i1, i2), range(j1, j2)):
            if heads[i][2] != got[j][2]:
                if i + 1 in IMAGE_DECIDED:
                    print("image-decided at ord", i + 1, heads[i])
                    continue
                bad += 1
                print("bug mark disagrees at ord", i + 1, heads[i], got[j])
    else:
        unmatched += [("ord %d" % (i + 1),) + heads[i] for i in range(i1, i2)]
        unmatched += [("poppler",) + got[j] for j in range(j1, j2)]
for u in unmatched:
    print("unaligned", u)
    if u[0].startswith("ord ") and int(u[0][4:]) not in IMAGE_DECIDED:
        bad += 1
print("aligned", sum(b.size for b in sm.get_matching_blocks()), "bug-mark disagreements", bad)
sys.exit(1 if bad else 0)
