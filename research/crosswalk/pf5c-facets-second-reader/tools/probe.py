"""Re-check sample: phrases on the printed pages cited in data/*-verdicts.tsv.

usage: python3 -I tools/probe.py DIR   (DIR holds fasc5c.txt, fasc5b.txt, fasc9b.txt: pdftotext -layout
of the gs-rendered fascNN.ps; printed page n is form-feed page n+5 in fasc5c, n+4 in fasc5b and
n+3 in fasc9b, counting from 0). Ligatures are expanded and whitespace removed before comparing.
"""
import os, sys
OFF = {"5c": 5, "5b": 4, "9b": 3}
CHECKS = [("5c", 6, "Secondary items."), ("5c", 9, "Progress reports."),
          ("5c", 10, "Every sudoku puzzle corresponds to an exact cover problem"),
          ("5c", 10, "most popular recreations of all time"),
          ("5c", 15, "A rookwise-connected region of n square cells"),
          ("5c", 18, "A polycube is a solid object formed by taking"),
          ("5c", 19, "Factoring an exact cover problem."),
          ("5c", 24, "exact covering with colors, or XCC"),
          ("5c", 26, "Algorithm C (Exact covering with colors"),
          ("5c", 28, "which extends Algorithm X and solves arbitrary XCC problems"),
          ("5c", 29, "the classical not-necessarily-exact cover problem"),
          ("5c", 33, "Algorithm M (Covering with multiplicities and colors"),
          ("5c", 36, "Theorem E. The search tree of a strict exact cover problem"),
          ("5c", 41, "Lemma D. Every node of"),
          ("5c", 43, "bipair"),
          ("5c", 44, "Theorem S. If an exact cover problem has a solution, it has a strong solution."),
          ("5c", 44, "which is often called kernelization"),
          ("5c", 46, "Algorithm P (Preprocessing for exact covering"),
          ("5c", 47, "Minimum-cost solutions."),
          ("5c", 49, "The modifications that convert Algorithm X to Algorithm X$"),
          ("5c", 53, "we call it the cutoff value"),
          ("5c", 54, "can obtain suitable lower bounds for"),
          ("5c", 56, "Algorithm Z (Dancing with ZDDs"),
          ("5c", 61, "minimum remaining values"),
          ("5c", 63, "If we merely want to count the number of solutions to an exact cover problem"),
          ("5c", 64, "To insert (s, c) there are two cases"),
          ("5b", 10, "Dynamic ordering of choices."),
          ("5b", 26, "dynamic ordering by branching on variables with the fewest remaining choices"),
          ("9b", 20, "rudimentary bipartite matching algorithm, such as dancing links"),
          ("9b", 9, "the simple SAT solver of Algorithm 7.2.2.2B")]
def norm(s):
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("’", "'")
    return "".join(ch for ch in s if not ch.isspace() and ch != "-")
pages = {w: open(os.path.join(sys.argv[1], f"fasc{w}.txt")).read().split("\f") for w in OFF}
ok = 0
for w, n, s in CHECKS:
    r = norm(s) in norm(pages[w][n + OFF[w]])
    ok += r
    print(f"pf{w}\tp.{n}\t{'found' if r else 'MISSING'}\t{s}")
print(f"{ok}/{len(CHECKS)} found")
