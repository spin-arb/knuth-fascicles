#!/usr/bin/env python3
"""Write the pf6a 7.2.2.2 pp.1-26 concept records and their unit-list entries.

Usage (repository root): python3 -I research/inventory/pf6a-sat-applications/tools/write_records.py
New records are written whole; existing records gain content items and locators by text edits.
Frozen rule: ../LOG.md. Content is our own wording of facts located on the cited pages.
"""
import csv, os, re, tomllib

HERE = "research/inventory/pf6a-sat-applications"
SRC = "sources/registry.tsv:fasc6a.ps.gz"
MSC = "read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement"
CCS = "read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement"
WQS = f"Wikidata Query Service 2026-12-08 ({HERE}/data/wqs-20261208.json)"
MSCL, CCSL = {}, {}


def q(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'


def c(kind, page, text):
    return {"kind": kind, "page": page, "text": text}


def msc(code, match):
    return ("msc2020", code, match, f"code and label '{MSCL[code]}' {MSC}")


def ccs(code, match):
    return ("acm-ccs-2012", code, match, f"concept '{CCSL[code]}' {CCS}")


def wd(qid, label, match, note=""):
    return ("wikidata", qid, match, f"Wikidata item '{label}' (enwiki sitelink by title) read through the {WQS}; match strength is a classification judgement{note}")


def load_authorities():
    for row in csv.reader(open("/tmp/wd/msc.csv", encoding="latin-1"), delimiter="\t"):
        if row:
            MSCL[row[0]] = row[1]
    x = open("/tmp/wd/ccs.xml", encoding="utf-8").read()
    lab, par = {}, {}
    for cid, body in re.findall(r'<skos:Concept rdf:about="([^"]+)">(.*?)</skos:Concept>', x, re.S):
        m = re.search(r'<skos:prefLabel[^>]*>([^<]+)<', body)
        lab[cid] = m.group(1) if m else "?"
        b = re.search(r'<skos:broader rdf:resource="([^"]+)"', body)
        par[cid] = b.group(1) if b else None
    for cid in lab:
        p, k = [], cid
        while k:
            p.append(lab.get(k, "?")); k = par.get(k)
        CCSL[cid] = " → ".join(reversed(p))


load_authorities()
NEW = {}

NEW["rivest-clauses"] = dict(
    label="Rivest's clauses R and R' (SAT test cases)", aliases=["R", "R'"], type="mathematical-object",
    summary="Eight ternary clauses on four variables, one per block of Rivest's associative block design, that are jointly unsatisfiable; dropping any one leaves seven clauses with an essentially unique solution. Section 7.2.2.2's running small test case.",
    content=[
        c("definition", 4, "R consists of the eight clauses 12~3, 23~4, 341, 4~12, ~1~23, ~2~34, ~3~4~1, ~41~2 on variables 1-4 (eq. (6)); R' is its first seven clauses (eq. (7))."),
        c("theorem", 4, "R is unsatisfiable. R' is satisfied exactly when x4 = 1, x1 = 0, x2 = 1 (the complements of the omitted clause ~41~2), with x3 free."),
        c("theorem", 4, "R is invariant under the cyclic literal permutation 1 -> 2 -> 3 -> 4 -> ~1 -> ~2 -> ~3 -> ~4 -> 1, so omitting any one clause gives a problem equivalent to R'."),
        c("history", 4, "Named for R. L. Rivest: the clauses come from his associative block design, eq. 6.5-(13)."),
    ],
    relations=[("exemplifies", "satisfiability-problem", "observed", "pf6a p.4")],
    facets=[msc("68R07", "relatedMatch"), msc("05B05", "relatedMatch")],
)

NEW["van-der-waerden-number"] = dict(
    label="Van der Waerden numbers W(j,k) and the clauses waerden(j,k;n)", aliases=["W(j,k)", "waerden(j,k;n)", "van der Waerden clauses"],
    type="mathematical-object",
    summary="W(j,k) is the least n such that every binary string of length n has j equally spaced 0s or k equally spaced 1s; the monotone clause family waerden(j,k;n) is satisfiable iff n < W(j,k), a standard SAT benchmark used to compute these numbers.",
    content=[
        c("example", 4, "Binary strings x1...x8 with no three equally spaced equal bits: exactly six (00110011, 01011010, 01100110, 10011001, 10100101, 11001100), none extendable to length 9; so every string of length 9 has three equally spaced 0s or 1s."),
        c("construction", 4, "waerden(j,k;n) (eq. (10)): for every arithmetic progression i, i+d, ..., i+(j-1)d inside [1,n] a positive clause on those j variables, and for every progression of length k a negative clause on its k variables; waerden(3,3;9) is the 32 clauses of (9)."),
        c("definition", 4, "W(j,k) is the least n with waerden(j,k;n) unsatisfiable; van der Waerden's theorem (exercise 2.3.4.3-6) gives the b-ary generalisation W(k0,...,k(b-1)) for strings over b digits."),
        c("theorem", 5, "waerden(j,k;n) is satisfiable iff n < W(j,k); W(1,k) = k and W(2,k) = 2k - [k even]."),
        c("data", 5, "Known values: W(3,k) for k = 3..19 is 9, 18, 22, 32, 46, 58, 77, 97, 114, 135, 160, 186, 218, 238, 279, 312, 349; W(4,k) for k = 3..9 is 18, 35, 55, 73, 109, 146, 309; W(5,k) for k = 3..7 is 22, 55, 178, 206, 260; W(6,k) for k = 3..6 is 32, 73, 206, 1132; the rest unknown."),
        c("data", 5, "SAT-derived lower bounds W(3,k) >= 389, 416, 464, 516, 593, 656, 727, 770, 827, 868, 903 for k = 20..30 (possibly exact); they refute the guess W(3,k) < k^2 for k > 4."),
        c("theorem", 5, "Every clause of waerden(j,k;n) is monotone (all literals of one sign), but monotonicity does not make SAT easier: any clause set converts to an equivalent monotone one (exercise 10)."),
        c("history", 5, "V. Chvatal began the computation of W(j,k) (all j+k <= 9 and W(3,7), 1970); most large table entries are by SAT solvers (M. Kouril and J. L. Paul 2008; M. Kouril 2012); the k = 20..30 bounds are by T. Ahmed, O. Kullmann and H. Snevily (2014)."),
    ],
    relations=[("reduces-to", "satisfiability-problem", "observed", "pf6a pp.4-5: waerden(j,k;n) encodes the existence question as SAT")],
    facets=[msc("05D10", "broadMatch"), msc("11B25", "relatedMatch"), msc("68R07", "relatedMatch"),
            wd("Q7913892", "Van der Waerden number", "closeMatch", "; the record also holds the clause family, so closeMatch rather than exactMatch"),
            ("oeis", "A171081", "narrowMatch", f"OEIS A171081 'Van der Waerden numbers w(3, n)' (offset 3) found by a data search 2026-12-08 ({HERE}/data/oeis-search-w3k-20261208.json): data 9,18,22,...,312,349 equal the W(3,k) row printed on pf6a p.5; its references cite Knuth, Satisfiability, Fascicle 6, page 5; narrowMatch because the sequence is the j = 3 row only; match strength is a classification judgement")],
)

NEW["langford-clauses"] = dict(
    label="Langford clauses langford(n) and langford'(n)", aliases=["langford(n)", "langford'(n)"], type="problem",
    summary="The SAT encoding of the exact cover formulation of Langford pairs: one variable per option, and for each item a clause set saying exactly one chosen option covers it; langford'(n) uses a compact at-most-one encoding with auxiliary variables.",
    content=[
        c("construction", 5, "Exact cover to SAT: a Boolean variable per row ('select row j'); each column becomes S1 of the variables of the rows containing it. For Langford pairs of order 3, rows (11) d_i s_j s_k (digit i in slots j and k; 8 rows, 'd3s2s6' dropped by left-right symmetry) give the nine constraints (12)."),
        c("formula", 6, "S1(y1,...,yp) as 1 + C(p,2) clauses: one clause y1 v ... v yp plus a binary clause ~yj v ~yk for every pair (eq. (13)); applied to (12) it gives the 32 clauses langford(3) of (14), only 30 distinct."),
        c("example", 6, "Unit propagation solves langford(3): the unit clause 8 forces x8 = 1, binary clauses then clear rows 1, 3, 5, 6, the ternary clause forces x7, then x4 = 0 and x2 = 1; rows 8, 7, 2 give the pairing 312132."),
        c("theorem", 6, "langford(n) (defined in exercise 13) is satisfiable iff n mod 4 is 0 or 3 (exercise 7-1)."),
        c("construction", 6, "An alternative S1 encoding with floor((p-3)/2) new variables needs only 3p - 5 clauses (exercise 12); with p = 5 it uses one new variable t and ten clauses. Langford pairs encoded that way are langford'(n); which family solvers prefer is answered later in the section."),
    ],
    relations=[("reduces-to", "satisfiability-problem", "observed", "pf6a pp.5-6"),
               ("requires", "langford-pairs", "observed", "pf6a p.5"),
               ("requires", "exact-cover-problem", "observed", "pf6a p.5"),
               ("requires", "symmetric-boolean-function", "observed", "pf6a p.6: S1 is the symmetric function [y1+...+yp = 1]"),
               ("requires", "cardinality-constraint-clauses", "provisional", "judgement: (13) and the 3p-5 encoding are the at-most-one/exactly-one cases of the cardinality encodings")],
    facets=[msc("68R07", "broadMatch"), msc("05B40", "relatedMatch"), msc("00A08", "relatedMatch")],
)

NEW["cardinality-constraint-clauses"] = dict(
    label="Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)", aliases=["at-most-r clauses", "sequential counter encoding", "totalizer encoding"], type="technique",
    summary="Clause encodings of x1+...+xn <= r (and hence >= r and = r): the pairwise at-most-one clauses, C. Sinz's sequential-counter clauses with (n-r)r auxiliary variables, and O. Bailleux and Y. Boufkhad's binary-tree (totalizer) clauses, which Knuth reports as even better.",
    content=[
        c("formula", 6, "At most one: the binary clauses ~yj v ~yk for all pairs (the second part of (13)); for graph colouring these are the optional 'exclusion clauses' (17)."),
        c("limitation", 7, "Forbidding every r+1-subset directly is hopeless: limiting one colour of the 110-region McGregor map to 7 regions that way needs C(110,8) = 409,705,619,895 clauses (74,792,876,790 even if only independent 8-sets are used)."),
        c("construction", 8, "Sinz (2005): new variables s_j^k (1 <= j <= n-r, 1 <= k <= r) and the (n-r-1)r + (n-r)(r+1) clauses (18) ~s_j^k v s_{j+1}^k and (19) ~x_{j+k} v ~s_j^k v s_j^{k+1} (dropping ~s_j^0 and s_j^{r+1}); the result is satisfiable iff F is satisfiable with x1+...+xn <= r (exercise 26)."),
        c("construction", 8, "Bailleux and Boufkhad (2003): a complete binary tree with internal nodes 1..n-1 and leaves n..2n-1 (children 2k, 2k+1); variables b_j^k for 1 < k < n, 1 <= j <= t_k, where t_k = min(r, leaves below k) and b_1^k = x_{k-n+1} at leaves; clauses (20) ~b_i^{2k} v ~b_j^{2k+1} v b_{i+j}^k for 1 <= i+j <= t_k + 1, and (21) ~b_i^2 v ~b_j^3 for i + j = r + 1 (literals ~b_0 and b_{r+1} omitted); explained in exercise 27."),
        c("data", 8, "Limiting one colour of McGregor's graph (n = 110) to at most r = 7 regions: Sinz's clauses add 1538 clauses in 721 new variables; Bailleux-Boufkhad add 1216 clauses in 399 new variables."),
        c("formula", 8, "At least r reduces to at most n - r on the complemented variables; equality x1+...+xn = r is exercise 30."),
        c("example", 18, "The binary-tree idea behind (20)-(21) also encodes Life's transition rule with about 63 clauses of size <= 3 and about 14 auxiliary variables per cell, sharing partial neighbour sums (exercise 65)."),
        c("history", 26, "Bailleux and Boufkhad devised (20)-(21) to apply SAT solvers to digital tomography, whose instances consist entirely of cardinality constraints."),
    ],
    relations=[("applied-to", "satisfiability-problem", "observed", "pf6a p.8"),
               ("requires", "symmetric-boolean-function", "observed", "pf6a p.8: S_r threshold functions"),
               ("applied-to", "graph-coloring-clauses", "observed", "pf6a p.8: McGregor colour-count limit"),
               ("applied-to", "digital-tomography", "observed", "pf6a p.26")],
    facets=[msc("68R07", "broadMatch"), msc("94C11", "relatedMatch"),
            ccs("10010583.10010717.10010721.10010727", "relatedMatch")],
)

NEW["graph-coloring-clauses"] = dict(
    label="Graph colouring as SAT", aliases=["coloring clauses"], type="technique",
    summary="Encode d-colourability of a graph with nd variables v_j ('vertex v has colour j'): a clause per vertex requiring some colour and a binary clause per edge and colour forbidding equal colours; at-most-one-colour clauses are optional.",
    content=[
        c("construction", 6, "Variables v_j for v in V and 1 <= j <= d; clauses (15) v_1 v ... v v_d for every vertex and (16) ~u_j v ~v_j for every edge u - v and every colour j."),
        c("formula", 6, "The n C(d,2) exclusion clauses (17) ~v_i v ~v_j are optional: a solution giving v several colours yields several legal colourings (exercise 14)."),
        c("data", 7, "McGregor's graph of order 10 (110 vertices, 324 edges) with d = 4 gives 110 + 4*324 = 1406 clauses on 440 variables, quickly solved by a modern SAT solver."),
        c("example", 7, "Extra constraints extend the encoding, e.g. bounding how many regions receive one colour (Bryant 2010; exercise 17), using cardinality-constraint clauses."),
    ],
    relations=[("applied-to", "graph-coloring", "observed", "pf6a p.6"),
               ("reduces-to", "satisfiability-problem", "observed", "pf6a p.6")],
    facets=[msc("05C15", "broadMatch"), msc("68R07", "broadMatch"),
            ccs("10002950.10003624.10003633.10003639", "broadMatch")],
)

NEW["mcgregor-graph"] = dict(
    label="McGregor graph (map of Gardner's 1975 April Fool hoax)", aliases=["McGregor map"], type="mathematical-object",
    summary="A planar map (Fig. 33) that Martin Gardner's April 1975 column claimed needs five colours; it is 4-colourable, and SAT solvers found a 4-colouring using one colour only 7 times.",
    content=[
        c("definition", 7, "Fig. 33: the McGregor graph of order 10, regions labelled by two-digit hexadecimal codes; 110 vertices (regions) and 324 edges (adjacencies)."),
        c("history", 7, "Martin Gardner, Scientific American 232,4 (April 1975), 126-130, reported that the map needs five colours, refuting the four-colour conjecture, among other spoof 'discoveries' of 1974; it was an April Fool, and the Four Color Theorem was proved in 1976."),
        c("theorem", 7, "The map is 4-colourable (a colouring is in answer 18). R. Bryant found in 2010 a 4-colouring in which one colour is used only 7 times; it is unique and yields an explicit 4-colouring of the McGregor graphs of every order n >= 3 (exercises 17, 18)."),
        c("data", 7, "Colouring clauses (15)-(16) with d = 4: 1406 clauses on 440 variables. C(110,8) = 409,705,619,895 eight-region subsets, of which 74,792,876,790 are independent sets."),
    ],
    relations=[("exemplifies", "graph-coloring", "observed", "pf6a p.7"),
               ("exemplifies", "graph-coloring-clauses", "observed", "pf6a p.7")],
    facets=[msc("05C15", "broadMatch"), msc("05C10", "relatedMatch"), msc("00A08", "relatedMatch")],
)

NEW["tseytin-encoding"] = dict(
    label="Tseytin encoding of a Boolean chain", aliases=["Tseytin transformation", "Tseitin encoding"], type="technique",
    summary="Turn each step t <- u op v of a Boolean chain into a few clauses that force t to equal u op v, so any circuit becomes an equisatisfiable CNF of linear size without multiplying out.",
    content=[
        c("formula", 9, "Rules (24): t <- u AND v becomes (u v ~t)(v v ~t)(~u v ~v v t); t <- u OR v becomes (~u v t)(~v v t)(u v v v ~t); t <- u XOR v becomes the four clauses excluding the four wrong values of (u, v, t)."),
        c("example", 9, "The 15-step chain (23) for 2-bit by 3-bit multiplication (ten ANDs, four XORs, one OR) expands to 49 clauses; five unit clauses fix z."),
        c("cost", 9, "m-bit by n-bit factorization this way needs fewer than 6mn variables and fewer than 20mn clauses, each of length at most 3."),
        c("history", 9, "Named after Gregory Tseytin (1966); M. Davis and H. Putnam (1958) already observed that systems of formulas can be put into conjunctive normal form piece by piece."),
        c("construction", 17, "Bounded model checking uses Tseytin-style auxiliary variables y1..yq to write a transition relation T(X, X') as clauses."),
    ],
    relations=[("requires", "boolean-chain", "observed", "pf6a p.9"),
               ("applied-to", "satisfiability-problem", "observed", "pf6a p.9"),
               ("requires", "boolean-normal-forms", "provisional", "judgement: the output is a conjunctive normal form (pf6a p.9 epigraph and text)")],
    facets=[msc("03B05", "relatedMatch"), msc("94C11", "relatedMatch"), msc("68R07", "broadMatch"),
            wd("Q2315059", "Tseytin transformation", "exactMatch")],
)

NEW["factoring-clauses"] = dict(
    label="Factoring as SAT (factor_fifo, factor_lifo, factor_rand)", aliases=["factor_fifo(m,n,z)", "factor_lifo(m,n,z)", "factor_rand(m,n,z,s)"], type="problem",
    summary="Clauses asking whether a given (m+n)-bit z is a product of an m-bit and an n-bit number, built from a Dadda-style multiplier chain via Tseytin encoding; Knuth's benchmark families differ only in which bits are added first.",
    content=[
        c("definition", 8, "Given z = (z_{m+n}...z1)_2, decide whether z = x*y with x of m bits and y of n bits; for m = 2, n = 3 the long-multiplication relations (22) are satisfiable for z = 21 and unsatisfiable for z = 19."),
        c("construction", 9, "Napier-Dadda scheme: put each product bit x_i AND y_j into bin[i+j] (bin sizes 0, 1, 2, ..., m, ..., m, ..., 2, 1 with n-m+1 copies of m when m <= n); process bins upward, outputting a single bit, half-adding two, or full-adding any three (sum back in bin[k], carry to bin[k+1]) until one bit remains (exercise 41 counts the work)."),
        c("definition", 10, "factor_fifo(m,n,z), factor_lifo(m,n,z) and factor_rand(m,n,z,s) take the three bits of each full adder first-in-first-out (bin as a queue), last-in-first-out (as a stack), or at random with seed s."),
        c("limitation", 10, "Factoring by SAT uses no number theory (no gcds, no Fermat), so it cannot compete with Section 4.5.4's methods; its value is that the clauses combine freely with other constraints."),
        c("history", 9, "The bin scheme goes back to John Napier's Rabdologiae (Edinburgh, 1617), pp.137-143, as modernised by Luigi Dadda, Alta Frequenza 34 (1964), 349-356."),
    ],
    relations=[("reduces-to", "satisfiability-problem", "observed", "pf6a pp.8-10"),
               ("requires", "tseytin-encoding", "observed", "pf6a p.9"),
               ("requires", "boolean-chain", "observed", "pf6a p.9")],
    facets=[msc("11Y05", "relatedMatch"), msc("68R07", "broadMatch"),
            wd("Q5207932", "Dadda multiplier", "relatedMatch", "; related: the record's bin scheme is Dadda's multiplier")],
)

NEW["stuck-at-fault-testing"] = dict(
    label="Single-stuck-at fault testing by SAT (ATPG)", aliases=["single-stuck-at fault", "automatic test pattern generation", "ATPG"], type="problem",
    summary="Find input patterns that reveal every detectable single-stuck-at fault of a circuit: random biased patterns catch most faults cheaply, and SAT on a good copy plus a faulty copy (with Larrabee's active-path variables) finds the rest or proves them undetectable.",
    content=[
        c("definition", 10, "A single-stuck-at fault: one wire of a circuit has a constant output; a circuit with w wires has 2w such faults. A circuit with m outputs, n inputs and g two-input gates has g + m - n fanout gates and 3g + 2m - n wires (exercise 47)."),
        c("example", 10, "Fig. 34, the circuit of chain (23): 15 AND/OR/XOR gates, 15 fanout gates, 50 wires. Table 1 simulates input x = 3, y = 6 (z = 18) bitwise under each of the 100 single faults."),
        c("data", 12, "The Table 1 pattern detects 44 of the 100 faults; e.g. q stuck at 1 is masked because p = 1."),
        c("theorem", 12, "Five patterns detect every detectable single fault of Fig. 34, and 's2 stuck at 1' is undetectable, so gate q can be removed (c2 <- p OR c1) (exercise 49)."),
        c("construction", 13, "SAT formulation: clauses F of the good circuit, a faulty copy F' with primed variables only for tarnished wires (the fault and wires downstream of it) and the faulty gate replaced by a constant, and clauses demanding some output differs. Larrabee's sharped variables g# mark the active path: (25) g# implies g != g'; (~v# v g#) for each gate with tarnished input v; (26) ~g# v g1# v g2# at fanouts; assert the fault's g# and the OR of the tarnished outputs' #."),
        c("data", 12, "prod(32,32), the Stanford GraphBase parallel multiplier (depth 33, delay O(log(m+n))): 64 inputs, 64 outputs, 3660 AND, 1203 OR, 2145 XOR and 7008 fanout gates, 21,088 wires, 42,176 single faults. Random patterns biased to bit probability .9: a million inputs leave 243 patterns that detect all but 140 faults."),
        c("data", 13, "One hard fault of prod(32,32) (W^26_21 stuck at 1) gives 23,194 clauses in 7,082 variables."),
        c("data", 14, "Of the 140 hard faults, 26 are undetectable (only one, Q^46_26 stuck at 0, needing a nontrivial proof); the author's factorizations #87FBC059 * #F0F87817 = 2^63 - 1 and (2^31 - 2^16 + 1)(2^31 + 2^16 + 1) = 2^62 + 1 (eq. 4.5.4-(15)) supplied patterns for most of the toughest; all 42,150 detectable faults are covered by at most 196 patterns (exercise 51)."),
        c("history", 13, "Active-path variables: Tracy Larrabee, IEEE Trans. CAD-11 (1992), 4-15, who found they speed up the solver significantly."),
    ],
    relations=[("reduces-to", "satisfiability-problem", "observed", "pf6a pp.12-13"),
               ("requires", "tseytin-encoding", "observed", "pf6a p.13: F is the 49 clauses of (23)"),
               ("requires", "boolean-chain", "observed", "pf6a p.10")],
    facets=[msc("94C12", "broadMatch"), msc("68M15", "relatedMatch"),
            ccs("10010583.10010737.10010748", "broadMatch"), ccs("10010583.10010737.10010745", "relatedMatch"),
            wd("Q7627418", "Stuck-at fault", "broadMatch", "; broadMatch: the item is the fault model, the record the testing problem"),
            wd("Q837455", "Automatic test pattern generation", "closeMatch")],
)

NEW["dnf-learning-clauses"] = dict(
    label="Learning a short DNF from examples by SAT", aliases=["Boolean function learning by SAT"], type="technique",
    summary="Given points where a hidden Boolean function is 1 or 0, encode 'some DNF with at most M terms agrees with every point' as clauses over term-membership variables; a satisfying assignment is a consistent DNF (Kamath, Karmarkar, Ramakrishnan and Resende).",
    content=[
        c("construction", 15, "Variables p_ij = [term i contains x_j] and q_ij = [term i contains ~x_j] (eq. (28)) for M terms and N inputs, plus z_ik for term i at the k-th positive point. A positive point gives the clause z_1k v ... v z_Mk (29) and the binary clauses (30) forbidding term i, if true there, from holding a literal false at that point; a negative point gives, for each term, one clause of length N (31) requiring a literal false at that point."),
        c("data", 16, "Table 2 (N = 20, 16 positive and 16 negative points) with M = 4 gives 1360 clauses of total length 3904 in 224 variables; the solver returns the 4-term DNF (27)."),
        c("limitation", 16, "Consistency with 32 points is no evidence: Table 2 arose another way and (27) has no predictive value (exercise 53), because there are many more than 2^32 short DNFs on 20 variables."),
        c("data", 16, "If the hidden function really has at most M terms, about 100 random training points almost always recover it: typically 3942 clauses in 344 variables, about 100 megamems; one 100-point run gave a near miss (32) agreeing with f more than 97% of the time (exercise 59), and nine further points determine f uniquely (exercise 61)."),
        c("history", 16, "A. P. Kamath, N. K. Karmarkar, K. G. Ramakrishnan and M. G. C. Resende, Mathematical Programming 57 (1992), 215-238."),
    ],
    relations=[("reduces-to", "satisfiability-problem", "observed", "pf6a pp.14-16"),
               ("requires", "boolean-normal-forms", "observed", "pf6a p.14: DNF")],
    facets=[msc("68Q32", "broadMatch"), msc("68T05", "relatedMatch"),
            ccs("10003752.10010070.10010071.10010073", "broadMatch")],
)

NEW["bounded-model-checking"] = dict(
    label="Bounded model checking", aliases=["BMC"], type="technique",
    summary="Unroll a transition relation r times into clauses and ask a SAT solver for a path with given properties (an error state, a starvation cycle); invariants and simple-path bounds turn the search for counterexamples into proofs of correctness.",
    content=[
        c("definition", 16, "A design is a transition relation X -> X' on Boolean state vectors; the questions concern sequences X0 -> X1 -> ... -> Xr (eq. (33)), e.g. whether an initial state can reach an error state."),
        c("construction", 17, "With T(X, X') as m clauses on 2n state variables and q auxiliary variables, the path (33) exists iff the mr clauses T(X0,X1) ^ ... ^ T(X(r-1),Xr) (eq. (34)) on n(r+1) + qr variables are satisfiable; further clauses constrain X0, Xr or the path. 'Bounded' because only r transitions are considered."),
        c("construction", 22, "Starvation is a loop X_p -> ... -> X_r = X_p (47) in which both processes are scheduled at least once (clauses (48) on the scheduling variables) and one process never reaches a 'maybe' or 'critical' state (unit clauses) (exercise 91)."),
        c("theorem", 23, "A shortest counterexample repeats no state, so r need not exceed the number of states; clauses can express 'a simple path of length r exists' (exercise 92). For Peterson's protocol (49) the longest simple path has 54 steps."),
        c("method", 23, "Invariants: Phi(X) is invariant if Phi(X) and X -> X' imply Phi(X'), checked by unsatisfiability of Phi(X) ^ (X -> X') ^ ~Phi(X') (51), plus Phi of the initial state; then Phi may be added at every time step (induction)."),
        c("example", 24, "For (49), with invariant (50) the clauses (52) asking for a path of r steps ending with both processes critical, from an arbitrary state satisfying Phi, are unsatisfiable at r = 3; so mutual exclusion need only be checked on paths of length 2 (exercise 93)."),
    ],
    relations=[("reduces-to", "satisfiability-problem", "observed", "pf6a pp.16-17"),
               ("applied-to", "mutual-exclusion-protocol", "observed", "pf6a pp.20-24"),
               ("applied-to", "game-of-life", "observed", "pf6a pp.17-20"),
               ("requires", "tseytin-encoding", "observed", "pf6a p.17")],
    facets=[msc("68Q60", "broadMatch"), msc("68R07", "relatedMatch"),
            ccs("10003752.10003790.10011192", "broadMatch"), ccs("10010583.10010717.10010721.10003791", "relatedMatch"),
            wd("Q1569697", "model checking", "broadMatch")],
)

NEW["game-of-life"] = dict(
    label="Conway's Game of Life", aliases=["Life"], type="mathematical-object",
    summary="Conway's two-state 3x3 cellular automaton on bitmaps (birth on 3 live neighbours, survival on 2 or 3); in 7.2.2.2 it is the instructive testbed for bounded model checking, with SAT finding predecessors, gliders, oscillators and eaters.",
    content=[
        c("definition", 17, "A cell is alive at t+1 iff it has exactly 3 live neighbours, or 2 and is alive at t; equivalently x' = [2 < sum of the eight neighbours + x/2 < 4] (eq. (35))."),
        c("theorem", 17, "Life is a deterministic 'no-player game' yet universal: every finite discrete deterministic system can be simulated by some finite initial state (Berlekamp, Conway and Guy, Winning Ways (2004), Chapter 25)."),
        c("construction", 18, "Cells x_tij with all cells outside a finite region assumed dead; three live cells in a row on the region's edge are forbidden so nothing outside is born. The rule needs 190 long clauses per interior cell without auxiliaries, or about 63 clauses of size <= 3 with about 14 auxiliary variables per cell via a binary tree of shared neighbour sums (exercise 65)."),
        c("data", 18, "Fig. 35, three transitions on a 7x15 frame (105 variables per state, 315 unknown): a four-step predecessor of the target was unsatisfiable (about 34,000 clauses in 9000 variables, 10 gigamems with Algorithm C); a three-step one with at most 39 live initial cells took 17 gigamems, and is optimal since at most 38 is unsatisfiable (12 gigamems)."),
        c("definition", 18, "A mobile Life path: no cell alive five steps in a row (clauses (36)) and Xr not dead."),
        c("example", 19, "On an 8x8 board with populations 1..5, SAT finds R. K. Guy's glider (1970), which reproduces itself shifted diagonally every four steps; with populations 6..10 and r = 8 it finds paths ending in oscillators of period 2, a still life (period 1), and a Methuselah (Gardner: population under 10, not stable within 50 generations) that settles to period 2 at time 177. Symmetry can be gained but never lost."),
        c("limitation", 19, "SAT solvers are basically useless for Methuselahs: the state space is too large."),
        c("example", 20, "Eaters: a still life that absorbs a glider and restores itself (38); Algorithm C finds R. W. Gosper's four-step eater (1971) in about 100 megamems (39)."),
    ],
    relations=[("specialises", "cellular-automaton-3x3", "observed", "pf6a p.17: a 3x3 cellular automaton"),
               ("exemplifies", "bounded-model-checking", "observed", "pf6a p.17")],
    facets=[msc("37B15", "relatedMatch"), msc("68Q80", "broadMatch"), msc("00A08", "relatedMatch"),
            wd("Q244615", "Conway's Game of Life", "exactMatch")],
)

NEW["mutual-exclusion-protocol"] = dict(
    label="Mutual exclusion protocols (Alice and Bob; Dijkstra, Peterson)", aliases=["critical section problem", "Peterson's algorithm"], type="problem",
    summary="Two processes sharing Boolean signal variables must never be critical together, without deadlock or starvation; 7.2.2.2 models candidate protocols as transition systems and uses bounded model checking to refute the flawed ones and verify G. L. Peterson's.",
    content=[
        c("definition", 20, "Protocol model: each process runs a short program of four command types ('maybe go to', 'critical, go to', 'set v <- b, go to', 'if v go to s1 else s0') over shared Boolean variables; at each time exactly one process, chosen nondeterministically, executes a step, and only the 'maybe' state may be lingered in."),
        c("construction", 21, "Encoding of protocol (40) as clauses: state variables per time, binary exclusion clauses keeping each process in one state, a scheduling variable per step; (41) fixes the initial state and (42) gives 30 transition clauses per step. With unit clauses A3_r and B3_r the 13 + 50r clauses in 11 + 12r variables are satisfiable at r = 6: both can be critical."),
        c("example", 21, "Refinements: (43), alternating on one light, is apparently exclusive but forces strict alternation; (44), one light each, fails like (40); (45), set own light then wait, guarantees exclusion (exercise 95) but deadlocks with both waiting."),
        c("example", 22, "E. W. Dijkstra's improvement (46) (Cooperating Sequential Processes, 1965, section 2.1) withdraws and retries, but permits starvation: one process can wait forever while the other keeps entering. Deadlock-style failures of (43), (45), (46) all show up as satisfiable starvation cycles (47)-(48) (exercise 90)."),
        c("theorem", 23, "G. L. Peterson's protocol (49) (Information Proc. Letters 12 (1981), 115-116) combines (43) and (45) with three lights a, b, l; it has 392 states and its longest simple path has 54 steps."),
        c("theorem", 24, "Invariant (50) cuts Peterson's 392 states by a factor of 4; mutual exclusion then needs checking only on paths of length 2, and the protocol is starvation-free (exercise 98)."),
        c("limitation", 24, "Correctness assumes sequential consistency (L. Lamport, IEEE Trans. C-28 (1979), 690-691); on most modern hardware, caches and write buffers can let one process see a stale value, so (49) is unsafe without extra synchronisation."),
    ],
    relations=[("reduces-to", "satisfiability-problem", "observed", "pf6a pp.21-24 via bounded model checking"),
               ("requires", "bounded-model-checking", "observed", "pf6a p.20")],
    facets=[msc("68Q85", "broadMatch"), msc("68W15", "relatedMatch"), msc("68Q60", "relatedMatch"),
            ccs("10011007.10010940.10010941.10010949.10010957.10010962", "closeMatch"), ccs("10003752.10003809.10011778", "broadMatch"),
            wd("Q1047554", "mutual exclusion", "closeMatch"),
            wd("Q903721", "Peterson's algorithm", "relatedMatch", "; related: one protocol of the record")],
)

NEW["digital-tomography"] = dict(
    label="Digital tomography (binary image reconstruction from projections)", aliases=["discrete tomography"], type="problem",
    summary="Reconstruct an m x n black-and-white image from its row, column and two diagonal sums (optionally run counts); entirely cardinality constraints, it is at heart integer programming, and 7.2.2.2 compares SAT and IP solvers on it.",
    content=[
        c("definition", 24, "Image x_ij (m rows, n columns); given row sums r_i, column sums c_j and the two families of 45-degree diagonal sums a_d and b_d for 0 < d < m + n (eq. (53)); find all consistent images."),
        c("example", 25, "The 8 queens problem is the 8x8 instance with r_i = c_j = 1 and a_d, b_d <= 1."),
        c("data", 25, "Fig. 36 (the 25 x 30 Cheshire cat image): roughly 750 bits of sums for 750 pixels, yet many billions of solutions (Fig. 37; exercise 106 explains why)."),
        c("construction", 26, "Every requirement is a cardinality constraint: 25 + 30 + 54 + 54 = 163 linear equations in 750 0-1 variables, an integer program. Bailleux-Boufkhad clauses (20)-(21) give about 40,000 clauses in 9,000 variables with about 100,000 literals."),
        c("data", 26, "Fig. 37(b), the solution sharing fewest black pixels with Fig. 36: the LP relaxation gives a minimum of about 31.38, so every solution shares at least 32; an IP solver (CPLEX) attains 32 in seconds, while 2013 SAT solvers struggled even when told it was possible."),
        c("limitation", 26, "Lexicographically first and last solutions (Fig. 37(a), (c)) need hundreds of SAT instances, some taking hours, and other orders remain beyond SAT methods, while IP solvers handle them easily (exercises 109, 111)."),
        c("theorem", 26, "Adding the numbers of runs of 1s in every row, column and diagonal makes Fig. 36 the unique solution (the clauses for another solution are unsatisfiable; exercise 117 adapts (20)-(21) to run counts); run-length lists are encodable too (exercise 438)."),
    ],
    relations=[("reduces-to", "satisfiability-problem", "observed", "pf6a p.26"),
               ("requires", "cardinality-constraint-clauses", "observed", "pf6a p.26"),
               ("generalises", "n-queens-problem", "provisional", "judgement from pf6a p.25: 8 queens is an 8x8 tomography instance with r = c = 1, a, b <= 1")],
    facets=[msc("68U10", "broadMatch"), msc("94A08", "relatedMatch"), msc("90C10", "relatedMatch"), msc("05B20", "relatedMatch"),
            ccs("10010147.10010371.10010382.10010383", "relatedMatch"),
            wd("Q5282064", "discrete tomography", "exactMatch")],
)

# Existing records: (content items, relations) added; locators pf6a:7.2.2.2 and v4f6:7.2.2.2 in occurs_in
OLD = {
    "satisfiability-problem": ([
        c("definition", 1, "Given a Boolean formula in conjunctive normal form (an AND of ORs), decide whether some assignment makes it 1; F of (1) is satisfied by x1x2x3 = 001, and adding the clause excluding 001 gives the unsatisfiable G of (2)."),
        c("definition", 2, "Literals are variables v or complements ~v; |l| is l's variable; l is positive if |l| = l, else negative; literals are distinct if l != l', strictly distinct if |l| != |l'|. Clauses are sets of literals and formulas sets of clauses, written in shorthand like 1~2 for (x1 v ~x2) (eq. (3))."),
        c("theorem", 2, "Covering view: F on x1..xn is satisfiable iff some set of n literals meets every clause of F and of Tn = {1~1, ..., n~n} (eq. (4)); equivalently iff F is covered by a strictly distinct set of literals."),
        c("theorem", 3, "Complementing variables preserves satisfiability, so SAT is equivalent to choosing polarities that leave no all-negative clause; and F is unsatisfiable iff its complement (a DNF, eq. (5)) is a tautology, so SAT and TAUT are essentially the same problem (TAUT is coNP-complete, SAT NP-complete)."),
        c("definition", 3, "kSAT restricts clauses to length <= k (3SAT for k = 3); clauses of length 1, 2, 3 are unit, binary, ternary; the empty clause has length 0 and is unsatisfiable. A k-clause equals two (k+1)-clauses with a new variable, so kSAT may assume length exactly k; tautological clauses (containing v and ~v) are dropped, so input clauses have strictly distinct literals."),
        c("history", 1, "Knuth notes (footnote) that very few people believe P = NP (SIGACT News 43,2 (2012)), but himself suspects N^O(1) algorithms exist yet are unknowable."),
        c("example", 27, "Summary of the example applications (run-in heading on p.26): graph colouring, integer factorization, hardware fault testing, machine learning, model checking and tomography all encode as clauses."),
    ], []),
    "langford-pairs": ([c("construction", 6, "As SAT: the exact cover problem (11) for n = 3 becomes the 32 clauses langford(3) (14); langford(n) is satisfiable iff n mod 4 is 0 or 3.")], []),
    "exact-cover-problem": ([c("construction", 5, "As SAT: one variable per option and, for each item, the constraint S1 on the options containing it (eq. (12), Langford pairs).")], []),
    "n-queens-problem": ([c("example", 25, "The 8 queens problem is an 8x8 digital tomography instance: row and column sums 1, diagonal sums at most 1.")], []),
    "boolean-chain": ([c("example", 9, "A chain for multiplication (eq. (23)) converts to clauses step by step (Tseytin encoding, eq. (24)); fault testing treats the chain as a circuit with fanout gates (Fig. 34).")], []),
    "cellular-automaton-3x3": ([c("example", 17, "Conway's Life (eq. (35)) as the transition relation for bounded model checking in Section 7.2.2.2.")], []),
    "boolean-normal-forms": ([c("example", 14, "Learning a hidden function as a DNF with at most M terms by SAT (pf6a eqs. (28)-(31)); by De Morgan's laws the complement of a CNF is a DNF, so SAT and tautology checking coincide (p.3).")], []),
    "symmetric-boolean-function": ([c("formula", 6, "S1(y1..yp) = [y1+...+yp = 1] as 1 + C(p,2) clauses (eq. (13)), or 3p - 5 clauses with floor((p-3)/2) auxiliary variables (exercise 12).")], []),
}

NEWLOC = ["pf6a:7.2.2.2", "v4f6:7.2.2.2"]


def content_line(it):
    return ("  { kind = %s, text = %s, at = %s, standing = \"observed\", evidence = %s }"
            % (q(it["kind"]), q(it["text"]), q("pf6a:p%d" % it["page"]), q("%s p.%d" % (SRC, it["page"]))))


def write_new(cid, d):
    L = [f"id = {q(cid)}", f"label = {q(d['label'])}", "aliases = [" + ", ".join(q(a) for a in d["aliases"]) + "]",
         f"type = {q(d['type'])}", f'summary = """{d["summary"]}"""',
         "defined_in = [" + ", ".join(q(x) for x in NEWLOC) + "]", "occurs_in = []", "content = ["]
    L.append(",\n".join(content_line(it) for it in d["content"]))
    L.append("]")
    L.append("relations = [")
    L.append(",\n".join("  { rel = %s, to = %s, standing = %s, evidence = %s }" % (q(r), q(t), q(s), q(e if s != "observed" else e + f" ({SRC})")) for r, t, s, e in d["relations"]))
    L.append("]")
    L.append("facets = [")
    L.append(",\n".join("  { scheme = %s, code = %s, match = %s, standing = \"provisional\", evidence = %s }" % (q(s), q(k), q(m), q(e)) for s, k, m, e in d["facets"]))
    L.append("]")
    L.append('merged_into = ""')
    L.append(f"# written 2026-12-08 by fascicle-inventory--pf6a-sat-applications from pf6a pp.1-26; the v4f6 locator is by page identity (provisional, printed text not read); v4b handoff: {HERE}/data/locators.tsv")
    open(f"inventory/concepts/{cid}.toml", "w").write("\n".join(L) + "\n")


def edit_old(cid, items):
    p = f"inventory/concepts/{cid}.toml"
    s = open(p).read()
    if "fascicle-inventory--pf6a-sat-applications" in s:
        return []  # already edited: the script is safe to rerun
    d = tomllib.loads(s)
    # occurs_in: add both locators unless already defined/occurring there
    have = set(d.get("defined_in", [])) | set(d.get("occurs_in", []))
    add = [x for x in NEWLOC if x not in have]
    if add:
        m = re.search(r'^occurs_in = \[(.*)\]$', s, re.M)
        cur = m.group(1).strip()
        new = (cur + ", " if cur else "") + ", ".join(q(x) for x in add)
        s = s[:m.start()] + f"occurs_in = [{new}]" + s[m.end():]
    # content: append items before the closing bracket of content
    m = re.search(r'^content = \[\n(.*?)\n\]$', s, re.M | re.S)
    if m:
        body = m.group(1).rstrip()
        if not body.endswith(","):
            body += ","
        body += "\n" + ",\n".join(content_line(it) for it in items)
        s = s[:m.start()] + "content = [\n" + body + "\n]" + s[m.end():]
    else:
        m = re.search(r'^content = \[\]$', s, re.M)
        s = s[:m.start()] + "content = [\n" + ",\n".join(content_line(it) for it in items) + "\n]" + s[m.end():]
    if "fascicle-inventory--pf6a-sat-applications" not in s:
        s = s.rstrip("\n") + f"\n# pf6a pp.1-26 content and locators added 2026-12-08 by fascicle-inventory--pf6a-sat-applications ({HERE}/LOG.md)\n"
    tomllib.loads(s)
    open(p, "w").write(s)
    return add


def edit_unit(path, defines_add, uses_add):
    s = open(path).read()
    for key, add in (("defines", defines_add), ("uses", uses_add)):
        m = re.search(rf'^{key} = \[(.*?)\](.*)$', s, re.M)
        cur = tomllib.loads(f"x = [{m.group(1)}]")["x"]
        new = cur + [x for x in add if x not in cur]
        s = s[:m.start()] + f"{key} = [" + ", ".join(q(x) for x in new) + "]" + m.group(2) + s[m.end():]
    tomllib.loads(s)
    open(path, "w").write(s)


def main():
    for cid, d in NEW.items():
        write_new(cid, d)
    uses = {}
    for cid, (items, _) in OLD.items():
        added = edit_old(cid, items)
        for loc in added:
            uses.setdefault(loc, []).append(cid)
    for loc in NEWLOC:
        work = loc.split(":")[0]
        edit_unit(f"inventory/units/{work}/7.2.2.2.toml", list(NEW), uses.get(loc, []))
    # locator table: printed carry and the v4b handoff
    rows = []
    for cid, d in NEW.items():
        pages = sorted({it["page"] for it in d["content"]})
        ps = ",".join(map(str, pages))
        rows.append([cid, "defined_in", "pf6a:7.2.2.2", "v4f6:7.2.2.2", "written", "provisional", ",".join(f"{p}->{p}" for p in pages), "page identity pf6a = v4f6 (research/inventory/v4f6-v4f7-printed-units, observed); printed text not read"])
        rows.append([cid, "defined_in", "pf6a:7.2.2.2", "v4b:7.2.2.2", "handoff", "provisional", ",".join(f"{p}->{p + 184}" for p in pages), "v4b segment 7.2.2.2:text:1 +184 (research/inventory/v4b-printed-units/data/segments.tsv, observed); not written: inventory/units/v4b/7.2.2.2.toml held by ontology-design--unit-lineage"])
    for cid, (items, _) in OLD.items():
        pages = sorted({it["page"] for it in items})
        rows.append([cid, "occurs_in", "pf6a:7.2.2.2", "v4f6:7.2.2.2", "written-if-absent", "provisional", ",".join(f"{p}->{p}" for p in pages), "page identity pf6a = v4f6 (observed)"])
    with open(f"{HERE}/data/locators.tsv", "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["concept", "list", "draft_locator", "printed_locator", "action", "standing", "pages", "basis"])
        w.writerows(rows)
    print("new", len(NEW), "edited", len(OLD), "occurs_in added", {k: len(v) for k, v in uses.items()})


if __name__ == "__main__":
    main()
