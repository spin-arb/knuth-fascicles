"""Re-check sample: phrases on their printed pages (pp.80-106) of the rendered pf7a draft.
Adapted from research/crosswalk/pf7a-facets-second-reader/tools/probe.py.

usage: python3 -I tools/probe.py fasc7a.txt   (pdftotext -layout of the gs-rendered fasc7a.ps;
printed page n is form-feed page n+13, counting from 0). The rendering drops the letter c in
some ligatures and drops fi/fl ligatures, so letters c and whitespace are removed from both sides before comparing.
"""
import sys
CHECKS = [(80, "Every CSP P whose onstraints all are impli ational an be solved"),
          (82, "Theorem I tells us how to nd one solution qui kly"),
          (82, "Max- losed onstraints"),
          (83, "This on ept is alled a"),
          (83, "The running time of this ba ktra k-free pro ess is learly polynomial"),
          (84, "Row onvexity helps us if our CSP is path onsistent"),
          (84, "that an be found in O(n2 ) steps"),
          (85, "If a satis able CSP has only CRC onstraints"),
          (85, "kingwise onne ted"),
          (86, "they are alled polymorphisms"),
          (86, "give us a key to understanding why CSPs an sometimes be solved"),
          (87, "is itself a CSP, alled the indi ator"),
          (90, "potent for D"),
          (90, "the family of all CSPs based on S is NP- omplete"),
          (91, "is potent for D if and only if the indi ator problem"),
          (92, "Polarities and lones"),
          (93, "Galois onne"),
          (93, "There is a one-to-one orresponden e between the"),
          (94, "the lone of O is the set C of all operations expressible"),
          (95, "the set of poly-"),
          (97, "near unanimity operator"),
          (97, "follows from advan ed theories of universal algebra"),
          (98, "and q are alled a lax Mar"),
          (99, "Lemma N. If R has a k-ary NU polymorphism f"),
          (102, "Algorithm N (Near unanimity CSP solver"),
          (103, "Algorithm N learly runs in polynomial time"),
          (103, "f (x; x; y) = y = f (y; x; x)"),
          (104, "Lemma M. If R has a Maltsev polymorphism f"),
          (106, "Algorithm V (Visiting every solution to a CSP")]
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
