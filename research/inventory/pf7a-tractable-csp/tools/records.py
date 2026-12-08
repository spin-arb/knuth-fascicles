#!/usr/bin/env python3
"""Write the concept records of fascicle-inventory--pf7a-tractable-csp to inventory/concepts/.
Content is our own summary of pf7a pp.79-106 (sources/registry.tsv:fasc7a.ps.gz); numbers that a
record repeats were recomputed in data/checks-run.txt or data/stubs-run.txt unless marked
'read only'. Run from the repository root: python3 -I research/inventory/pf7a-tractable-csp/tools/records.py
"""
import json

SRC = "sources/registry.tsv:fasc7a.ps.gz"
CHK = "research/inventory/pf7a-tractable-csp/data/checks-run.txt"
STB = "research/inventory/pf7a-tractable-csp/data/stubs-run.txt"
MSC = "MSC_2020.csv (msc2020.org, sha256 f7c889354c20…)"
CCS_NOTE = ("ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier "
            "records (e.g. inventory/concepts/definition-7-2-2-3v.toml); not re-read here")


def ev(pages, extra=""):
    s = f"{SRC} p.{pages}" if "-" not in str(pages) else f"{SRC} pp.{pages}"
    return s + (f"; {extra}" if extra else "")


def c(kind, text, page, standing="observed", extra=""):
    return {"kind": kind, "text": text, "at": f"pf7a:p{str(page).split('-')[0]}", "standing": standing,
            "evidence": ev(page, extra)}


def r(rel, to, standing, evidence):
    return {"rel": rel, "to": to, "standing": standing, "evidence": evidence}


def msc(code, label, basis, match="broadMatch"):
    return {"scheme": "msc2020", "code": code, "match": match, "standing": "provisional",
            "evidence": f"code and label '{label}' read in {MSC}; basis read on pf7a ({SRC}, sha256 24ab2d89…) "
                        f"{basis}; match strength is a classification judgement, no second reader yet"}


def ccs(code, label, basis, match="broadMatch"):
    return {"scheme": "acm-ccs-2012", "code": code, "match": match, "standing": "provisional",
            "evidence": f"concept '{label}': {CCS_NOTE}; basis read on pf7a ({SRC}) {basis}; "
                        "match strength is a classification judgement, no second reader yet"}


CLP = ("10003752.10003790.10003795", "Theory of computation → Logic → Constraint and logic programming")
ENUM = ("10002950.10003624.10003625.10003632", "Mathematics of computing → Discrete mathematics → Combinatorics → Enumeration")
M08A70 = ("08A70", "Applications of universal algebra in computer science")
M08A40 = ("08A40", "Operations and polynomials in algebraic structures, primal algebras")
M68Q25 = ("68Q25", "Analysis of algorithms and problem complexity")
M68Q17 = ("68Q17", "Computational difficulty of problems (lower bounds, completeness, difficulty of approximation, etc.)")
M68T20 = ("68T20", "Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)")
M06A15 = ("06A15", "Galois correspondences, closure operators (in relation to ordered sets)")
M08B05 = ("08B05", "Equational logic, Mal'tsev conditions")
M05A15 = ("05A15", "Exact enumeration problems, generating functions")
M06A12 = ("06A12", "Semilattices")

R = []  # list of record dicts

R.append(dict(
    id="implicational-constraint",
    label="Implicational (0/1/all) constraint",
    aliases=["0/1/all constraint", "implicational relation", "complete relation", "correspondence", "two-fan"],
    type="mathematical-object",
    summary="A binary constraint between v and w that is complete (v in A and w in B), a correspondence (a bijection between A and B) or a two-fan (v = a and w in B, or v in A and w = b); CSPs built only from them are solvable in linear time (Theorem 7.2.2.3I).",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "With designated subsets A of D_v and B of D_w, a binary relation is implicational if it is complete (A x B), a correspondence (w = f(v) for a bijection f: A -> B) or a two-fan ({a} x B together with A x {b}, for designated a in A, b in B). Relations with |A| <= 1 or |B| <= 1 count as complete. The class is symmetric under exchanging v and w.", 80),
        c("definition", "The name 0/1/all: in the 0/1 matrix of the relation every row has no 1, a single 1, or 1s in every column of B, and likewise every column.", 80),
        c("example", "Fig. 119 shows one relation of each kind with D_v = {0,...,4}, D_w = {0,...,5}: complete with A = {0,2,3,4}, B = {1,4,5}; the correspondence f(0)=3, f(1)=1, f(2)=4, f(4)=2; a two-fan with A = {0,1,3}, a = 3, B = {0,1,3,4,5}, b = 1.", 80, extra=f"each tested against the definition in {CHK}"),
        c("data", "Among the 2^100 binary relations on a 10-element domain, 261,820,760 are implicational (exercise 385).", 85,
          extra=f"recomputed in {CHK} from our closed form 1 + (2^m-1)(2^n-1) + sum_k C(m,k)C(n,k)k! + sum_(i,j>=2) C(m,i)C(n,j)ij, which agrees with brute force for every m x n up to 4 x 4 and with answer 385's table (p.241)"),
        c("theorem", "A binary relation is implicational iff it is closed under a certain ternary polymorphism (exercise 391), which makes the implicational family one of four tractable families characterised by ternary polymorphisms; answer 391 shows a two-fan forces a majority-type operation.", 86, extra="answer 391 p.244 read only"),
        c("limitation", "The correspondence of Fig. 119 is implicational but not connected row convex (its 1s are not kingwise connected), while the complete and two-fan examples are CRC.", 85, extra=f"recomputed in {CHK}"),
    ],
    relations=[
        r("specialises", "constraint-satisfaction-problem", "observed", "pf7a p.80: the constraint family of a tractable class of CSPs (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "theorem-7-2-2-3i", "observed", "pf7a p.80 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "csp-polymorphism", "observed", "pf7a p.86: characterised by a ternary polymorphism, exercise 391 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q25, "pp.80-82: a constraint language whose CSPs are solvable in linear time"),
            ccs(*CLP, "p.80: a family of binary constraints for CSP solving")],
))

R.append(dict(
    id="theorem-7-2-2-3i",
    label="Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)",
    aliases=["Theorem I (Section 7.2.2.3)"],
    type="theorem",
    summary="Every CSP whose constraints are all implicational can be solved or proved unsatisfiable in time linear in the length of its specification, by domain refinement, an implication digraph on bindings, Tarjan's strong components and a reverse topological assignment.",
    defined_in=["pf7a:7.2.2.3:thm-I"],
    content=[
        c("theorem", "Every CSP whose constraints are all implicational can be solved, or shown unsatisfiable, in linear time.", 80),
        c("method", "Proof by algorithm: (1) refine each D_v to its intersection with every A_vw (and D_w with B_vw), failing if a domain empties; (2) build a digraph whose vertices are the bindings (v, a) plus a special vertex for 'impossible', with an arc (v,a) -> (w,b) when a correspondence maps a to b or a two-fan forces w = b because v != its centre a_vw, and an arc to the impossible vertex when the forced value is outside D_w; (3) find strong components with Algorithm 7.4.1.2T; a component is bad if it is the impossible vertex, holds two values of one variable, or reaches a bad component; (4) visit the remaining acyclic component digraph in reverse topological order, assigning a sink component's bindings when its first variable is still unset.", 81),
        c("proof", "Correctness rests on a symmetry of the digraph: if a path leads from (v_1,a_1) to (v_t,a_t) and a'_t != a_t is another value of v_t, then a reverse path leads from (v_t,a'_t) back to some (v_1,a'_1) with every a'_j != a_j; this holds for one step of a correspondence or two-fan and extends by induction (exercise 370).", 82),
        c("example", "Four variables w, x in {0..4}, y, z in {0..5}, with C_wz and C_xy complete, C_wy the correspondence and C_xz the two-fan of Fig. 119: refinement gives D_w = {0,2,4}, D_x = {0,3}, D_y = {1,4}, D_z = {1,4,5}; discarding the bad components leaves an acyclic digraph whose rightmost-sink traversal assigns x = 3, z = 5, w = 2, y = 4.", 81, extra=f"domains and the solution recomputed in {CHK}"),
        c("cost", "Linear means O(sum_v (1 + |D_v|) + sum_vw (1 + |A_vw| + |B_vw|)) with domains and A, B as linked lists, a correspondence given by its table both ways and a two-fan by its centre values; refinement is linear by exercise 371 and Tarjan's algorithm is linear.", 82),
        c("limitation", "Knuth's later corrections to the proof as printed in Volume 4 Fascicle 7: the chosen domain element must avoid bad components (line before (140)), and 'connection' should read 'correspondence' (after (140)).", 82, extra="err4f7.textxt:51, err4f7.textxt:52 (inventory/errata/err4f7.textxt/p1-112.tsv)"),
    ],
    relations=[
        r("applied-to", "implicational-constraint", "observed", "pf7a p.80 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "strong-component", "observed", "pf7a p.81: strong components by Algorithm 7.4.1.2T (sources/registry.tsv:fasc7a.ps.gz)"),
        r("generalises", "two-sat", "provisional", "judgement: the binding digraph with bad components is the implication-digraph method for 2SAT lifted to larger domains (pf7a p.81; Section 7.2.2.2 treats 2SAT that way); Knuth does not say so on these pages"),
    ],
    facets=[msc(*M68Q25, "pp.80-82: a linear-time decision procedure for a CSP class"),
            ccs(*CLP, "p.80: solving a class of constraint problems")],
))

R.append(dict(
    id="max-closed-constraint",
    label="Max-closed constraint",
    aliases=["max-closed relation", "semilattice-closed constraint"],
    type="mathematical-object",
    summary="A relation on ordered domains such that the componentwise maximum of two satisfying tuples satisfies it; a CSP of max-closed constraints is solved without backtracking by weak domain filtering and then setting every variable to its largest remaining value.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "A relation is max-closed if whenever (x_1..x_t) and (x'_1..x'_t) satisfy it, so does (max(x_1,x'_1), ..., max(x_t,x'_t)); i.e. max is a polymorphism.", 82),
        c("example", "x < y is max-closed; a CSP on {0..d-1} using only '<' asks whether a digraph is acyclic with no oriented path of length d. Other max-closed examples on nonnegative variables include 'x is prime', some linear and polynomial inequalities, and a disjunction of lower bounds.", 82),
        c("theorem", "For monotone f and g, f(x_1..x_t) <= g(x) is max-closed on t+1 variables, and so is f(x_1..x_t) >= alpha or g(x) >= beta for constants alpha, beta (exercise 374).", 83),
        c("method", "Solve by a watered-down Algorithm 7.2.2.3D: replace its revise routine by one that only checks the largest value of D_v for support in constraint c and deletes it while unsupported; when filtering stops, every variable's maximum is supported in every constraint and setting each variable to its maximum is a solution (exercise 376), unless some domain emptied.", 83),
        c("cost", "Backtrack-free and polynomial: each variable enters the queue at most |D_v| times, each exit costs at most mK calls (m constraints, K the largest scope), each bounded by the size of the constraint's table; basic constraints ax >= by + c and difference constraints x_j >= x_i + t_ij (scheduling, PERT) admit much faster methods.", 83),
        c("construction", "Generalisation to semilattices: a partial order where any two elements have a least upper bound; a CSP closed under the semilattice join is polynomial using full domain consistency (Algorithm D), not the max-only routine (exercise 378). Example: on {0..4} with 0<1<2<4 and 0<3<4, the join is max except 1 v 3 = 2 v 3 = 4.", 83, extra=f"join table recomputed in {CHK}"),
        c("data", "Exactly 8,787,513,806,478,134 of the 2^100 binary relations on a 10-element domain are max-closed (exercise 386); answer 386 identifies these counts with poly-Bernoulli numbers (OEIS A099594, A272644).", 85,
          extra=f"recomputed in {CHK} as the poly-Bernoulli number sum_j (j!)^2 S(11,j+1)^2, checked against brute force for all m x n up to 4 x 4"),
        c("method", "Data compression: a max-closed m x n relation is determined by the m + n row and column minima alpha(x), beta(y): x R y iff y >= alpha(x) and x >= beta(y).", 99),
    ],
    relations=[
        r("specialises", "constraint-satisfaction-problem", "observed", "pf7a p.82 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "algorithm-7-2-2-3d", "observed", "pf7a p.83: solved by a weakened Algorithm D (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "csp-polymorphism", "observed", "pf7a p.86: preserved by the max function (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q25, "pp.82-83: a tractable constraint language solved backtrack-free in polynomial time"),
            msc(*M06A12, "p.83: the generalisation to semilattice-closed relations", match="relatedMatch"),
            ccs(*CLP, "p.82: a family of constraints for CSP solving")],
))

R.append(dict(
    id="connected-row-convex-constraint",
    label="Connected row convex (CRC) constraint",
    aliases=["CRC constraint", "row convex constraint", "median-closed binary relation"],
    type="mathematical-object",
    summary="A binary constraint whose 0/1 matrix, after deleting all-zero rows and columns, has convex rows and columns and kingwise connected 1s; equivalently it is closed under the median. After path consistency, CSPs of CRC constraints are solved without backtracking (Lemma and Theorem 7.2.2.3R).",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "A 0/1 matrix is row convex if no row has a 0 between two 1s, column convex likewise; coordinatewise convexity differs from geometric convexity.", 84),
        c("definition", "A binary constraint is CRC when, after removing all-zero rows and columns, every row and every column is convex and the 1s are kingwise connected (any two 1s joined by a chain of 1s whose row and column indices each change by at most one per step).", 85),
        c("theorem", "Equivalently, a binary constraint is CRC iff it is closed under the median <xyz> applied componentwise (exercise 381).", 85, extra=f"equivalence checked by brute force on every relation up to 4 x 4 in {CHK}"),
        c("example", "Two of the three implicational matrices of Fig. 119 are CRC; the correspondence is not, its 1s not being kingwise connected.", 85, extra=f"recomputed in {CHK}"),
        c("data", "Exactly 2,018,581,537,596 of the 2^100 binary relations on a 10-element domain are CRC (exercise 387).", 85, extra="read only"),
        c("cost", "Knuth's ranking of the three families: implicational (linear time) easiest, max-closed (weak domain consistency) next, CRC (path consistency) hardest, yet all polynomial.", 85),
    ],
    relations=[
        r("specialises", "constraint-satisfaction-problem", "observed", "pf7a p.84 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "path-consistency", "observed", "pf7a pp.84-85 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "median-algebra", "observed", "pf7a p.85: closure under the median operation <xyz> (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "theorem-7-2-2-3r", "observed", "pf7a p.85 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q25, "pp.84-85: a tractable binary constraint language"),
            ccs(*CLP, "p.84: a family of constraints for CSP solving")],
))

R.append(dict(
    id="path-consistency",
    label="Path consistency",
    aliases=["path consistent CSP", "Montanari's path consistency"],
    type="technique",
    summary="For binary CSPs, the condition (and the filtering that enforces it) that every allowed pair of values of two variables extends to every third variable; stronger and costlier than domain consistency because it removes pairs from relations, including relations between unconstrained pairs.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "With binary relations R_uv, R_uw, R_vw, a pair ab in R_uv is kept only if some c has ac in R_uw and bc in R_vw; otherwise u = a, v = b would wipe out w, so ab is removed, possibly triggering further removals. A CSP is path consistent when no such removal applies to any triple.", 84),
        c("cost", "An Algorithm-D-like process makes any binary CSP path consistent in polynomial time but can be slow: it deletes pairs from relations rather than values from domains and must consider all n^2 relations, including complete relations between variables the given problem does not constrain directly.", 84),
        c("history", "Montanari's 1974 refinement R_ij <- R_ij ∩ R_ik R_kk R_kj (Boolean matrix products), iterated to a fixed point, achieves a form of path consistency; it was modelled on Floyd's all-shortest-paths algorithm (exercise 479).", 107),
    ],
    relations=[
        r("generalises", "definition-7-2-2-3v", "provisional", "judgement: pf7a p.84 calls path consistency a stronger condition than domain consistency (Definition V, p.51)"),
        r("applied-to", "connected-row-convex-constraint", "observed", "pf7a pp.84-85 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("attributed-to", "person:ugo-montanari", "observed", "pf7a p.107 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68T20, "p.84: a consistency technique for pruning CSP search"),
            ccs(*CLP, "p.84: constraint propagation")],
))

R.append(dict(
    id="lemma-7-2-2-3r",
    label="Lemma 7.2.2.3R (row convex path consistent binary CSPs extend greedily)",
    aliases=["Lemma R (Section 7.2.2.3)"],
    type="theorem",
    summary="A binary CSP with nonempty domains and path consistent relations among all pairs of variables, each given by a row convex matrix with no all-zero row, has a solution found in O(n^2) steps by extending any locally consistent partial assignment one variable at a time.",
    defined_in=["pf7a:7.2.2.3:lemma-R"],
    content=[
        c("theorem", "Given n variables with domains of sizes d_1..d_n >= 1 and path consistent relations R_ij for all i < j, given by d_i x d_j matrices that are row convex and have no all-zero rows, a global solution exists and is found in O(n^2) steps.", 84),
        c("proof", "Any locally consistent a_1..a_k extends: row convexity makes the values of v_(k+1) compatible with a_i an interval [l_i, r_i]; path consistency makes every two of these intervals intersect, so l_i <= r_j for all i, j, and a_(k+1) = max l_i <= min r_i works.", 84),
    ],
    relations=[
        r("requires", "path-consistency", "observed", "pf7a p.84 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "connected-row-convex-constraint", "observed", "pf7a p.84: row convex matrices (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q25, "p.84: a polynomial-time solvability lemma for a CSP class")],
))

R.append(dict(
    id="theorem-7-2-2-3r",
    label="Theorem 7.2.2.3R (path consistency makes CRC CSPs backtrack-free)",
    aliases=["Theorem R (Section 7.2.2.3)"],
    type="theorem",
    summary="If a satisfiable CSP has only CRC constraints, the matrices obtained by making it path consistent satisfy the hypotheses of Lemma 7.2.2.3R, so a solution follows without backtracking.",
    defined_in=["pf7a:7.2.2.3:thm-R"],
    content=[
        c("theorem", "For a satisfiable CSP with only CRC constraints, the path consistent matrices meet Lemma R's hypotheses (proof: exercise 382, via the median characterisation of exercise 381).", 85),
        c("example", "On the balanced ternary domain {-,0,+}, variables u, v, u', v' with 'u<0 or v<0', 'u'<0 or v'<0', u' = u, v' = v: every constraint is implicational and CRC; the problem is domain consistent but not path consistent; after path consistency, removing 0 from every domain makes Lemma R apply.", 85),
        c("limitation", "In Volume 4 Fascicle 7 Knuth corrected the statement (all-zero rows and columns must also be deleted after path consistency) and replaced the example paragraph after the proof by a different worked example.", 85, extra="err4f7.textxt:54, err4f7.textxt:55 (inventory/errata/err4f7.textxt/p1-112.tsv)"),
    ],
    relations=[
        r("applied-to", "connected-row-convex-constraint", "observed", "pf7a p.85 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "lemma-7-2-2-3r", "observed", "pf7a p.85 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "path-consistency", "observed", "pf7a p.85 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q25, "p.85: tractability of CRC constraint networks")],
))

R.append(dict(
    id="csp-polymorphism",
    label="Polymorphism of a relation (or of a CSP)",
    aliases=["polymorphism", "Pol(Gamma)", "relation-preserving operation", "endomorphism of a relation set"],
    type="mathematical-object",
    summary="A k-ary operation f on the domain is a polymorphism of an m-ary relation R if applying f to the columns of any k x m matrix whose rows lie in R yields a row in R; polymorphisms explain every tractable CSP family in the section and are computed as solutions of the indicator problem.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "f(x_1..x_k) is a polymorphism of R if for any k tuples of R (repetitions allowed) the tuple of f-values taken column by column is in R; of a set of relations if of each; of a CSP if of every constraint relation. Unary polymorphisms are the endomorphisms (exercise 442).", 86),
        c("history", "Footnote: the word also names polymorphic function symbols in programming languages, a different notion credited to Christopher Strachey; independently Bodnarchuk, Kaluzhnin, Kotov and Romov used 'polymorphism' for relation-preserving functions.", 86, extra="the language named on p.86 was corrected from ML to CPL in Volume 4 Fascicle 7 (err4f7.textxt:56)"),
        c("theorem", "The four tractable families met so far are each characterised by a ternary polymorphism: max for max-closed, median for CRC, a ternary operation for implicational (exercise 391), and (x - y + z) mod d for linear equations mod d (exercise 392).", 86),
        c("data", "The OR relation {01,10,11} has 2, 6, 40, 1376, 1314816 k-ary polymorphisms for k = 1..5; for k = 3 these are twice the solutions of a six-clause 2SAT formula on the values f(001)..f(110) (f(111) = 1, f(000) free).", 87,
          extra=f"recomputed in {CHK} by the indicator problem for k <= 4 and by counting independent sets of the covering graph for k = 4, 5"),
        c("theorem", "The polymorphisms of the relation x <= y on {0,1} are exactly the monotone Boolean functions, counted by Dedekind's problem.", 87, extra=f"k <= 4 recomputed in {CHK} (3, 6, 20, 168)"),
        c("data", "Ternary OR {001,...,111} has 38 ternary polymorphisms, not 40: two solutions for binary OR fail (exercise 395).", 87, extra=f"recomputed in {CHK}"),
        c("data", "Search spaces: 2^9 = 512 binary relations on {0,1,2}, each ternary operation a table of 27 values, 3^27 (about 7.6 x 10^12) candidates.", 87),
        c("theorem", "Projections x_j are polymorphisms of every relation, so the indicator problem I_k always has at least k solutions; compositions of polymorphisms are polymorphisms, so Pol(Gamma) is a clone.", 88),
        c("method", "Data compression: polymorphisms let a few seed tuples generate a relation; e.g. a max-closed m x n relation is fixed by m + n row and column minima.", 99),
    ],
    relations=[
        r("requires", "constraint-satisfaction-problem", "observed", "pf7a p.86 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "monotone-boolean-function", "observed", "pf7a p.87: polymorphisms of x <= y (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "csp-indicator-problem", "observed", "pf7a p.87 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M08A70, "pp.86-88: operations preserving relations, the universal-algebra tool for CSP complexity"),
            msc(*M08A40, "p.86: k-ary operations on a finite domain", match="relatedMatch"),
            ccs(*CLP, "p.86: polymorphisms of constraint languages")],
))

R.append(dict(
    id="csp-indicator-problem",
    label="Indicator problem I_k(Gamma)",
    aliases=["indicator problem", "gadget construction via indicator problems"],
    type="problem",
    summary="The CSP whose solutions are the k-ary polymorphisms of a set of relations Gamma: one variable per argument k-tuple with domain D, and one constraint per relation R and k x m matrix of R's tuples. Its solutions also supply gadgets that express new relations from Gamma.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "For Gamma on D = {0..d-1}, I_k(Gamma) has d^k variables [x_1..x_k] with domain D; each m-ary R in Gamma with t tuples contributes t^k m-ary constraints, one per k x m matrix with rows in R, requiring the column-named variables to form a tuple of R. A constraint whose matrix repeats a column has fewer than t ways to be met.", 87),
        c("example", "S_{0,2,3} = 'x + y + z != 1' = {000,011,101,110,111} has exactly nine ternary polymorphisms: 0, 1, x, y, z and the ORs of two or three variables. Columns [001][010][011] of I_3 give R-hat = {000,011,101,111}, so I_3 is a gadget for R-hat from R, simplifying to R-hat(x,y,z) = R(x,y,z) & R(x,z,z).", 88, extra=f"recomputed in {CHK}"),
        c("example", "M = {000,001,011,111} (x <= y <= z) has 20 ternary polymorphisms, more than R's 9, so no gadget for R exists in terms of M; I_4({R}) has 17 solutions and its columns [0101][1010][1100] give the clause T = 'not (x'y'z)' with T(x,y,z) = exists v,w: R(v,w,z) R(v,x,x) R(w,y,y), while R = T(x,y,z) T(y,z,x) T(z,x,y).", 89, extra=f"all recomputed in {CHK}"),
        c("example", "With S = {001,010,100} (one-in-three), the four solutions of I_4({S}) give the 5-ary relation {11001,00100,00111,11101} as columns [1001][1001][0111][0010][1011], using 12 auxiliary variables.", 90, extra=f"recomputed in {CHK}"),
        c("theorem", "The closure of Gamma, Inv(Pol(Gamma)), is the set of relations obtainable as gadgets from Gamma (exercise 409); an equivalent relational-clone description uses the empty and full unary relations, products, projections and equality selections, operations familiar from database joins.", 96),
    ],
    relations=[
        r("specialises", "constraint-satisfaction-problem", "observed", "pf7a p.87: the indicator problem is itself a CSP (sources/registry.tsv:fasc7a.ps.gz)"),
        r("solves", "csp-polymorphism", "observed", "pf7a p.87: its solutions are the k-ary polymorphisms (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M08A70, "pp.87-90: computing polymorphisms and gadgets of constraint languages"),
            ccs(*CLP, "p.87: a CSP constructed from a constraint language")],
))

R.append(dict(
    id="potent-relation-set",
    label="Potent set of relations",
    aliases=["potent relation", "potency", "universal gadget", "essential arity", "ternary shortcut"],
    type="mathematical-object",
    summary="Knuth's term for a set of relations on D whose only polymorphisms are projections; its indicator problems give a universal gadget expressing every relation on D, so CSPs over it are NP-complete.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "Gamma is potent for D if its only polymorphisms are the projections; then any m-ary relation with k tuples on D is expressible from m columns of I_k(Gamma), read off a k x m matrix listing its tuples.", 90),
        c("theorem", "S = {001,010,100} is potent for {0,1} (exercise 400), so every Boolean CSP, in particular 3SAT through four clause gadgets, rewrites to CSPs over S alone with constant-factor growth: CSP(S) is NP-complete, matching the NP-completeness of one-in-three SAT (exercise 7.2.2.2-517).", 90, extra=f"I_k({{S}}) has exactly k solutions for k <= 4 in {CHK}"),
        c("example", "The ternary shortcut {01,12,20,02} is the simplest potent relation for {0,1,2} (exercise 412); I_3 has only three solutions, and columns [122][012][012][102][010] express the relation {10010,21101,22220} with 23 auxiliaries.", 90, extra=f"recomputed in {CHK}"),
        c("theorem", "x != y on d values is not potent but yields NP-complete CSPs (3-colouring for d = 3); it has k d! k-ary polymorphisms (exercise 401), and adding all constant unary relations makes the set potent when d > 2.", 91, extra=f"k <= 3, d = 3 recomputed in {CHK}; the count is restricted to d > 2 in Volume 4 Fascicle 7 (err4f7.textxt:58)"),
        c("definition", "Essential arity ea(f): the number of arguments f depends on; f is full if ea(f) = k, and f has essential arity r iff it equals a full r-ary function of r of its arguments. Example: (x_1 + 2x_2 + ... + kx_k) mod d depends on x_j iff d does not divide j, so ea = k - floor(k/d); for k = 7, d = 3 it is 5.", 91, extra=f"recomputed in {CHK}"),
    ],
    relations=[
        r("requires", "csp-indicator-problem", "observed", "pf7a p.90 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "theorem-7-2-2-3f", "observed", "pf7a p.91 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("reduces-to", "satisfiability-problem", "provisional", "judgement on pf7a p.90: 3SAT reduces to CSP(S) through gadgets; the relation records the reduction's direction loosely"),
        r("applied-to", "graph-coloring", "observed", "pf7a p.91: 3-colouring via a gadget for x != y (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q17, "pp.90-91: NP-completeness of CSPs over relation sets with only projection polymorphisms"),
            msc(*M08A70, "p.90: universal-algebraic criterion for hardness", match="relatedMatch")],
))

R.append(dict(
    id="theorem-7-2-2-3f",
    label="Theorem 7.2.2.3F (one indicator problem decides potency)",
    aliases=["Theorem F (Section 7.2.2.3)"],
    type="theorem",
    summary="For a set of relations Gamma on a domain of size d >= 3, Gamma is potent iff the indicator problem I_d(Gamma) has exactly d solutions.",
    defined_in=["pf7a:7.2.2.3:thm-F"],
    content=[
        c("theorem", "Let Gamma be on D with |D| = d >= 3. Then Gamma is potent iff I_d(Gamma) has exactly d solutions (only the d projections).", 91),
        c("proof", "If some k-ary non-projection polymorphism exists, take k minimal: k < d is impossible (pad it to a d-ary non-projection); k > d forces f to be full (else identifying arguments gives a smaller one), and exercise 420 shows a full polymorphism with k > d has an identification of two arguments with essential arity >= k - 2 > 1, again smaller and not a projection.", 92),
        c("limitation", "Without the theorem, potency needs infinitely many tests (I_k with exactly k solutions for every k); I_6 of the ternary shortcut already has 729 variables.", 91),
    ],
    relations=[
        r("applied-to", "potent-relation-set", "observed", "pf7a p.91 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "csp-indicator-problem", "observed", "pf7a p.91 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M08A40, "pp.91-92: a finite test for an operation clone to be trivial (projections only)"),
            msc(*M68Q17, "p.91: deciding NP-hardness of a constraint language", match="relatedMatch")],
))

R.append(dict(
    id="galois-connection",
    label="Polarity and Galois connection",
    aliases=["polarity", "Galois correspondence", "closure under a polarity", "Pol-Inv Galois connection"],
    type="mathematical-object",
    summary="A binary relation between sets A and B induces order-reversing maps between their subsets (X to the elements related to all of X, and back); the closed subsets on the two sides correspond one to one, reversing inclusion. Applied to 'relation preserved by operation' it pairs relational clones with clones.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "For R between A and B: X up = {y in B : x R y for all x in X}, Y down = {x in A : x R y for all y in Y} (after Birkhoff's Lattice Theory, 1940, section 32). Then X is contained in X up-down, both maps reverse inclusion, X up = X up-down-up, and the closure X up-down is idempotent; closed subsets of A are exactly the sets Y down.", 92, extra="the ground set in the definition was corrected in Volume 4 Fascicle 7 (err4f7.textxt:59)"),
        c("example", "With A = {0,1,2}, B = {0..4} and rows 01010, 10011, 10100, the closed subsets are {}, 0, 1, 2, 01, 12, 012 in A and {}, 0, 3, 02, 13, 034, 01234 in B, seven each; the closure of {0,2} is {0,1,2}.", 92, extra=f"recomputed in {CHK}"),
        c("example", "Suggested infinite instances: divisibility on the positive integers, commuting 2 x 2 integer matrices, and real numbers versus integer polynomials vanishing there (exercises 417-418).", 93),
        c("construction", "With 'relation x is preserved by operation y', the polarities are Pol(Gamma) and Inv(O); closed operation sets are exactly the clones and closed relation sets the relational clones, in inclusion-reversing one-to-one correspondence (exercise 429 for the clone direction).", 95),
    ],
    relations=[
        r("requires", "theorem-7-2-2-3p", "observed", "pf7a p.93 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("applied-to", "clone-of-operations", "observed", "pf7a p.95 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("attributed-to", "person:oystein-ore", "observed", "pf7a p.93: the name 'Galois connection', Trans. Amer. Math. Soc. 55 (1944) (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M06A15, "pp.92-93: polarities, closures and the Galois correspondence of closed sets"),
            msc(*M08A70, "p.95: the Pol-Inv correspondence used for CSP complexity", match="relatedMatch")],
))

R.append(dict(
    id="theorem-7-2-2-3p",
    label="Theorem 7.2.2.3P (closed sets of a polarity correspond)",
    aliases=["Theorem P (Section 7.2.2.3)"],
    type="theorem",
    summary="For a relation between sets A and B, the polarity maps give an inclusion-reversing one-to-one correspondence between the closed subsets of A and those of B.",
    defined_in=["pf7a:7.2.2.3:thm-P"],
    content=[
        c("theorem", "The closed subsets of A and of B are in one-to-one correspondence by X -> X up and Y -> Y down, which are mutually inverse on closed sets, and X_0 is contained in X_1 iff their images satisfy the reverse inclusion.", 93),
        c("example", "In the 3 x 5 example both sides have seven closed sets with mirror-image inclusion diagrams (173); the argument works for infinite A and B alike.", 93, extra=f"bijection recomputed in {CHK}"),
    ],
    relations=[r("applied-to", "galois-connection", "observed", "pf7a p.93 (sources/registry.tsv:fasc7a.ps.gz)")],
    facets=[msc(*M06A15, "p.93: the correspondence theorem for Galois connections")],
))

R.append(dict(
    id="clone-of-operations",
    label="Clone of operations (and relational clone)",
    aliases=["clone", "derived operations", "terms of universal algebra", "relational clone", "Post's lattice"],
    type="mathematical-object",
    summary="The set of all operations expressible as terms over a set of operations O on a domain, i.e. closed under projections and composition; Pol(Gamma) is always a clone, every clone is some Pol(Gamma), and dually the closed relation sets are the relational clones generated by products, projections and equality selections.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "A k-ary operation is in the clone C of O iff it is a projection x_j or g(h_1..h_l) with g in O and each h_i a k-ary member of C; such formulas are terms (drawn as trees with operations at internal nodes, nullary operations included, and variables at leaves); members are derived operators, informally 'combos'. Exercise 421 computes all k-ary members of a clone on a finite domain in principle.", 94),
        c("example", "Over the reals with O = {+}, the k-ary combos are the nonzero linear forms with nonnegative integer coefficients. With O = {x + 2y}, a linear form is a combo iff exactly one coefficient is odd: 6x_1 + 7x_2 + 8x_3 is, 7x_1 + 8x_2 + 9x_3 is not.", 94, extra=f"characterisation (176) checked for k = 3, coefficient sums <= 24 in {CHK}"),
        c("history", "Theorem 7.1.1P says the clone of the median on {0,1} is the monotone self-dual functions; Post (1920) identified every clone on {0,1}, showing e.g. that the threshold functions m_k = [x_1 + ... + x_k > 1] satisfy m_l in clone(m_k) but not conversely for l > k >= 4 (exercise 424).", 95, extra="the m_k claim read only"),
        c("theorem", "Pol(Gamma) is always a clone (projections are polymorphisms and compositions of polymorphisms are polymorphisms); conversely every clone O equals Pol(Inv(O)) (exercise 429). Example: the clone of max consists of the maxima of nonempty sets of arguments, and Inv(max) is the max-closed relations; for a potent Gamma, Pol(Gamma) is just the projections.", 95),
        c("definition", "Relational clone of Gamma: generated from the empty unary relation, the full unary relation D and Gamma by products (concatenating tuples), projections (selecting and repeating coordinates) and equality selections; the closed relation sets Inv(O) are exactly these, and they are the gadgets constructible from Gamma.", 96),
    ],
    relations=[
        r("requires", "galois-connection", "observed", "pf7a p.95 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "csp-polymorphism", "observed", "pf7a p.95 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("generalises", "theorem-7-1-1p", "observed", "pf7a p.95: Theorem 7.1.1P recast as the clone of the median (sources/registry.tsv:fasc7a.ps.gz)"),
        r("attributed-to", "person:emil-post", "observed", "pf7a p.95 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M08A40, "pp.94-95: clones of operations on a set"),
            msc(*M08A70, "pp.95-96: clones and relational clones in CSP complexity", match="relatedMatch")],
))

R.append(dict(
    id="theorem-7-2-2-3d",
    label="Theorem 7.2.2.3D (the CSP dichotomy theorem)",
    aliases=["Theorem D (Section 7.2.2.3)", "CSP dichotomy theorem", "Bulatov-Zhuk dichotomy theorem", "Feder-Vardi dichotomy conjecture"],
    type="theorem",
    summary="For a finite set of relations Gamma on a finite domain, CSPs over Gamma are solvable by a known polynomial-time algorithm if Gamma has a lax weak near-unanimity (LWNU) polymorphism, and NP-complete otherwise.",
    defined_in=["pf7a:7.2.2.3:thm-D"],
    content=[
        c("theorem", "If Gamma (finite, on a finite domain) has an LWNU polymorphism, every CSP over Gamma is decidable by a known polynomial-time algorithm; otherwise the family is NP-complete. The proof is beyond the book: hardness from universal algebra, tractability from the 2017 algorithms of Andrei A. Bulatov and of Dmitriy N. Zhuk.", 97),
        c("history", "Ladner (1975) showed NP-intermediate problems exist if P != NP, so a dichotomy is not automatic; Schaefer (1978) proved it for {0,1} and Bulatov (JACM 2006) for {0,1,2}, where the tractable clones are known.", 97),
        c("theorem", "Equivalent conditions: an LWNU polymorphism exists iff a lax Taylor term exists, iff there are ternary polymorphisms p, q with p(x,y,x) = q(x,y,x) and p(x,y,y) = q(x,x,y) = q(y,x,x) (a lax Maroti pair); tractability therefore depends only on the ternary polymorphisms (exercises 442, 447).", 98),
        c("example", "G = {12,21,13,23,30} on {0..3} has 126760 ternary polymorphisms, four of them LWNU, among them f = (0 present? 0 : 3 present? 3 : median); so CSP(G) is tractable. f is near-unanimous for (x,y) = (0,1), (0,2), (0,3), (1,2), (2,1), (3,1), (3,2) only.", 98, extra=f"recomputed in {CHK}"),
        c("example", "Z = {12,23,31,20,30} has k 4^(4^(k-1) - 3^(k-1)) k-ary polymorphisms but no LWNU, so CSP(Z) can be NP-complete; a gadget for the NP-complete {002,020,200} is built from Z (exercises 400, 452, 453).", 98, extra=f"counts for k <= 3 and the absence of binary and ternary LWNUs recomputed in {CHK}"),
        c("method", "Per-variable domains are reconciled with the single-domain theory by adding the unary relations D minus {a}; this can only remove polymorphisms (exercise 441), makes every polymorphism idempotent, and turns lax WNU and lax Taylor terms into WNU and Taylor terms.", 98),
    ],
    relations=[
        r("requires", "near-unanimity-operation", "observed", "pf7a p.97 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "csp-polymorphism", "observed", "pf7a p.97 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("generalises", "potent-relation-set", "provisional", "judgement: potency (no non-projection polymorphism, p.90) is an extreme case of having no LWNU polymorphism"),
        r("attributed-to", "person:andrei-a-bulatov", "observed", "pf7a p.97 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("attributed-to", "person:dmitriy-n-zhuk", "observed", "pf7a p.97 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("attributed-to", "person:thomas-j-schaefer", "observed", "pf7a p.97: the Boolean case (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q17, "pp.96-98: P versus NP-complete dichotomy for constraint languages"),
            msc(*M08A70, "p.97: universal-algebraic characterisation of tractability", match="relatedMatch"),
            ccs(*CLP, "p.97: complexity classification of constraint languages", match="relatedMatch")],
))

R.append(dict(
    id="near-unanimity-operation",
    label="Near-unanimity (NU) operation and its weakenings",
    aliases=["NU operation", "near unanimity polymorphism", "majority operation", "weak near-unanimity (WNU)", "lax weak near-unanimity (LWNU)", "Taylor term", "Maroti pair", "idempotent operation", "core"],
    type="mathematical-object",
    summary="A k-ary operation (k > 2) returning x whenever all but one argument equal x; weak versions (WNU, lax WNU) only require the k one-off values to agree. NU polymorphisms give decomposable relations with small stubs (Lemma 7.2.2.3N, Algorithm 7.2.2.3N); LWNU polymorphisms are the tractability criterion of Theorem 7.2.2.3D.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "f is idempotent if f(x,...,x) = x; near unanimity (NU) if k > 2 and f(y,x,..,x) = f(x,y,x,..,x) = ... = f(x,..,x,y) = x; weak NU (WNU) if idempotent and those k values merely agree; lax WNU (LWNU) if they agree without idempotence. For k = 2, WNU and LWNU reduce to commutativity. Ternary NU operations are the majority operations.", 97),
        c("definition", "A lax Taylor term is a k-ary polymorphism satisfying k identities f(u_i1..u_ik) = f(v_i1..v_ik) over {x,y} with u_ii != v_ii; Taylor's classic notion adds idempotence. A lax Maroti pair is p, q ternary with p(x,y,x) = q(x,y,x), p(x,y,y) = q(x,x,y) = q(y,x,x).", 98),
        c("theorem", "A relation with a k-ary NU polymorphism is decomposable: it is the intersection of its (k-1)-wise projections; conversely a decomposable relational clone of that kind has a k-ary NU polymorphism (Baker and Pixley 1975; Jeavons, Cohen and Cooper 1998).", 100),
        c("data", "412922 of the 2^27 ternary relations on {0,1,2} have a ternary NU polymorphism, but only 2756 have a Maltsev one (exercise 464).", 103, extra="read only"),
        c("definition", "Gamma is a core if every unary polymorphism is a permutation; a tractable core has a WNU polymorphism (exercise 443), which survives fixing a variable. Y = {001,010,100,222} is tractable but not a core (the constant 2 is a polymorphism).", 106),
    ],
    relations=[
        r("specialises", "csp-polymorphism", "observed", "pf7a p.97 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("generalises", "median-algebra", "provisional", "judgement: the median <xyz> is a ternary NU (majority) operation; pf7a p.103 contrasts NU's 'majority' with Maltsev's 'minority'"),
    ],
    facets=[msc(*M08B05, "pp.97-98: near-unanimity, Taylor and Maroti identities as Mal'tsev-type conditions"),
            msc(*M08A70, "p.97: polymorphism conditions for CSP tractability", match="relatedMatch")],
))

R.append(dict(
    id="maltsev-operation",
    label="Maltsev operation (and Maltsev stubs)",
    aliases=["Mal'tsev operation", "Maltsev polymorphism", "minority-favouring operation", "forking", "Maltsev stub", "Algorithm 7.2.2.3M"],
    type="mathematical-object",
    summary="A ternary operation with f(x,x,y) = y = f(y,x,x). A relation closed under one has transitive level-i forkings, so its tuples form a trie with uniform branching classes and it is generated by a stub containing all its forkings (Lemma 7.2.2.3M), at most m d^2 tuples; Algorithm M (exercise 473) exploits this as Algorithm N does for NU.",
    defined_in=["pf7a:7.2.2.3"],
    content=[
        c("definition", "f is Maltsev if f(x,x,y) = y = f(y,x,x), favouring the 'minority' argument, with no condition on f(x,y,x). Despite many more Maltsev than ternary NU operations, far fewer relations are preserved by one.", 103),
        c("definition", "A level-i forking of an m-ary R is (i, a, a') such that R has tuples agreeing in their first i-1 coordinates with i-th coordinates a and a'. Under a Maltsev polymorphism the level-i forkings are transitive, hence an equivalence on the i-th projection: the trie of R branches by these classes.", 103),
        c("example", "Fig. 120's 9-ary relation P on {0..3}, 64 tuples, is closed under the bitwise parity p(x,y,z) = x xor y xor z; e.g. 001220020, 302100333, 022130321 give 321210032.", 104, extra=f"P recomputed as the closure of (201) in {STB}"),
        c("definition", "A Maltsev stub of R is a subset whose forkings include all of R's; pf7a calls an ordered stub compact if each prefix of length j has at least two more forkings than the prefix of length j-2, so it has at most m d^2 tuples.", 104, extra="Volume 4 Fascicle 7 replaces this rule: compact means no more tuples than forkings (err4f7.textxt:62)"),
        c("example", "(201) lists a 12-tuple compact stub P' of P (one tuple removable, exercise 468); from it Knuth derives a stub (202) for P_3, the 32 tuples of P beginning with 3, e.g. retaining forking (6,1,2) by the tuples 310331123 and 310332023.", 105, extra=f"P' has every forking of P, is compact and has exactly one removable tuple, and the 32/(6,1,2) computations agree, in {STB}"),
        c("data", "Finding: the 9-tuple (202) printed in pf7a generates P_3 under p but lacks the forkings (5,2,3), (5,3,2), (6,0,3), (6,3,0) of P_3, so it is not a Maltsev stub; Knuth's later replacement (202) for Volume 4 Fascicle 7, with 300033003 and 302103233 added, has every forking.", 105, standing="observed", extra=f"our computation in {STB}; err4f7.textxt:63"),
        c("method", "Algorithm M, the Maltsev counterpart of Algorithm N, is left to exercise 473 and printed in its answer; tries represent both stubs and constraint tuples.", 105, extra="answer 473 p.258 not read here; Fascicle 7 amends its steps M1, M5, M7 (err4f7.textxt)"),
    ],
    relations=[
        r("specialises", "csp-polymorphism", "observed", "pf7a p.103 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "lemma-7-2-2-3m", "observed", "pf7a p.104 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("applied-to", "algorithm-7-2-2-3v", "observed", "pf7a p.106: Algorithms M and N supply Algorithm V's representations (sources/registry.tsv:fasc7a.ps.gz)"),
        r("attributed-to", "person:anatoly-maltsev", "observed", "pf7a p.103 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M08B05, "p.103: Mal'tsev identities"),
            msc(*M08A70, "pp.103-105: Maltsev polymorphisms in CSP solving", match="relatedMatch")],
))

R.append(dict(
    id="lemma-7-2-2-3n",
    label="Lemma 7.2.2.3N (NU seeds: equal (k-1)-wise projections suffice)",
    aliases=["Lemma N (Section 7.2.2.3)", "stub", "minimal stub", "compact stub"],
    type="theorem",
    summary="If R has a k-ary near-unanimity polymorphism f, any subset with the same (k-1)-wise projections as R generates R under f; such subsets (stubs) need at most C(m,k-1) d^(k-1) tuples.",
    defined_in=["pf7a:7.2.2.3:lemma-N"],
    content=[
        c("definition", "<R>_f is the least f-closed relation containing R; R' is a seed of R if <R'>_f = R; the k-wise projections of an m-ary R are its projections onto k increasing coordinates.", 99),
        c("theorem", "If f is a k-ary NU polymorphism of R and R' has the same (k-1)-wise projections as R, then R' is a seed of R (proof: the NU identities lift equality of (k-1)-wise projections to k-wise, ..., m-wise; exercise 455).", 99),
        c("example", "With D = {0..3}, k = 3 and f = (x, y, z distinct? 0 : median), a 108-tuple 9-ary relation R closed under f is seeded by nine 9-digit blocks of pi in radix 4 (3.02100333...), and by a 17-tuple minimal stub R' with the same 36 pairwise projections; a tuple is in R iff all its pairwise projections are in R's.", 100, extra=f"all recomputed in {STB}, including the pi blocks and minimality"),
        c("method", "Restricting to tuples beginning with 0 needs care: by <pi R>_f = pi <R>_f, complete the 123-projections of R' (13 triples, completion adds 001, 002, 003, 120, 123) to find witnesses; this yields a 21-tuple stub (196) for the 56 such tuples, compact in its printed order but not minimal (four tuples can go).", 101, extra=f"recomputed in {STB}"),
        c("definition", "A stub ordered as a list is compact if each tuple contributes a projection absent from earlier ones; compact and minimal stubs have at most C(m,k-1) d^(k-1) tuples, e.g. 1,140,000 for d = 10, m = 20, k = 4 against up to 10^20 tuples.", 101),
        c("limitation", "'near uniform polymorphism' on p.100 is corrected to 'near unanimity' in Volume 4 Fascicle 7.", 100, extra="err4f7.textxt:60"),
    ],
    relations=[
        r("requires", "near-unanimity-operation", "observed", "pf7a p.99 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("applied-to", "algorithm-7-2-2-3n", "observed", "pf7a pp.101-102 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M08A70, "pp.99-101: generating relations from small seeds under a polymorphism")],
))

R.append(dict(
    id="lemma-7-2-2-3m",
    label="Lemma 7.2.2.3M (Maltsev seeds: equal forkings suffice)",
    aliases=["Lemma M (Section 7.2.2.3)"],
    type="theorem",
    summary="If R has a Maltsev polymorphism f, any subset with the same forkings as R generates R under f.",
    defined_in=["pf7a:7.2.2.3:lemma-M"],
    content=[
        c("theorem", "If f is a Maltsev polymorphism of R and R' has the same forkings as R, then <R'>_f = R; the level-1 forkings give equal first projections and the later ones give <projection to the first i coordinates of R'> equal to that of R for i = 2..m (exercise 467).", 104),
        c("example", "The 12-tuple P' of (201) has all the forkings of the 64-tuple relation P of Fig. 120 and generates it under bitwise parity.", 105, extra=f"recomputed in {STB}"),
        c("limitation", "The text after the proof says the construction is 'for use in Theorem M'; Volume 4 Fascicle 7 corrects this to Algorithm M.", 104, extra="err4f7.textxt:61"),
    ],
    relations=[r("applied-to", "maltsev-operation", "observed", "pf7a p.104 (sources/registry.tsv:fasc7a.ps.gz)")],
    facets=[msc(*M08A70, "p.104: generating Maltsev-closed relations from forkings")],
))

R.append(dict(
    id="algorithm-7-2-2-3n",
    label="Algorithm 7.2.2.3N (near unanimity CSP solver)",
    aliases=["Algorithm N (Section 7.2.2.3)"],
    type="algorithm",
    summary="An online, polynomial-time 'thought experiment' that solves any CSP whose constraints all have a given k-ary NU polymorphism by maintaining a compact stub of the set of all solutions so far, adding constraints one at a time.",
    defined_in=["pf7a:7.2.2.3:alg-N"],
    content=[
        c("contract", "Input: a k-ary NU operation f on D = {0..d-1}, n > k >= 3 variables, and a stream of constraints each of arity r < k preserved by f (larger ones decompose by Lemma N). Output: a solution, or unsuccessful termination when the constraints so far are unsatisfiable.", 102),
        c("method", "N1 starts from a compact stub of D^n (all tuples with arbitrary values on k-1 chosen coordinates and 0 elsewhere). For each new constraint R on coordinates beta, it rebuilds the stub S from the old stub S_0: for every (k-1)-subset alpha, it closes the projection of S_0 onto alpha joined with beta under f (a dictionary of l-tuples, l <= 2k-2), and for each tuple whose beta-part satisfies R contributes a witnessing tuple of <S_0> (steps N3-N5); S empty means unsatisfiable (N4).", 102, extra="step N5 detail p.103"),
        c("invariant", "S is a compact stub of T = <S_0> ∩ R(j_1..j_r), the set of tuples meeting all constraints so far; contributing a tuple adds it only if it brings a new (k-1)-wise projection.", 102),
        c("cost", "Polynomial for fixed k: step N5 takes time bounded independently of n and runs O(n^(k-1)) times per constraint; the closure applies (144) m^k times where m <= d^l.", 103),
        c("limitation", "Knuth presents it as a thought experiment showing why exponential time is avoidable, not for practical use.", 99),
    ],
    relations=[
        r("solves", "constraint-satisfaction-problem", "observed", "pf7a p.102: f-invariant CSPs (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "lemma-7-2-2-3n", "observed", "pf7a pp.99-102 (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "near-unanimity-operation", "observed", "pf7a p.102 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q25, "pp.99-103: a polynomial-time algorithm for NU-closed CSPs"),
            ccs(*CLP, "p.102: a CSP solver")],
))

R.append(dict(
    id="algorithm-7-2-2-3v",
    label="Algorithm 7.2.2.3V (visiting every solution to a CSP)",
    aliases=["Algorithm V (Section 7.2.2.3)"],
    type="algorithm",
    summary="Visits all solutions of a CSP in lexicographic order, with polynomial delay whenever relations can be represented so that fixing a variable and testing emptiness are polynomial, as for NU- and Maltsev-closed CSPs and for tractable cores.",
    defined_in=["pf7a:7.2.2.3:alg-V"],
    content=[
        c("contract", "Given a representation S_j of T_j = T_0 ∩ (v_1 = a_1) ∩ ... ∩ (v_j = a_j) for the solution set T_0, with S empty iff T empty and a way to pass from S to the representation of T with one more variable fixed, visit every solution in lexicographic order.", 106),
        c("method", "V1 sets a_1..a_n to zeros and builds S_0..S_n; V2 visits a_1..a_n if S_n is nonempty; V3 finds the largest j with S_(j-1) nonempty and a_j < d-1, terminating if none; V4 increments a_j, zeroes a_(j+1)..a_n, updates S_j..S_n and returns to V2.", 106),
        c("theorem", "Polynomial delay holds for the stub-based CSPs of Algorithms M and N, and for any tractable Gamma that is a core, since a tractable core has a WNU polymorphism (exercise 443) and WNU-closure survives fixing a variable; Theorem 7.2.2.3D supplies the polynomial tests.", 106),
        c("limitation", "For a tractable non-core such as Y = {001,010,100,222} it would solve NP-complete problems by ignoring the all-2 solution; yet for Y+ = Y together with all eight tuples over {2,3}, visiting with polynomial delay is possible because the solutions are so numerous (exercise 475); Knuth calls Y+ purely academic.", 106),
    ],
    relations=[
        r("solves", "constraint-satisfaction-problem", "observed", "pf7a p.106: enumerating all solutions (sources/registry.tsv:fasc7a.ps.gz)"),
        r("requires", "theorem-7-2-2-3d", "observed", "pf7a p.106 (sources/registry.tsv:fasc7a.ps.gz)"),
    ],
    facets=[msc(*M68Q25, "p.106: polynomial-delay enumeration of CSP solutions"),
            ccs(*CLP, "p.106: enumerating solutions of a CSP")],
))

if __name__ == "__main__":
    for rec in R:
        L = []
        q = lambda s: json.dumps(s, ensure_ascii=False)  # noqa: E731
        L.append(f"id = {q(rec['id'])}")
        L.append(f"label = {q(rec['label'])}")
        L.append("aliases = [" + ", ".join(q(a) for a in rec["aliases"]) + "]")
        L.append(f"type = {q(rec['type'])}")
        L.append(f'summary = """{rec["summary"]}"""')
        L.append("defined_in = [" + ", ".join(q(a) for a in rec["defined_in"]) + "]")
        L.append("occurs_in = []")

        def inline(d):
            return "{ " + ", ".join(f"{k} = {q(v)}" for k, v in d.items()) + " }"

        L.append("content = [")
        L += [f"  {inline(x)}," for x in rec["content"]]
        L.append("]")
        L.append("relations = [")
        L += [f"  {inline(x)}," for x in rec["relations"]]
        L.append("]")
        L.append("facets = [")
        L += [f"  {inline(x)}," for x in rec["facets"]]
        L.append("]")
        L.append('merged_into = ""')
        open(f"inventory/concepts/{rec['id']}.toml", "w").write("\n".join(L) + "\n")
    print(len(R), "records written")
