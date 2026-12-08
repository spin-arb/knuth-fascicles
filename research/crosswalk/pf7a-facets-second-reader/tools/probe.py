"""Re-check sample: phrases on their printed pages of the rendered pf7a draft.

usage: python3 -I tools/probe.py fasc7a.txt   (pdftotext -layout of the gs-rendered fasc7a.ps;
printed page n is form-feed page n+13, counting from 0). The rendering drops the letter c in
some ligatures and drops fi/fl ligatures, so letters c and whitespace are removed from both sides before comparing.
"""
import sys
CHECKS = [(38, "we can formulate any CSP as an XCC problem"),
          (39, "use the extremely well-developed SAT solvers discussed in Section 7.2.2.2"),
          (39, "This method is called the log encoding"),
          (41, "precisely the problem of coloring a graph with d colors"),
          (42, "Algorithm 7.2.2.2C was applied to the clauses"),
          (43, "Algorithm 7.2.2.2C"),
          (47, "Support encoding"),
          (49, "One way to understand such propagations"),
          (49, "Algorithm 7.1.1C"),
          (49, "support clauses are dual Horn clauses explains why SAT solvers"),
          (50, "weakly viable"),
          (51, "Domain consistency holds at node"),
          (52, "Algorithm D (Domain"),
          (53, "shows that Algorithm D might still make many redundant tests"),
          (57, "One of the most common approaches is therefore to use Floyd's idea of reversible memory"),
          (61, "dancing cells"),
          (63, "Algorithm C (Exact covering with colors)"),
          (67, "heuristic function h"),
          (68, "dom/wdeg"),
          (69, "adding further data structures and mechanisms to the dancing cells technology"),
          (70, "support matrix"),
          (71, "trigger"),
          (72, "Algorithm S (XCC with supports)"),
          (77, "extended Algorithm B to Algorithm F"),
          (78, "SLACK")]
def norm(s):
    s = s.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff")
    return "".join(ch for ch in s if not ch.isspace() and ch not in "cC-")
pages = open(sys.argv[1]).read().split("\f")
ok = 0
for n, s in CHECKS:
    r = norm(s) in norm(pages[n + 13])
    ok += r
    print(f"p.{n}\t{'found' if r else 'MISSING'}\t{s}")
print(f"{ok}/{len(CHECKS)}")
