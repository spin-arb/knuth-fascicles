"""Write data/verdicts.tsv from check A and the check-B judgements recorded below.

usage: verdicts.py data/check-a.tsv > data/verdicts.tsv
PAGE: the pf6a draft page on which this reading found each concept (pdftotext -layout of the
locally rendered, digest-checked fasc6a.ps.gz; draft page = PDF page index - 7).
JUDGE: (concept, code) -> (verdict, corrected match or '', note) for every facet that is not a
plain agree."""
import csv, sys
PAGE = {
    "algorithm-7-2-2-2a": 28, "algorithm-7-2-2-2b": 31, "algorithm-7-2-2-2c": 68,
    "algorithm-7-2-2-2d": 33, "algorithm-7-2-2-2i": 61, "algorithm-7-2-2-2l": 38,
    "algorithm-7-2-2-2x": 40, "algorithm-7-2-2-2y": 46, "autarky": 44, "clause-learning": 63,
    "clause-purging": 71, "conflict-driven-clause-learning": 62, "dpll-procedure": 32,
    "lemma-7-2-2-2b": 58, "literal-block-distance": 72, "lookahead-sat-solving": 40,
    "pure-literal": 29, "random-k-sat": 47, "resolution-refutation": 54, "resolution-rule": 54,
    "rup-certificate": 71, "sat-restarts": 75, "sat-threshold": 50, "satisfiability-problem": 28,
    "theorem-7-2-2-2b": 59, "theorem-7-2-2-2c": 52, "theorem-7-2-2-2g": 70,
    "theorem-7-2-2-2r": 56, "unit-propagation": 31, "watched-literals": 31,
}
CCS_SAT = "10010583.10010717.10010721.10010727"
HW = ("CCS's only SAT-solving concept sits under Hardware validation; Knuth's treatment is "
      "general, but the concept's own label names SAT solving, so the placement stands")
UNDER = ("under-strength rather than wrong: 68R07 is the subject class of SAT solving and "
         "contains this SAT-only notion, so broadMatch would also fit")
JUDGE = {
    ("satisfiability-problem", "68R07"): ("disagree", "broadMatch",
        "exactMatch breaks the MSC vocabulary rule (a concept is narrower than its subject "
        "class); 68R07 covers all computational aspects of satisfiability, wider than the "
        "decision problem of p.28"),
    ("sat-threshold", "68Q87"): ("disagree", "broadMatch",
        "closeMatch claims near coextension, but 68Q87 is the whole of probability in computer "
        "science, of which phase transitions are one listed topic; the k-SAT threshold of "
        "pp.50-52 is a special case"),
    ("conflict-driven-clause-learning", "68R07"): ("disagree", "broadMatch",
        "CDCL is a family of SAT solvers (p.62), as DPLL is; dpll-procedure and Algorithm C "
        "carry broadMatch to 68R07 and this record's own CCS SAT facet is broadMatch, so "
        "relatedMatch understates it"),
    ("clause-learning", "68R07"): ("agree-note", "", UNDER),
    ("unit-propagation", "68R07"): ("agree-note", "", UNDER),
    ("pure-literal", "68R07"): ("agree-note", "", UNDER),
    ("autarky", "68R07"): ("agree-note", "", UNDER),
    ("algorithm-7-2-2-2a", "68W40"): ("agree-note", "",
        "secondary: the section compares A's running time with B's and D's (pp.34-35) but "
        "proves no general analysis of A"),
    ("theorem-7-2-2-2b", "05C70"): ("agree-note", "",
        "the restricted pigeonhole axioms of p.58 take one variable per edge of a bipartite "
        "expander and say each pigeon gets an edge and no hole two: a matching statement, so "
        "relatedMatch fits; expanders themselves are 05C48, which no facet uses"),
    ("theorem-7-2-2-2c", "05C80"): ("agree-note", "",
        "the proof of p.52 runs through the implication digraph of a random 2SAT instance, a "
        "random digraph, so relatedMatch fits"),
    ("satisfiability-problem", "10003752.10003790.10003794"): ("agree-note", "",
        "SAT is one problem of automated reasoning; broadMatch fits"),
}
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
w.writerow(["concept", "scheme", "code", "match", "check_a", "page", "verdict", "new_match", "note"])
for r in rows:
    k = (r["concept"], r["code"])
    v, m, note = JUDGE.get(k, ("agree", "", ""))
    if r["code"] == CCS_SAT and v == "agree":
        v, note = "agree-note", HW
    if r["check_a"] != "ok" and v != "disagree":
        sys.exit(f"check A failed without a disagree verdict: {k}")
    w.writerow([r["concept"], r["scheme"], r["code"], r["match"], r["check_a"],
                f"pf6a:p{PAGE[r['concept']]}", v, m, note])
