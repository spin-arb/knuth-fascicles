"""Re-check sample: phrases on their printed pages of the rendered pf8a draft.

usage: python3 -I tools/probe.py fasc8a.txt   (pdftotext -layout of the gs-rendered fasc8a.ps;
printed page n is form-feed page n+5, counting from 0)
"""
import sys
CHECKS = [(32, "a variant of Algorithm H"), (40, "specifying the constraints of a cycle cover"),
          (29, "counts the Hamiltonian paths of each induced"), (61, "Design Algorithm E+"),
          (61, "Algorithm E+ shows"), (7, "this algorithm runs in linear"),
          (8, "NP-complete Hamiltonian path problem"), (15, "H14. [Back up.]"), (15, "H15. [Undo changes.]"),
          (3, "Hamiltonian cycle on the chessboard"), (63, "223. [28 ]"), (63, "225. [46 ]"),
          (109, "de Bruijn cycle"), (45, "SSBIDIHAM"), (45, "transfer-")]
pages = open(sys.argv[1]).read().split("\f")
ok = 0
for n, s in CHECKS:
    r = s in pages[n + 5]
    ok += r
    print(f"p.{n}\t{'found' if r else 'MISSING'}\t{s}")
print(f"{ok}/{len(CHECKS)}")
