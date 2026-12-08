"""Re-check sample: phrases on the printed pages cited in data/*-verdicts.tsv.

usage: python3 -I tools/probe.py DIR   (DIR holds fasc5b.txt and fasc9c.txt: pdftotext -layout of the
gs-rendered fascNN.ps; printed page n is form-feed page n+4 in fasc5b and n+3 in fasc9c, counting
from 0). Ligatures are expanded and whitespace removed before comparing.
Adapted from research/crosswalk/pf5c-facets-second-reader/tools/probe.py.
"""
import os, sys
OFF = {"5b": 4, "9c": 3}
CHECKS = [("9c", 2, "Algorithm P (Path sampling"), ("9c", 2, "this Monte Carlo algorithm"),
          ("9c", 2, "Choose a uniformly random"),
          ("9c", 5, "Stratified trees."), ("9c", 5, "called the stratum"),
          ("9c", 6, "what we shall call a Chen subset"),
          ("9c", 6, "Chen's method would reduce to Algorithm P"),
          ("9c", 7, "Algorithm C (Chen subset sampling"), ("9c", 7, "This is where the randomization occurs"),
          ("9c", 12, "a sweeping generalization of"), ("9c", 12, "Corollary V. If each individual node cost"),
          ("5b", 2, "Algorithm B (Basic backtrack"), ("5b", 3, "called a search tree or backtrack tree"),
          ("5b", 3, "the classic problem of n queens"), ("5b", 3, "find all 92"),
          ("5b", 5, "Algorithm W (Walker's backtrack"), ("5b", 5, "variant of Algorithm B"),
          ("5b", 7, "Algorithm L (Langford pairs"), ("5b", 8, "word rectangle is an array of"),
          ("5b", 9, "self-synchronizing block code"), ("5b", 10, "Dynamic ordering of choices."),
          ("5b", 11, "Sequential allocation redux."), ("5b", 13, "maintains full permutations"),
          ("5b", 15, "A general mechanism for doing and undoing."), ("5b", 16, "reversible-memory technique"),
          ("5b", 16, "Backtracking through commafree codes."), ("5b", 17, "Algorithm C (Four-letter commafree codes"),
          ("5b", 20, "Theorem E. Given"), ("5b", 26, "special cases of so-called"),
          ("5b", 26, "fewest remaining choices"), ("5b", 28, "Symmetric word squares")]
def norm(s):
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("’", "'").replace("“", "").replace("”", "")
    return "".join(ch for ch in s if not ch.isspace() and ch != "-" and ch != '"')
pages = {w: open(os.path.join(sys.argv[1], f"fasc{w}.txt")).read().split("\f") for w in OFF}
ok = 0
for w, n, s in CHECKS:
    r = norm(s) in norm(pages[w][n + OFF[w]])
    ok += r
    print(f"pf{w}\tp.{n}\t{'found' if r else 'MISSING'}\t{s}")
print(f"{ok}/{len(CHECKS)} found")
