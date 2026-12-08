"""Scripted page probes for the second reading of the #161 Section 7.1 Wikidata/OEIS facets.

usage: python3 -I tools/probe.py DIR > data/probe.txt
DIR holds fasc0b/0c/1a/1b.ps.gz (digests checked against the registry pins) and their
`pdftotext -layout` renderings fascXX.txt (ghostscript -> pdf -> pdftotext). Printed page n is
form-feed page n+3 (0b), n+5 (0c), n+4 (1a), n+7 (1b). The rendering drops the letter c and the
ligatures fi, fl, ff, so text and pattern are folded alike: lowercase, letters and digits only,
'c' removed, 'fi'/'fl'/'ff' removed from the pattern. Prints found/missing per probe.
"""
import hashlib, os, re, sys
d = sys.argv[1]
PINS = {"fasc0b": ("f704c4ba76e86b926709046940b7b2237771f906f88909a5e046ff3cf538f083", 3),
        "fasc0c": ("413e1f3ba930574ecdd73a05238641569007312da7dc9788ce511004d10d072f", 5),
        "fasc1a": ("9c86bfde7b23e41c982593d9166c8d0a8f9e2e0f8bf9cfd89cd6f4e2bc8c998f", 4),
        "fasc1b": ("f48aa27b25146393187ed04f79ee44a096c9d5b70e80173a7477928c6be0f431", 7)}
PROBES = [
 ("algorithm-7-1-1c", "fasc0b", 14, "Dowling"), ("algorithm-7-1-1c", "fasc0b", 13, "Horn"),
 ("algorithm-7-1-1e", "fasc0b", 37, "consensus"),
 ("algorithm-7-1-1h", "fasc0b", 22, "median graph"),
 ("theorem-7-1-1g", "fasc0b", 21, "median graph"), ("theorem-7-1-1c", "fasc0b", 23, "median graph"),
 ("lemma-7-1-1m", "fasc0b", 19, "median algebra"), ("median-algebra", "fasc0b", 19, "median algebra"),
 ("median-algebra", "fasc0b", 17, "majority"),
 ("median-graph", "fasc0b", 44, "partial cube"), ("median-graph", "fasc0b", 65, "is a partial cube"),
 ("median-graph", "fasc0b", 65, "don't have a median"),
 ("theorem-7-1-1h", "fasc0b", 13, "Horn"), ("horn-function", "fasc0b", 13, "Horn"),
 ("horn-function", "fasc0b", 33, "Horn 2 4 14 122 4,960 2,771,104 151,947,502,948"),
 ("horn-function", "fasc0b", 33, "Horn 2 4 10 38 368 29,328 216,591,692"),
 ("self-dual-boolean-function", "fasc0b", 33, "self-dual 0 2 4 16 256 65,536 4,294,967,296"),
 ("self-dual-boolean-function", "fasc0b", 33, "both 0 1 2 4 12 81 2,646"),
 ("threshold-function", "fasc0b", 33, "threshold 1 2 3 6 15 63 567"),
 ("threshold-function", "fasc0b", 29, "separable, see threshold functions"),
 ("krom-function", "fasc0b", 14, "2SAT"), ("theorem-7-1-1k", "fasc0b", 16, "strong component"),
 ("theorem-7-1-1s", "fasc0b", 26, "Theorem S"), ("theorem-7-1-1s", "fasc0b", 83, "Schaefer, Thomas Jerome, 26"),
 ("multilinear-representation", "fasc0b", 5, "Zhegalkin"),
 ("boolean-normal-forms", "fasc0b", 8, "disjunctive prime form"), ("boolean-normal-forms", "fasc0b", 7, "normal form"),
 ("theorem-7-1-1q", "fasc0b", 9, "prime form"), ("boolean-normal-forms", "fasc0b", 78, "Blake"),
 ("subcube", "fasc0b", 8, "implicant"), ("subcube", "fasc0b", 38, "subcube"),
 ("boolean-function-classification", "fasc0b", 33, "Table 3"),
 ("sweet-boolean-function", "fasc1b", 54, "sweet"),
 ("boolean-complexity-lower-bounds", "fasc0c", 26, "Blum"),
 ("algorithm-7-1-3b", "fasc1a", 22, "Brodal"), ("corollary-7-1-3l", "fasc1a", 22, "lg x"),
 ("fredman-willard-msb", "fasc1a", 22, "Fredman"),
 ("algorithm-7-1-3t", "fasc1a", 45, "Pitteway"), ("algorithm-7-1-3t", "fasc1a", 45, "conic"),
 ("algorithm-7-1-3r", "fasc1a", 27, "reachable"),
 ("gospers-hack", "fasc1a", 26, "HAKMEM"), ("gospers-hack", "fasc1a", 4, "Gosper"),
 ("bit-permutation-by-delta-swaps", "fasc1a", 13, "Benes"), ("permutation-network", "fasc1a", 13, "permutation networks"),
 ("permutation-network", "fasc1a", 109, "Benes, Vaclav Edvard, 13"),
 ("sideways-heap", "fasc1a", 33, "Harel"), ("sideways-heap", "fasc1a", 32, "sideways heap"),
 ("mor-mxor-instructions", "fasc1a", 50, "MXOR"), ("pixel-algebra", "fasc1a", 39, "bitmap"),
 ("pixel-algebra", "fasc1a", 40, "custer"),
 ("theorem-7-1-3p", "fasc1a", 12, "reversal"),
 ("theorem-7-1-4b", "fasc1b", 33, "hidden weighted bit"), ("theorem-7-1-4x", "fasc1b", 45, "Woelfel"),
 ("algorithm-7-1-4j", "fasc1b", 41, "sifting"), ("bdd-level-swap", "fasc1b", 41, "Rudell"),
 ("quasi-bdd", "fasc1b", 32, "QDD"), ("zead", "fasc1b", 48, "zead"), ("family-algebra", "fasc1b", 51, "families"),
 ("family-algebra", "fasc1b", 49, "ZDD"),
 ("truth-table-bead", "fasc1b", 2, "bead"), ("truth-table-bead", "fasc1b", 2, "truth table"),
 ("boolean-programming-problem", "fasc1b", 4, "linear Boolean programming"),
 ("algorithm-7-1-4u", "fasc1b", 24, "unique table"), ("bdd-melding", "fasc1b", 16, "meld"),
 ("theorem-7-1-4k", "fasc1b", 36, "permutation matri"),
 ("bdd-profile", "fasc1b", 32, "profile"),
 ("algorithm-7-1-4b", "fasc1b", 7, "Algorithm B"), ("algorithm-7-1-4c", "fasc1b", 5, "Algorithm C"),
 ("algorithm-7-1-4r", "fasc1b", 14, "Algorithm R"), ("algorithm-7-1-4s", "fasc1b", 18, "Algorithm S"),
 ("bdd-base", "fasc1b", 13, "BDD base"), ("bdd-synthesis-recursion", "fasc1b", 23, "depth-first synthesis"),
 ("branchless-computation", "fasc1a", 48, "branch"), ("corollary-7-1-1q", "fasc0b", 9, "Corollary Q"),
 ("corollary-7-1-4s", "fasc1b", 54, "Corollary S"), ("corollary-7-1-4y", "fasc1b", 47, "Corollary Y"),
 ("master-profile-chart", "fasc1b", 37, "master profile chart"), ("mmix-computer", "fasc1a", 28, "MMIX"),
 ("symmetric-boolean-function", "fasc0b", 31, "symmetric"), ("theorem-7-1-3p-prime", "fasc1a", 27, "Theorem P"),
 ("theorem-7-1-3r", "fasc1a", 25, "Theorem R"), ("theorem-7-1-3r-prime", "fasc1a", 26, "Theorem R"),
 ("theorem-7-1-3r", "fasc1a", 25, "ruler"),
 ("theorem-7-1-4j-minus", "fasc1b", 40, "Theorem J"), ("theorem-7-1-4j-plus", "fasc1b", 40, "Theorem J"),
 ("theorem-7-1-4m", "fasc1b", 12, "Theorem M"), ("theorem-7-1-4s", "fasc1b", 54, "Theorem S"),
 ("theorem-7-1-4u", "fasc1b", 32, "Theorem U"), ("theorem-7-1-4w", "fasc1b", 44, "Theorem W"),
 ("theorem-7-1-4w", "fasc1b", 44, "read-once"), ("theorem-7-1-4y", "fasc1b", 46, "Theorem Y"),
]
def fold(s):
    return re.sub(r"[^a-z0-9]", "", s.lower()).replace("c", "")
def foldpat(s):
    s = s.lower()
    for lig in ("ffi", "ffl", "fi", "fl", "ff"):
        s = s.replace(lig, "")
    return fold(s)
pages = {}
for k, (pin, off) in PINS.items():
    h = hashlib.sha256(open(os.path.join(d, k + ".ps.gz"), "rb").read()).hexdigest()
    assert h == pin, (k, h)
    pages[k] = (open(os.path.join(d, k + ".txt")).read().split("\f"), off)
n = ok = 0
for c, k, pg, pat in PROBES:
    ps, off = pages[k]
    hit = foldpat(pat) in fold(ps[pg + off])
    n += 1; ok += hit
    print(f"{'found' if hit else 'MISSING'}\t{c}\t{k} p.{pg}\t{pat}")
print(f"# {ok}/{n} probes found")
