"""Re-check sample: phrases on their printed pages of the rendered pf0a draft.

usage: python3 -I tools/probe.py fasc0a.txt   (pdftotext -layout of the gs-rendered fasc0a.ps;
printed page n is form-feed page n+9, counting from 0). The rendering drops the letter c and the
fi/fl/ff ligatures, so whitespace, hyphens, the letter c and those pairs are removed from both
sides before comparing. Adapted from research/crosswalk/pf7a-facets-second-reader/tools/probe.py.
"""
import sys
CHECKS = [(1, "we might want to place them in a row so that"),
          (2, "Langford pairings can exist only when"),
          (3, "Take all the aces, kings, queens, and jacks"),
          (4, "which he called Latin squares"),
          (9, "A collection of programs and data called the Stanford GraphBase"),
          (11, "Lewis Carroll blazed the trail by inventing a game"),
          (12, "Hamming distance 1"),
          (13, "Graph theory: The basics"),
          (15, "a spanning cycle is called a Hamiltonian cycle"),
          (16, "The graph is connected if its diameter is finite"),
          (16, "triangle inequality"),
          (17, "A graph is bipartite if and only if it contains no cycle of odd length"),
          (17, "is generally called bipartite"),
          (18, "Each vertex has an out-degree"),
          (19, "completely described by its adjacency matrix"),
          (20, "matrix multiplication has a simple interpretation"),
          (21, "The SGB representation of a digraph is a combination of sequential and"),
          (22, "Algorithm B (Bipartiteness testing"),
          (23, "Its running time is"),
          (26, "Graph algebra"),
          (26, "line graph"),
          (28, "The lexicographic product"),
          (29, "is called graphical if there's at least one graph on vertices"),
          (30, "Algorithm H (Graph generator for specified degrees"),
          (30, "Lemma M"),
          (30, "Corollary H"),
          (32, "their edges are allowed to be arbitrary subsets of the vertices"),
          (33, "The dual"),
          (34, "is said to be independent"),
          (35, "is called the chromatic number of H")]
def norm(s):
    for lig in ("ﬁ", "ﬂ", "ﬀ", "fi", "fl", "ff"):
        s = s.replace(lig, "")
    return "".join(ch for ch in s if not ch.isspace() and ch not in "cC-")
pages = open(sys.argv[1]).read().split("\f")
ok = 0
for n, s in CHECKS:
    r = norm(s) in norm(pages[n + 9])
    ok += r
    print(f"p.{n}\t{'found' if r else 'MISSING'}\t{s}")
print(f"{ok}/{len(CHECKS)}")
