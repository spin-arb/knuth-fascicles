"""Re-check sample: phrases on their printed pages of the rendered pf0c draft.

usage: python3 -I tools/probe.py fasc0c.txt   (pdftotext -layout of the gs-rendered fasc0c.ps;
printed page n is form-feed page n+5, counting from 0). The rendering drops the letter c in
some ligatures and drops fi/fl ligatures, so letters c and whitespace are removed from both sides before comparing.
"""
import sys
CHECKS = [(0, "A Boolean chain, for functions of n variables"),
          (1, "Boolean chains correspond naturally to electronic circuits"),
          (1, "all gates have fan-in 2 and unlimited fan-out"),
          (1, "combinational complexity"),
          (4, "Algorithm L (Find normal lengths"),
          (5, "footprint"),
          (5, "Every 1 bit in"),
          (6, "Let Cm (f ) be the length of a shortest minimum-memory computation"),
          (7, "Determining the minimum cost"),
          (7, "special chains"),
          (11, "call a circuit for (21) a full adder"),
          (11, "half adder"),
          (12, "sideways sum"),
          (13, "binary decoder"),
          (13, "Theorem S. The cost of almost every Boolean function"),
          (15, "Theorem L. Let C (n) denote the cost of the most expensive Boolean functions"),
          (16, "seven-segment display"),
          (18, "Asterisks in truth tables are generally known as don't-cares"),
          (19, "plays tic-tac-toe optimally"),
          (21, "Functional decomposition"),
          (22, "Shen, A. C. McKellar"),
          (26, "Lower bounds"),
          (28, "strings of uppercase letters represent set variables"),
          (29, "Razborov"),
          (33, "used as components of well-known cryptographic systems")]
def norm(s):
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    return "".join(ch for ch in s if not ch.isspace() and ch not in "cC-")
pages = open(sys.argv[1]).read().split("\f")
ok = 0
for n, s in CHECKS:
    r = norm(s) in norm(pages[n + 5])
    ok += r
    print(f"p.{n}\t{'found' if r else 'MISSING'}\t{s}")
print(f"{ok}/{len(CHECKS)}")
