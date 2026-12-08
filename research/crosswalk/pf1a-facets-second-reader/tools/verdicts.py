"""Assemble data/facet-verdicts.tsv from this reader's per-record basis and per-facet judgements.

usage: python3 -I tools/verdicts.py REPO > data/facet-verdicts.tsv
The basis table (data/basis.tsv) gives, per concept record, the draft page(s) read and what they say
the concept is; JUDGE below holds the facet-specific notes and the disagreements. Every other facet
was read against its record's basis and agreed.
"""
import csv, os, sys, tomllib

JUDGE = {
    # (concept, code): (verdict, page or "", note)
    ("two-adic-integers", "11E95"): ("disagree", "p.2", "11E95 'p-adic theory' sits under 11Exx 'Forms and linear algebraic groups' (the p-adic theory of quadratic forms); p.2 uses 2-adic integers as infinite bit strings for bitwise operations and says nothing about forms"),
    ("two-adic-integers", "11D88"): ("disagree", "p.2", "11D88 'p-adic and power series fields' sits under 11Dxx 'Diophantine equations'; p.2 concerns no Diophantine equation"),
    ("basic-ram", "68Q06"): ("agree", "p.26", "the basic RAM is introduced to carry the broadword-chain (circuit-like) lower bounds over to programs; association only, and 68Q04 'Classical models of computation' would also fit (not added)"),
    ("lemma-7-1-3b", "10003752.10003809.10010055.10010058"): ("agree", "p.25", "Lemma B is a counting lower-bound tool; CCS files its only 'Lower bounds and information complexity' class under streaming and sublinear algorithms, so the match is association only"),
    ("algorithm-7-1-3v", "Q4312352"): ("agree", "p.34", "the item is the nearest (lowest) common ancestor concept, whose article covers the problem and its algorithms including Schieber-Vishkin; broader than Algorithm V"),
    ("algorithm-7-1-3v", "en:Lowest_common_ancestor"): ("agree", "p.34", "article on the nearest (lowest) common ancestor problem and its algorithms; broader than Algorithm V"),
    ("negafibonacci-number-system", "A215023"): ("agree", "p.36", "A215023 lists the representations of the negative integers -n; the system on pp.36-37 represents every integer, so the entry is one half of it (closeMatch, as recorded)"),
    ("negafibonacci-number-system", "A215022"): ("agree", "p.36", "A215022 lists the negaFibonacci representation codes of n >= 0, the system's values on the nonnegative integers"),
    ("range-minimum-query", "Q5047286"): ("agree", "p.95", "answer 150 reduces RMQ to nearest common ancestors in the binary search tree built from the keys sorted by value, i.e. the Cartesian tree"),
    ("range-minimum-query", "en:Cartesian_tree"): ("agree", "p.95", "answer 150's tree is the Cartesian tree of the array"),
    ("minimal-excludant", "Q1687147"): ("agree", "p.52, p.71", "exercise 8 expresses nim sums through mex (the Sprague-Grundy rule); Sprague and Grundy are credited in the answers (p.71)"),
    ("minimal-excludant", "en:Sprague–Grundy_theorem"): ("agree", "p.52, p.71", "the Sprague-Grundy rule of exercise 8, credited on p.71"),
    ("nim", "Q1687147"): ("agree", "p.52, p.71", "Nim positions valued by nim sums and mex, the Sprague-Grundy theory (p.71)"),
    ("nim", "en:Sprague–Grundy_theorem"): ("agree", "p.52, p.71", "Nim positions valued by nim sums and mex, the Sprague-Grundy theory (p.71)"),
    ("perfect-shuffle", "A000695"): ("agree", "p.16", "x zip 0 spreads the bits of x into even positions, giving exactly the sums of distinct powers of 4; association only"),
    ("perfect-shuffle", "Q28405345"): ("agree", "p.16", "x zip 0 gives the Moser-de Bruijn numbers; association only"),
    ("perfect-shuffle", "en:Moser–de_Bruijn_sequence"): ("agree", "p.16", "x zip 0 gives the Moser-de Bruijn numbers; association only"),
    ("perfect-shuffle", "Q135766"): ("agree", "p.16", "bit interleaving for 2-dimensional data is the Z-order (Morton) code"),
    ("perfect-shuffle", "en:Z-order_curve"): ("agree", "p.16", "bit interleaving for 2-dimensional data is the Z-order (Morton) code"),
    ("mor-mxor-instructions", "12E20"): ("agree", "p.50", "XOR and MXOR directly implement addition and multiplication in a finite field of 2^k elements, k <= 8 (exercise 1.3.1-37)"),
    ("zero-byte-test", "68P10"): ("agree", "p.20", "the test serves to search a long string for the first appearance of a byte value"),
    ("edge-parity-filling", "Q260928"): ("agree", "p.44", "the Jordan curve theorem is cited where pixel edges and inside/outside are introduced; association only"),
    ("edge-parity-filling", "en:Jordan_curve_theorem"): ("agree", "p.44", "the Jordan curve theorem is cited where pixel edges and inside/outside are introduced; association only"),
    ("cellular-automaton-3x3", "Q244615"): ("agree", "p.40", "Conway's Life appears as an instance of the 3x3 automata"),
    ("cellular-automaton-3x3", "en:Conway's_Game_of_Life"): ("agree", "p.40", "Conway's Life appears as an instance of the 3x3 automata"),
    ("squine", "Q214728"): ("agree", "p.48", "squines are 'quadratic Bezier splines', a special case of Bezier curves"),
    ("squine", "en:Bézier_curve"): ("agree", "p.48", "squines are 'quadratic Bezier splines', a special case of Bezier curves"),
    ("nearest-common-ancestor-problem", "Q4312352"): ("agree", "p.33", "the same problem under its other name (lowest common ancestor)"),
    ("nearest-common-ancestor-problem", "en:Lowest_common_ancestor"): ("agree", "p.33", "the same problem under its other name (lowest common ancestor)"),
}

def main(repo):
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    basis = {r[0]: (r[1], r[2]) for r in csv.reader(open(os.path.join(here, "data/basis.tsv")), delimiter="\t")}
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["concept", "scheme", "code", "match", "verdict", "page", "note"])
    used = set()
    for f in open(os.path.join(here, "data/population.txt")).read().split():
        d = tomllib.load(open(os.path.join(repo, f), "rb"))
        for x in d["facets"]:
            if x["standing"] != "provisional":
                continue
            k = (d["id"], x["code"])
            if k in JUDGE:
                v, pg, note = JUDGE[k]; used.add(k)
            else:
                v, (pg, note) = "agree", basis[d["id"]]
            w.writerow([d["id"], x["scheme"], x["code"], x["match"], v, pg or basis[d["id"]][0], note])
    assert used == set(JUDGE), set(JUDGE) - used

if __name__ == "__main__":
    main(sys.argv[1])
