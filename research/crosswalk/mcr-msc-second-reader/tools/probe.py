"""Scripted page probes: confirm that each page cited in data/facet-verdicts.tsv carries the words
the verdict relies on, in the locally rendered text of the pinned draft (a reading aid only).

usage: python3 -I tools/probe.py CACHE_DIR > data/probe.txt
CACHE_DIR holds fascNN.json from research/inventory/v1f1-mmix-draft/tools/pagetext.py, rendered
from the digest-checked PostScript; printed folios are read as in
research/inventory/missing-concept-records/tools/grep_pages.py.
"""
import json, os, re, sys

PROBES = [
    ("fasc5c", "1", r"doubly linked list"), ("fasc7a", "58", r"doubly linked lists"),
    ("fasc1a", "32", r"implicit data structures"), ("fasc5c", "53", r"heap ordered"),
    ("fasc5c", "53", r"Algorithm 5\.2\.3H"), ("fasc5c", "54", r"lower bounds for early cutoffs"),
    ("fasc9b", "1", r"involution, having order 2"), ("fasc9b", "6", r"was an involution"),
    ("fasc2b", "1", r"permutations of some given set or multiset"),
    ("fasc5c", "38", r"finding a perfect matching"), ("fasc5c", "29", r"appear in at least one option"),
    ("fasc3b", "5", r"generating functions"), ("fasc3b", "53", r"z-nomial theorem"),
    ("fasc3b", "57", r"z-nomial theorem"), ("fasc3b", "18", r"partition n into distinct parts"),
    ("fasc3b", "4", r"rim representation"), ("fasc3b", "52", r"disjoint hooks"),
    ("fasc3b", "4", r"Durfee square"), ("fasc3b", "7", r"Poisson summation formula"),
    ("fasc3b", "8", r"Rademacher formula"), ("fasc3b", "8", r"Dedekind"),
    ("fasc3b", "21", r"random partition of n"), ("fasc3b", "22", r"millionth partition"),
    ("fasc3b", "59", r"millionth"), ("fasc3b", "25", r"Bulgarian solitaire"),
    ("fasc3b", "0", r"Twelvefold Way"), ("fasc3b", "17", r"balanced"),
    ("fasc3b", "18", r"binary trees"), ("fasc3b", "52", r"preorder of the entire tree"),
    ("fasc3b", "52", r"Durfee rectangle"), ("fasc3b", "18", r"self-conjugate"),
    ("fasc3b", "19", r"joint partition"), ("fasc3b", "54", r"Ramanujan"),
    ("fasc3b", "19", r"Heine"), ("fasc3b", "19", r"sum of all positive divisors"),
    ("fasc3b", "6", r"identity of Jacobi"), ("fasc3b", "20", r"another formula that he discovered"),
    ("fasc3b", "20", r"multiple of 5"), ("fasc3b", "55", r"Dyson"),
    ("fasc3b", "6", r"Euler's summation formula"), ("fasc3b", "6", r"Mellin transforms"),
    ("fasc3b", "20", r"dilogarithm"), ("fasc3b", "56", r"Jacobi symbol"),
    ("fasc3b", "56", r"there is a polynomial"), ("fasc3a", "2", r"composition of n \+ 1"),
    ("fasc3b", "31", r"Stirling's approximation"), ("fasc3b", "56", r"Stirling's approximation"),
    ("fasc3b", "57", r"Fisher.Tippett"), ("fasc3b", "57", r"Bonferroni"),
    ("fasc3b", "12", r"limiting shape of a random partition"), ("fasc3b", "23", r"round-robin tournament"),
    ("fasc3b", "24", r"matrix \(aij \) of 0s and 1s"), ("fasc3b", "61", r"Muirhead"),
    ("fasc3b", "24", r"Binary partitions"), ("fasc3b", "24", r"commutative group"),
    ("fasc3b", "24", r"P-partitions"), ("fasc3b", "63", r"index of x1"),
    ("fasc3b", "25", r"perfect partition"), ("fasc3b", "64", r"mixed radix notation"),
    ("fasc3b", "25", r"only one solution in positive integers"),
]


def printed(p):
    if p["printed"] != "unknown":
        return p["printed"]
    lines = [x for x in p["text"].splitlines() if x.strip()]
    if len(lines) > 1 and re.match(r"^[A-Z][a-z]+ \d+, \d{4}$", lines[0]):
        m = re.match(r"^(\d+|[ivxl]+)\s", lines[1]) or re.search(r"\s(\d+|[ivxl]+)$", lines[1])
        if m:
            return m.group(1)
    return "unknown"


def main(cache):
    texts = {}
    ok = 0
    for work, pg, rx in PROBES:
        if work not in texts:
            texts[work] = json.load(open(os.path.join(cache, work + ".json")))
        hit = any(re.search(rx, re.sub(r"\s+", " ", re.sub(r"-\n", "", p["text"])), re.I)
                  for p in texts[work] if printed(p) == pg)
        ok += hit
        print(f"{'found' if hit else 'MISSING'}\t{work} p.{pg}\t{rx}")
    print(f"{ok}/{len(PROBES)} found")


if __name__ == "__main__":
    main(sys.argv[1])
