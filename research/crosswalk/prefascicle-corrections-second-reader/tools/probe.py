"""Re-check sample: phrases on the printed pages cited in data/facet-verdicts.tsv.

usage: python3 -I tools/probe.py DIR   (DIR holds fNN.txt, pdftotext -layout of the gs-rendered
fascNN.ps.gz, each digest-checked against sources/registry.tsv). A printed page is found as the
form-feed page whose first nonblank line begins or ends with its number, or whose last
nonblank line is that number (a chapter opening). The older drafts' fonts
drop some ligature letters in this rendering, so their phrases avoid them. Whitespace and hyphens
are removed before comparing.
"""
import os, re, sys
CHECKS = [("5c", 46, "Algorithm P (Preprocessing for exact covering"), ("5c", 46, "data structures of Algorithm C"),
          ("5c", 18, "A polycube is a solid object"), ("8a", 26, "Algorithm E (Enumerate Hamiltonian cycles"),
          ("8a", 26, "the number of m-cycles"), ("8a", 3, "knight's tour : a Hamiltonian cycle on the chessboard"),
          ("8a", 15, "[Back up.]"), ("8a", 15, "[Undo changes.]"), ("9b", 12, "a nice backtrack algorithm"),
          ("9b", 13, "Algorithm P (Perfect digital invariants"), ("9b", 5, "that we shall call the delta tree"),
          ("12a", 10, "Algorithm T (Strong components"), ("0c", 26, "Lower bounds."), ("0c", 33, "S-box is a permutation"),
          ("6a", 62, "CDCL solver"), ("6a", 50, "phase transition"), ("6a", 1, "Satis ability."),
          ("0b", 8, "prime impli ant"), ("1b", 9, "reliability polynomial"), ("1a", 2, "2-adi integers"),
          ("5b", 3, "the classic problem of n queens"), ("5b", 8, "word rectangle is an array of n-letter words"),
          ("5b", 10, "Dynamic ordering of choices."), ("5b", 20, "Theorem E. Given"),
          ("5b", 26, "special cases of so-called"), ("0a", 1, "Langford pairs"), ("2a", 14, "Theorem D."),
          ("2a", 14, "Corollary B."), ("2a", 15, "that are monotoni"), ("2b", 1, "Algorithm L"),
          ("3b", 4, "transposing the rows and")]
def norm(s):
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("’", "'").replace("“", "").replace("”", "")
    return "".join(ch for ch in s if not ch.isspace() and ch not in '-"')
def page(pages, n):
    for p in pages:
        ls = [l.strip() for l in p.split("\n") if l.strip()]
        if ls and (re.match(rf"^{n}\b", ls[0]) or re.search(rf"\b{n}$", ls[0]) or ls[-1] == str(n)):
            yield p
cache, ok = {}, 0
for w, n, s in CHECKS:
    if w not in cache:
        cache[w] = open(os.path.join(sys.argv[1], f"f{w}.txt"), encoding="utf-8", errors="replace").read().split("\f")
    r = any(norm(s) in norm(p) for p in page(cache[w], n))
    ok += r
    print(f"pf{w}\tp.{n}\t{'found' if r else 'MISSING'}\t{s}")
print(f"{ok}/{len(CHECKS)} found")
