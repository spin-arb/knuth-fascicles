"""Append exercise-derived content items (and relations) to 7.2.2 concept records.

Items are written once by hand below, each located at its exercise's page with the answer page in
the evidence; this script only inserts them as TOML lines before the closing bracket of the
record's content (or relations) array. Re-running is idempotent (skips items already present).
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
EV = "sources/registry.tsv:fasc5b.ps.gz"

def ex(n, p, a):
    return f"{EV} exercise {n} p.{p}; answer p.{a}"

CONTENT = {
"n-queens-problem": [
 ("theorem", "Wraparound (toroidal) queens, where diagonals are taken modulo n, have a solution iff n is divisible by neither 2 nor 3. Necessity: summing xk + k, and then the squares of xk + k and xk - k, modulo n gives contradictions for n even and for 3 | n; sufficiency: xk = 2k mod n (1 <= k <= n, writing n for 0), and 3k mod n also works (Lucas 1882).", 27, 12, 37),
 ("theorem", "The n queens problem has a solution for every n except 2 and 3. An n-queen solution with a queen-free main diagonal yields an (n+1)-queen solution with a corner queen; combining the toroidal construction with Franel's formula xk = (n/2 + 2k - 3[2k <= n]) mod n + 1 for n mod 6 in {2,4} (1894), whose diagonals are also empty, covers every other n. Pauls (1874) had an earlier, more complicated construction.", 27, 13, 37),
 ("theorem", "Product bound Q(mn) >= Q(m) T(n), T(n) the number of toroidal n-queen solutions: an mn-queen solution is assembled blockwise from n (possibly different) m-queen solutions arranged by one toroidal n-queen solution (Rivin, Vardi and Zimmermann, AMM 101, 1994, Theorem 2).", 27, 14, 37),
 ("theorem", "Symmetry: no solution with n > 1 is symmetric under reflection; quarter-turn symmetric solutions need n mod 4 in {0,1} (non-central queens come in 4-cycles); the four queens of a tilted square can be re-tilted, so if cn of the Cn quarter-turn solutions have xk > k for k <= n/2 then Cn = 2^floor(n/4) cn (Ahrens 1910).", 27, 11, 36),
 ("theorem", "Colour parity (de Jaenisch 1862): the number of queens on white squares in a 4m-queen solution is even, since the sum of xk + k over all rows is even; every 8-queen solution has four queens of each colour. Placements of 4m queens with 3m on one colour exist for m = 4 and m = 6 but not for m = 5.", 27, 9, 36),
 ("data", "Seven nonattacking queens on 8 x 8 avoiding row r: 312, 396, 430, 458, 458, 430, 396, 312 placements for r = 1..8; avoiding both row r and column r: 40, 46, 42, 80, 80, 42, 46, 40.", 27, 6, 36),
 ("data", "Queen bees (n x n honeycomb, no two in one line), a relaxation of n queens that drops one diagonal test: H(n) for n = 0..14 is 1, 1, 1, 3, 7, 23, 83, 405, 2113, 12657, 82297, 596483, 4698655, 40071743, 367854835 (Cavenagh and Wanless 2010).", 27, 16, 37),
 ("limitation", "Whether (ln Q(n))/(n ln n) tends to a positive constant is posed as a research problem (rated HM47); Rivin, Vardi and Zimmermann observed the ratio appears to increase.", 27, 15, 37),
],
"langford-pairs": [
 ("method", "Symmetry breaking between a solution and its dual -x^R: for odd n, the value n sits in the first half (xk = n for some k <= floor(n/2)) of exactly one of the two; for even n the same test applies to n - 1. Built into Algorithm 7.2.2L with forced placements so that exactly one of each dual pair is visited.", 28, 21, 38),
 ("data", "Loose Langford pairs (the two copies of k separated by floor(3k/2) - 1 entries instead of k): 1, 1, 0, 2, 4, 20, 0, 156, 516, 2008, 0, 52536, 297800, 1767792, 0, 75678864 solutions for n = 1..16; none when n mod 4 = 3 by a parity argument; n = 15 was also shown impossible by search (397 million nodes, 9.93 gigamems).", 28, 22, 38),
 ("assumption", "In Algorithm 7.2.2L the negative sign on a second copy is what records that the entry was forced; dropping the signs breaks the retreat step L5.", 27, 17, 37),
],
"word-rectangle": [
 ("data", "5 x 6 rectangles: exactly 1618 of the 625,415 contain a repeated word. Larger: 5 x 7 and 5 x 8 examples exist, exactly two 5 x 9 rectangles, and no 5 x 10, under the section's dictionary conventions.", 28, 29, 39),
 ("data", "6 x 5 (transposed) search: profile (1, 15727, 8072679, 630967290, 90962081, 625415), average candidates per level (15727.0, 4321.6, 1749.7, 450.4, 286.0), total about 18.3 teramems.", 28, 27, 39),
 ("method", "Cell-by-cell filling (mn levels, one letter per level) with compressed tries for both row and column words, a node stored as consecutive (character, link) pairs ending in (0,0): all 5 x 6 rectangles in about 400 gigamems, 6 x 5 in about 380 (McIlroy 1975).", 28, 28, 39),
 ("data", "Symmetric word squares (rows equal columns): 541,968 of size 5 x 5 from WORDS(5757) with one compressed trie in about 120 megamems, six of them within WORDS(500); 27 also have words on both diagonals; there are 622,544 unsymmetric 5 x 5 squares. Over OSPD4, sizes 2 x 2 .. 8 x 8 give 717, 120386, 2784632, 6571160, 1117161, 13077, 6 symmetric squares and none larger.", 28, 30, 39),
 ("limitation", "Reversed ('colex') dictionaries shrink the tries (6-letter trie 6347 -> 5188 nodes, compressed 5-letter trie 63060 -> 56064) but slow the 6 x 5 search from 380 to 825 gigamems.", 28, 33, 40),
 ("history", "Word squares are ancient (the SATOR square, found at Pompeii, has fourfold symmetry); the first 6 x 6 appeared in Notes and Queries (1859, W. Winthrop); Dudeney built 7 x 7 squares from 1896; M. D. McIlroy first used computers (Word Ways 8, 1975), then double word squares (Word Ways 9, 1976).", 28, 32, 40),
],
"commafree-code": [
 ("theorem", "Block length 2: a code over m letters is a digraph with an arc a -> b per codeword ab, and it is commafree iff the digraph has no oriented path of length 3. The most arcs in an m-vertex digraph without oriented paths of length r come from layering vertices into r classes as equally as possible; for r = 3 the maximum is floor(m^2/3).", 29, 36, 41),
 ("construction", "Eastman (IEEE Trans. IT-11, 1965): for any odd block length n and any alphabet, choosing from each aperiodic cyclic class the shift found by repeatedly factoring the periodic sequence into dips (z1 >= ... >= z(k-1) < zk) and keeping only boundaries before odd-length dips gives a commafree code with one word per class, hence of maximum size. Each round at least triples substring length, so at most floor(log3 n) rounds; the bound is attained by binary words built as a(e+1) = a(e)a(e)b(e), b(e+1) = a(e)b(e)b(e). The answer implements it as Algorithm O; Scholtz (IT-15, 1969) characterised the same codewords differently.", 29, 37, 41),
 ("data", "Binary commafree codes with one codeword per aperiodic cyclic class exist for all odd n (Eastman) and for n = 2, 4, 6, 8, 10 (Niho 1973 for 10), but not for n = 12: encoded in CNF (4020 variables, 175 million clauses), split into seven subproblems and refuted by Algorithm 7.2.2.2C in about 86 teramems (n = 10: 990 variables, 8.6 million clauses, 10.5 gigamems). The maximum size for n = 12 is unknown.", 30, 46, 43),
 ("data", "Maximum four-letter commafree codes up to permuting letters and left-right reflection: m = 2, 28 codes of size 3 in 8 classes; m = 3, 144 codes of size 18 in 12 classes; m = 4, 2304 codes of size 57 in 48 classes. Algorithm 7.2.2C finds half of each count (those containing 0001 or 0010).", 30, 47, 43),
 ("limitation", "Open: the maximum size of a four-letter commafree code on 5 letters (Algorithm 7.2.2C too slow on one machine), and of a six-letter code on 3 letters, where a SAT solver shows the class bound of 116 is not attained.", 30, 48, 44),
],
"backtrack-cost-estimation": [
 ("formula", "Profile estimation: E(D1 D2 ... Dl) equals the number of nodes at depth l of the search tree (Knuth's level l+1), so one random probe gives unbiased estimates of the whole profile.", 30, 50, 44),
 ("formula", "Martingale view of Theorem 7.2.2E: Z0 = C(), Z(l+1) = c() + D1 c(X1) + ... + D1...Dl c(X1...Xl) + D1...D(l+1) C(X1...X(l+1)); each Zl has expectation C().", 30, 51, 44),
 ("theorem", "Nonuniform branching (importance sampling): if child yi is chosen with any positive probability p(yi) depending on the path so far, replacing D <- D d by D <- D / p(I) keeps S unbiased; if all costs are positive, p proportional to the child's subtree cost C(child) / (C(parent) - c(parent)) makes S exact (zero variance), which is unattainable in practice but shows which biases reduce variance.", 31, 54, 45),
 ("theorem", "If the probe can end at M leaves with final degree products D(1), ..., D(M), then their geometric mean is at least M (the bound follows from nonnegativity of the Kullback-Leibler divergence of the leaf distribution from uniform).", 31, 57, 45),
 ("limitation", "On the binomial tree (Pl = 'x1 > ... > xl', Dk = {1..n}, 2^n nodes) the probe's depth behaves like the number of heads among independent coins with probabilities 1/k, so the estimate is quasi-surely below exp((ln n)^2 ln ln n): typical estimates are drastically low.", 30, 52, 44),
 ("method", "Exact quality assessment: one full backtrack can compute the minimum, maximum, mean and variance of the estimator S, via recursive formulas for the subtree extremes m(), M() and second moment, kept in per-level arrays.", 30, 53, 44),
 ("method", "Searches with lookahead and dynamic ordering (as in Algorithm 7.2.2C) are better estimated as sequences of binary include/exclude branches on the chosen candidate, giving less weight to the include branch when that candidate eliminates many others.", 31, 56, 45),
 ("method", "Counting simple s-t paths by random walks that never dead-end: maintain for every unused vertex its shortest distance to t through unused vertices and step only to finite-distance vertices; when a vertex joins the path, a two-phase update first marks the vertices whose every route to t used it, then repairs their distances from a distance-ordered queue of unaffected neighbours. Weighting moves by 1 + DIST(v)^2 improved the king-path estimates (exercise 60).", 31, 58, 45),
 ("data", "Variance can dominate: for self-avoiding up/down/right paths across an m x n grid the probe has E D = m^(n-1) but E D^2 = Theta(rho_m^n) with rho_m = 2m + O(1); the generating function of E D^2 over n is rational, e.g. (z + z^2)/(1 - 9z - 6z^2) for m = 3, with numerators and denominators obeying a recurrence in m (Bousquet-Melou, Combinatorics, Probability and Computing 23, 2014).", 32, 70, 49),
 ("example", "Using the estimator as a proof tool: Cayley's sequence Pn (x1 = 1, 1 <= x(k+1) <= 2xk; 1, 2, 6, 26, 166, 1626, ...; also profiles of binary trees of height n and binary partitions of 2^n - 1) satisfies Pn >= 2^C(n,2)/(n-1)!, by lower-bounding the product of degrees along a random path; Pn itself is computable exactly by a joint recurrence in O(n^5) bit operations.", 31, 61, 46),
],
"backtrack-tree": [
 ("theorem", "Every finite tree is the backtrack tree of some choice of domains and cutoff properties: take Dk = {1, ..., maximum degree at level k-1} and let Pl hold exactly when x1.x2....xl is a node label in the tree's Dewey decimal notation.", 27, 3, 36),
],
"backtracking": [
 ("construction", "Encodings of 7.2.1's patterns: permutations Dk = {1..n}, Pl = all distinct; combinations of n out of N, Dk = {1..N+1-k}, Pl = 'x1 > ... > xl'; set partitions as restricted growth strings, Dk = {0..k-1}, Pl = each new value at most one more than the previous maximum; nested parentheses by the positions of left parentheses, Dk = {1..2k-1}, increasing.", 27, 1, 36),
 ("method", "Recursive form try(l): visit if l > n, else for each x in Dl satisfying Pl call try(l+1). Knuth prefers the iterative Algorithm 7.2.2B because efficiency comes from explicit updating and downdating of auxiliary data at level changes, which recursion hides.", 27, 5, 36),
 ("example", "Factoring by hand: a four-disk rotating sum puzzle (Fool's Disk) splits into successive conditions on ray sums, reducing 8^3 trials to 2^3 + 2^3 + 2^3; a nine-card sum puzzle (Royal Aquarium Thirteen) is solved through its mod-2 image and row/column symmetries.", 32, 66, 47),
 ("example", "Self-referential questionnaire (D. R. Woods' twenty questions): each answer constrains a Boolean grading; backtracking with simple propagation and deferred checking of hard questions proves no perfect score in 52,859 nodes (3.4 megamems) and finds the three score-19 answer lists.", 33, 71, 49),
 ("example", "Generating all n-vertex connected subsets containing v (Algorithm R in the answer): extends a canonical breadth-first listing, using per-vertex tag counts so that rejected vertices stay excluded until an earlier decision changes; run from each vertex in turn (excluding earlier vertices) it counts the connected n-cell subsets of the n x n grid, i.e. n-omino placements: 1, 4, 22, 113, 571, 2816, 13616, 64678, 302574 for n = 1..9.", 34, 75, 51),
 ("example", "Counting playable pipe-organ sounds: the pipe functions are monotone in the console inputs (usable as cutoffs), couplers can be simulated, and the problem factors into three independent divisions whose generating functions multiply, Q(z) = P(z) S(z) G(z); e.g. Q1 = 700 of 812 single pipes, Q811 = 12.", 35, 79, 52),
],
"reversible-memory-stack": [
 ("method", "Stamp overflow: if bumping the stamp sigma wraps to zero, reset every STAMP entry to 0 and set sigma <- 1 (resetting to -1 with sigma = 0 can fail later).", 30, 43, 42),
],
"dynamic-variable-ordering": [
 ("method", "Refinement in Algorithm 7.2.2C: among classes tied at more than one remaining candidate, prefer the candidate that would eliminate the most others through the poison list ('max kill'); experiments show it slightly beats choosing by remaining count alone.", 30, 44, 42),
],
}

RELATIONS = {
 "commafree-code": [("reduces-to", "satisfiability-problem", "pf5b:7.2.2 exercise 46, answer p.43: the one-word-per-class question is encoded in CNF and given to Algorithm 7.2.2.2C (sources/registry.tsv:fasc5b.ps.gz)")],
 "backtrack-cost-estimation": [("applied-to", "n-queens-problem", "pf5b:7.2.2 pp.18-20 and exercise 6 (sources/registry.tsv:fasc5b.ps.gz)"),
                               ("requires", "theorem-7-2-2e", "pf5b:7.2.2 p.20 and exercises 51, 54-55, 61 (sources/registry.tsv:fasc5b.ps.gz)")],
 "backtracking": [("applied-to", "polyomino", "pf5b:7.2.2 exercise 76, answer p.52: connected-subset generation counts polyomino placements (sources/registry.tsv:fasc5b.ps.gz)")],
}

def toml_str(s):
    return json.dumps(s, ensure_ascii=False)

def insert(text, array, lines):
    m = re.search(rf"^{array} = \[\n(.*?)^\]\n", text, re.S | re.M)
    if not m:
        sys.exit(f"no {array} array")
    body = m.group(1)
    new = "".join(l + "\n" for l in lines if l not in body)
    return text[: m.end(1)] + new + text[m.end(1):]

for cid, items in CONTENT.items():
    p = ROOT / "inventory/concepts" / f"{cid}.toml"
    t = p.read_text()
    lines = [f'  {{ kind = "{k}", text = {toml_str(tx)}, at = "pf5b:p{pg}", standing = "observed", evidence = "{ex(n, pg, a)}" }},' for k, tx, pg, n, a in items]
    t = insert(t, "content", lines)
    for rel, to, ev in RELATIONS.get(cid, []):
        t = insert(t, "relations", [f'  {{ rel = "{rel}", to = "{to}", standing = "observed", evidence = {toml_str(ev)} }},'])
    p.write_text(t)
for cid in RELATIONS:
    if cid not in CONTENT:
        sys.exit("relation-only record not handled: " + cid)
print("ok")
