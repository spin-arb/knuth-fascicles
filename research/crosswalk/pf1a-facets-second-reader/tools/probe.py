"""Re-check: one phrase per concept record on the printed page this reader cites for its basis.

usage: python3 -I tools/probe.py fasc1a.txt data/probes.tsv   (pdftotext -layout of the gs-rendered
fasc1a.ps; printed page n is form-feed page n+4, counting from 0). The rendering drops the letter c
(and fi/fl/ff ligatures) in many words, so c, hyphens and whitespace are removed from both sides.
"""
import re, sys
def norm(s):
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    return re.sub(r"\s+", "", "".join(ch for ch in s if ch not in "cC-")).lower()
pages = open(sys.argv[1]).read().split("\f")
ok = n = 0
for line in open(sys.argv[2]):
    c, p, ph = line.rstrip("\n").split("\t")
    r = norm(ph) in norm(pages[int(p) + 4]); ok += r; n += 1
    print(f"{c}\tp.{p}\t{'found' if r else 'MISSING'}\t{ph}")
print(f"{ok}/{n}")
