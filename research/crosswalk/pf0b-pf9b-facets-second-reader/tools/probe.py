"""Re-check sample: phrases on their printed pages of the rendered drafts.

usage: python3 -I tools/probe.py DIR   (DIR holds fasc0b.txt, fasc9b.txt, fasc12a.txt: pdftotext -layout
of the gs-rendered fascNN.ps; in all three, printed page n is form-feed page n+3, counting from 0).
The pf0b rendering drops the letter c in ligatures and the fi/fl ligatures, so letters c, hyphens and
whitespace are removed from both sides before comparing.
"""
import os, sys
CHECKS = [("0b", 6, "has a unique representation such as this"),
          ("0b", 8, "is called a prime implicant"),
          ("0b", 8, "each prime implicant corresponds in this way to a maximal subcube"),
          ("0b", 9, "Theorem Q. The shortest disjunctive normal form of a monotone Boolean"),
          ("0b", 9, "Corollary Q. A disjunctive normal form is the disjunctive prime form"),
          ("0b", 9, "Introduction to the Theory of Switching Circuits"),
          ("0b", 19, "Lemma M. Every interval"),
          ("0b", 20, "Theorem G. If M is any"),
          ("0b", 20, "on a shortest path from u to v"),
          ("0b", 28, "representable by a network of comparator modules only"),
          ("0b", 37, "Algorithm E (Find maximal subcubes"),
          ("0b", 56, "the average running time in most cases"),
          ("9b", 1, "each πk was a fullswap"),
          ("9b", 1, "as well as an involution"),
          ("9b", 5, "that we shall call the delta tree"),
          ("9b", 5, "is a path in the delta tree"),
          ("9b", 7, "also known as a “union-ﬁnd algorithm,”"),
          ("9b", 11, "Perfect digital invariants"),
          ("9b", 12, "there’s a nice backtrack algorithm"),
          ("9b", 13, "Algorithm P (Perfect digital invariants"),
          ("9b", 21, "are rookwise connected"),
          ("9b", 21, "kingwise connectivity is an interesting"),
          ("12a", 1, "Union-find algorithms"),
          ("12a", 1, "Let’s begin with connectedness")]
def norm(s):
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    return "".join(ch for ch in s if not ch.isspace() and ch not in "cC-")
pages = {w: open(os.path.join(sys.argv[1], f"fasc{w}.txt")).read().split("\f") for w in ("0b", "9b", "12a")}
ok = 0
for w, n, s in CHECKS:
    r = norm(s) in norm(pages[w][n + 3])
    ok += r
    print(f"pf{w}\tp.{n}\t{'found' if r else 'MISSING'}\t{s}")
print(f"{ok}/{len(CHECKS)} found")
