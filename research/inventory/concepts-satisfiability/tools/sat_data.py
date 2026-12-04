"""Concept data condensed from Section 7.2.2.2 pp.27-77 of pre-fascicle 6a (alpha test, 23 Sep 2015).

Each content item is (kind, page, text[, pages cited in evidence]). The text is our own wording;
formulas and numbers are restated as facts. Notation: literals l and ~l; F|l is F conditioned on l;
[P] is Iverson's bracket; x1...xn are subscripts; Mmu/Gmu = megamems/gigamems; lg = log base 2.
Relations are (rel, target, page-or-judgement). Facets are (scheme, code, match); write_sat.py
checks every code against the pinned authority file and copies its label into the evidence.
"""

SRC = "sources/registry.tsv:fasc6a.ps.gz"
U = "pf6a:7.2.2.2"
CONCEPTS = []


def C(id, label, type, summary, content, rels=(), facets=(), aliases=(), occurs=(), keep=True):
    CONCEPTS.append(dict(id=id, label=label, type=type, summary=" ".join(summary.split()),
                         content=list(content), relations=list(rels), facets=list(facets),
                         aliases=list(aliases), occurs_in=list(occurs), keep=keep))


M = lambda code, match="broadMatch": ("msc2020", code, match)  # noqa: E731
A = lambda code, match="broadMatch": ("acm-ccs-2012", code, match)  # noqa: E731

CCS_SAT = "10010583.10010717.10010721.10010727"      # Hardware > ... > Theorem proving and SAT solving
CCS_AUTOREASON = "10003752.10003790.10003794"        # Theory of computation > Logic > Automated reasoning
CCS_BACKTRACK = "10003752.10003809.10011254.10011255"  # ... > Algorithm design techniques > Backtracking
CCS_PROOFCX = "10003752.10003777.10003785"           # Theory of computation > Computational complexity > Proof complexity
CCS_THMPROVE = "10010147.10010148.10010149.10010159"  # Computing methodologies > ... > Theorem proving algorithms
CCS_HEUR = "10010147.10010178.10010205.10010206"     # ... > Search methodologies > Heuristic function construction
CCS_DISCSEARCH = "10010147.10010178.10010205.10010207"  # ... > Search methodologies > Discrete space search
CCS_RANDSTRUCT = "10003752.10010061"                 # Theory of computation > Randomness, geometry and discrete structures
CCS_RANDSEARCH = "10003752.10010061.10011795"        # ... > Random search heuristics

# ------------------------------------------------------------------ the problem and its basic operation

C("satisfiability-problem", "Satisfiability (SAT)", "problem", """
Decide whether a set of clauses (a Boolean formula in conjunctive normal form) has a satisfying
assignment; the subject of Section 7.2.2.2.""", [
    ("definition", 27, "Conditioning: for a set of clauses F and a literal l, F|l ('F given l') deletes every clause containing l and deletes ~l from every clause containing ~l. It commutes: F|l|l' = F|l'|l when l' != ~l; for a set L = {l1,...,lk} of strictly distinct literals, F|L = F|l1|...|lk."),
    ("theorem", 27, "F is satisfiable iff F|L is the empty set of clauses for some set L of strictly distinct literals; such an L satisfies every clause of F. An instance containing the empty clause is unsatisfiable; the empty instance is trivially satisfiable."),
    ("definition", 30, "A partial assignment fixes some variables and leaves the rest unknown; it is consistent with F if no clause has all its literals false. Solvers keep the partial assignment consistent and try to extend it to a consistent total assignment."),
    ("construction", 28, "Standard internal encoding used by all the algorithms of the section: variable xk has literals 2k (xk) and 2k+1 (~xk), so ~l = l XOR 1 and |l| = l >> 1; with variables x1...xn the 2n literals occupy 2 <= l <= 2n+1 (eq. (57))."),
    ("assumption", 27, "3SAT is the 'poster child' of NP-completeness: every problem in NP (yes/no questions of size N whose affirmative answers are checkable in N^O(1) steps) can be recast as an equivalent 3SAT instance without great growth (to be shown in Section 7.9)."),
    ("limitation", 35, "Unsatisfiable instances are the better benchmarks: on satisfiable ones performance varies wildly because a solution may be hit by luck. The unsatisfiable family langford(4k+1), easy to refute by a parity argument (beginning of Chapter 7), is very hard for SAT solvers."),
], rels=[
    ("reduces-to", "exact-cover-problem", "judgement: listed as an application of SAT encodings (pf6a p.5, 'Exact covering'); direction recorded as exact cover encoded in SAT"),
], facets=[M("68R07", "exactMatch"), M("03B05", "relatedMatch"), A(CCS_SAT, "broadMatch"), A(CCS_AUTOREASON, "broadMatch")])

C("dpll-procedure", "DPLL algorithm (SAT by partial assignment and backtracking)", "technique", """
Solve SAT by extending a partial assignment one literal at a time, setting forced literals
before any two-way branch, and backtracking when a clause is falsified.""", [
    ("definition", 32, "'DPLL algorithm' now names SAT solving by partial assignment and backtracking in general, after Davis, Putnam, Logemann and Loveland."),
    ("method", 27, "Recursive skeleton B(F) (eq. (56)): return the empty set if F is empty; return failure if F contains the empty clause; otherwise pick a literal l of F and recurse on F|l, adding l to a successful answer, and if that fails recurse on F|~l, adding ~l; if both fail, fail."),
    ("method", 32, "The original program recognised clauses shrinking to size 1 and literals no longer occurring in unsatisfied clauses, put their variables on a 'ready list', and fixed them before any two-way branching."),
    ("history", 32, "First computer SAT solver: M. Davis, G. Logemann and D. Loveland, CACM 5 (1962), 394-397, building on Davis and H. Putnam, JACM 7 (1960), 201-215; memory was so scarce that each search-tree node's data was written to magnetic tape and restored from the latest tape records on backtracking."),
], rels=[
    ("specialises", "backtracking", "pf6a p.27-28 (backtracking applied to clauses)"),
    ("applied-to", "satisfiability-problem", "pf6a p.32"),
    ("requires", "unit-propagation", "pf6a p.32"),
], facets=[M("68R07"), M("68T20", "relatedMatch"), A(CCS_SAT), A(CCS_BACKTRACK, "broadMatch")],
  aliases=["DPLL", "Davis-Putnam-Logemann-Loveland procedure"])

C("pure-literal", "Pure literal", "mathematical-object", """
A literal whose complement occurs in no (active) clause; it can be set true without loss.""", [
    ("definition", 29, "If no clause contains ~l, asserting l cannot falsify anything, so l may be assumed true without loss of generality."),
    ("method", 29, "Algorithm A detects pure literals from its occurrence counts and records them with move codes 4 and 5, avoiding a two-way branch."),
    ("limitation", 31, "Lazy (watched-literal) structures lack the occurrence counts needed to recognise pure literals; in practice the shortcut matters little, since problems it helps are usually solved quickly without it."),
    ("theorem", 44, "A pure literal is the one-literal case of an autarky."),
], rels=[
    ("specialises", "autarky", "pf6a p.44"),
], facets=[M("68R07", "relatedMatch")])

C("autarky", "Autarky", "mathematical-object", """
A set of literals that satisfies every clause it touches; it may be assumed true without loss of
satisfiability.""", [
    ("definition", 44, "An autarky for F is a set A = {a1,...,at} of strictly distinct literals such that every clause of F either contains some literal of A or contains no literal of ~A = {~a1,...,~at}: every clause that A touches, A satisfies."),
    ("theorem", 44, "Autarky principle: if A is an autarky, F is satisfiable iff F|A is; so all of A may be asserted without loss."),
    ("proof", 44, "The clauses untouched by A form a subset of F and are satisfiable if F is (and they are exactly F|A); A itself satisfies every touched clause, and the two assignments involve disjoint variables."),
    ("method", 44, "Lookahead detects autarkies cheaply: if asserting l0 and propagating creates no new binary clause (weight w = 0 in (72)) and no conflict, the literals fixed form an autarky, so l0 is forced (step X9)."),
], rels=[
    ("generalises", "pure-literal", "pf6a p.44"),
    ("applied-to", "satisfiability-problem", "pf6a p.44"),
], facets=[M("68R07", "relatedMatch"), M("03B05", "relatedMatch")])

# ------------------------------------------------------------------ data-structure techniques

C("watched-literals", "Watched literals (lazy clause data structure)", "data-structure", """
Each clause watches one non-false literal; only the clauses watching a literal must be visited
when it becomes false, and nothing is updated on backtracking.""", [
    ("definition", 30, "In a consistent partial assignment every clause has a non-false literal; keep one of them first in the clause as its 'watchee'. When the watchee becomes false, swap in another non-false literal of the clause; if none exists the clause has become a unit (or empty)."),
    ("construction", 30, "Per literal l a singly linked watch list W_l of the clauses currently watching l; one link per clause, 2n + m links in total, against two links per cell for the doubly linked occurrence lists of Algorithm A."),
    ("invariant", 30, "Backtracking needs no update of the watch lists: undoing assignments only turns known values into unknown ones, so it never makes a watched literal false. This is why such structures are called lazy, as against the eager structures of Algorithm A."),
    ("method", 32, "Unit clauses can be detected by inspecting watches alone (Algorithm D's active ring), as Brown and Purdom showed."),
    ("limitation", 31, "No occurrence counts are kept, so pure literals cannot be identified."),
    ("history", 30, "C. A. Brown and P. W. Purdom, Jr., IEEE Trans. PAMI-4 (1982), 309-316, introduced watched literals."),
], rels=[
    ("applied-to", "satisfiability-problem", "pf6a p.30"),
    ("applied-to", "unit-propagation", "pf6a p.32"),
], facets=[M("68P05", "broadMatch"), M("68R07", "relatedMatch"), A(CCS_SAT, "relatedMatch")],
  aliases=["watch lists", "lazy data structure (SAT)", "two-watched-literal scheme"])

C("unit-propagation", "Unit propagation", "technique", """
Repeatedly assert the remaining literal of any clause whose other literals are all false,
before branching.""", [
    ("definition", 31, "A unit clause (l) forces l to be true, so no two-way branch is needed while one exists; a literal is forced when the current assignment L reduces some clause C to C|L = (l)."),
    ("data", 31, "Unit clauses are almost ubiquitous in practice; with forced moves the actual search trees often have only dozens of branch nodes instead of thousands or millions."),
    ("method", 37, "Eager binary propagation (eq. (62)): units arise from binary clauses, so keep for each literal l the list BIMP(l) of literals implied by l; breadth-first over a stack R: push l, then for each newly stacked literal push every not-yet-fixed member of its BIMP list, jumping to a changeable CONFLICT step if an implied literal is already false."),
    ("assumption", 36, "Its speed dominates practical performance: high-speed propagation of the consequences of each new value is 'extremely important', which justifies data structures designed for it."),
], rels=[
    ("applied-to", "satisfiability-problem", "pf6a p.31"),
    ("requires", "watched-literals", "judgement: one of the two mechanisms the pages give (lazy watches, eager BIMP tables)"),
], facets=[M("68R07", "relatedMatch"), A(CCS_SAT, "relatedMatch")],
  aliases=["forced moves from unit clauses", "Boolean constraint propagation"])

# ------------------------------------------------------------------ Algorithms A, B, D

LANGFORD_DATA = [
    ("data", 34, "langford(5) (213 clauses, 480 cells, 28 variables): A 5379+108952 mems, 10552 bytes, 705 nodes; B 1206+30789 mems, 4320 bytes, 771 nodes; D 1417+28372 mems, 4589 bytes, 11 nodes (first figure = initialisation mems)."),
    ("data", 35, "langford(9) (1722 clauses, 3702 cells, 104 variables): A 332.0 Mmu, 1,405,230 nodes; B 53.4 Mmu, 1,654,352 nodes; D 23.4 Mmu, 6093 nodes. langford(13) (5875 clauses, 228 variables): A 2699.1 Gmu, 8.7 giganodes; B 305.2 Gmu, 10.6 giganodes; D 71.7 Gmu, 14.0 meganodes. Satisfiable langford(16) (11494 clauses, 352 variables): A 11262.6 Mmu, 28.8 meganodes; B 932.1 Mmu, 40.9 meganodes; D 4.9 Mmu, 167 nodes."),
    ("data", 35, "waerden(3,10;97) (2779 unsatisfiable clauses, 97 variables): A 150.9 Gmu, 106.7114 meganodes; B 6.2 Gmu, 106.7116 meganodes; D 1430.4 Gmu, 102.7 meganodes. Satisfiable waerden(3,10;96) (2721 clauses, 96 variables): A 96.9 Mmu, 72.9 kilonodes; B 12.4 Mmu, 207.7 kilonodes; D 57962.8 Mmu, 4447.7 kilonodes."),
]

C("algorithm-7-2-2-2a", "Algorithm 7.2.2.2A (Satisfiability by backtracking)", "algorithm", """
Backtracking over x1, x2, ... in fixed order with eager doubly linked occurrence lists, choosing
the polarity that satisfies more clauses and exploiting pure literals.""", [
    ("contract", 28, "Input: nonempty clauses C1...Cm on variables x1...xn (n > 0). Output: a satisfying assignment if and only if one exists; progress recorded as move codes m1...mn."),
    ("construction", 28, "Data: every clause is a run of cells START(i)+j, 0 <= j < SIZE(i); cell p holds literal L(p), doubly linked occurrence links F(p), B(p) and clause number C(p); cells 0..2n+1 are list heads, and C(l) for a head is the number of active clauses containing l. Literals sit in decreasing order inside each clause, so the variable being set (always the smallest unset one) is at the right end and is removed or restored just by changing SIZE."),
    ("method", 28, "At depth d branch on x_d: try first the literal l in {2d, 2d+1} occurring in more active clauses (ties: x_d = 0); remove ~l from active clauses, failing if a clause would become empty; then suppress the clauses containing l (now satisfied) and descend. On failure try the other polarity; when both fail, backtrack, reactivating the clauses and reinstating the literals in reverse order. Success when the chosen literal occurs in all a remaining active clauses."),
    ("invariant", 28, "a = number of active (unsatisfied) clauses; d - 1 = number of variables already set; occurrence counts C(l) count active clauses only."),
    ("definition", 29, "Move codes: m_j = 0/1 trying x_j = 1/0 with the other value untried; 2/3 trying x_j = 1/0 after the other failed; 4/5 trying x_j = 1/0 because the complementary literal does not occur (pure literal). The string m1...md increases lexicographically during the run, so it serves as a progress indicator; a solution is read off as x_j = 1 - (m_j & 1)."),
    ("example", 29, "On the satisfiable clauses R' of (7) it goes straight to m1m2m3m4 = 1014 (x = 0101); on the eight unsatisfiable clauses R of (6) it passes through the code strings of (58) and the search tree of Fig. 38."),
    *LANGFORD_DATA,
    ("cost", 34, "Fewer nodes than Algorithm B (pure literals) but much more work per node; Algorithm B is more than three times faster on langford(5)."),
], rels=[
    ("solves", "satisfiability-problem", "pf6a p.28"),
    ("implements", "backtracking", "pf6a p.27-28"),
    ("implements", "pure-literal", "pf6a p.29"),
    ("implements", "dancing-links", "judgement: doubly linked lists with deletion and reinstatement 'based on our experience with exact cover problems' (pf6a p.28)"),
], facets=[M("68R07"), M("68W40", "relatedMatch"), A(CCS_SAT), A(CCS_BACKTRACK)])

C("algorithm-7-2-2-2b", "Algorithm 7.2.2.2B (Satisfiability by watching)", "algorithm", """
Algorithm A rebuilt on watched literals: one literal field per cell, one watch list per literal,
no work at all when backtracking.""", [
    ("contract", 31, "Input: nonempty clauses C1...Cm on x1...xn in the lazy representation. Output: a satisfying assignment iff one exists, with move codes m1...mn as in Algorithm A (codes 0-3 only)."),
    ("construction", 30, "Data: cells hold only L(p); clause j occupies START(j) up to START(j-1)-1; its watched literal is the one at START(j); LINK(j) chains the clauses watching the same literal, from the head W_l."),
    ("method", 31, "At depth d set m_d = [W_2d = 0 or W_2d+1 != 0] and l = 2d + m_d: make x_d true only if some clause watches ~x_d and none watches x_d, i.e. prefer the polarity whose falsified literal is watched by nobody, with ties going to x_d = 0. Making l true, every clause watching ~l must move its watch to a literal that is not false; if some clause cannot, try the other polarity, then backtrack. The emptied list W_~l is cleared and the depth advances."),
    ("invariant", 30, "Every clause watches a literal that is not false under the current partial assignment."),
    ("assumption", 31, "Ties go to x_d = 0 (as in A), because human-designed instances tend to have solutions made of mostly false literals."),
    ("cost", 31, "'Almost unbelievably short'; probably the simplest SAT solver that is efficient on problems of modest size. More nodes than A (no pure literals) but much less work per node: more than three times faster than A on langford(5), and on waerden(3,10;97) 6.2 Gmu against A's 150.9 and D's 1430.4."),
    *LANGFORD_DATA[1:],
], rels=[
    ("solves", "satisfiability-problem", "pf6a p.31"),
    ("variant-of", "algorithm-7-2-2-2a", "pf6a p.30"),
    ("implements", "watched-literals", "pf6a p.30-31"),
], facets=[M("68R07"), A(CCS_SAT), A(CCS_BACKTRACK)])

C("algorithm-7-2-2-2d", "Algorithm 7.2.2.2D (Satisfiability by cyclic DPLL)", "algorithm", """
Watched-literal backtracking that branches only after a cyclic scan of the unset variables finds no
unit clause.""", [
    ("contract", 33, "Input: nonempty clauses on x1...xn with watch lists. Output: a solution iff the clauses are satisfiable; progress in indices h1...hn (x_{h_d} is set at depth d) and move codes m0...mn."),
    ("construction", 32, "Active ring: a circular list, via NEXT, of the unset variables whose watch lists are not both empty, with tail t and head h = NEXT(t) (t = 0 when empty)."),
    ("method", 33, "Walk around the ring from the tail asking, for each variable, whether either of its literals is now a unit (exercise 129's test yields f = [2h unit] + 2[2h+1 unit]). Both units: conflict, backtrack. One unit: set it as a forced move (code 4 or 5). Only if a full circuit finds no unit, branch two ways on the first ring variable with Algorithm B's polarity rule. The chosen variable leaves the ring, its value is set and the watches on its false literal are moved (exercise 130). On backtracking, variables regain the unset state and re-enter the ring at the left when their watch lists are nonempty."),
    ("definition", 34, "Move codes as in A except that 4 and 5 now mean 'forced by a unit clause'; the number of two-way branch nodes is the number of times a code 0 or 1 is set."),
    ("example", 32, "Trace on waerden(3,3;9) (32 clauses, table (59)): the ring starts as (1234567), since 8 and 9 are not watched; the scan continues cyclically after the last forced variable so that recently examined clauses are not revisited at once."),
    ("example", 34, "On langford(5) a code string 1255555555555555114545545 occurs (eq. (60)): only four two-way branches among many forced moves."),
    *LANGFORD_DATA,
    ("limitation", 35, "Each node is expensive; when unit clauses do not shrink the search tree (waerden(3,10;97), waerden(3,10;96)) D loses badly, e.g. 1430.4 Gmu against B's 6.2 Gmu."),
], rels=[
    ("solves", "satisfiability-problem", "pf6a p.33"),
    ("variant-of", "algorithm-7-2-2-2b", "pf6a p.32"),
    ("implements", "watched-literals", "pf6a p.32"),
    ("implements", "unit-propagation", "pf6a p.32-33"),
    ("implements", "dpll-procedure", "pf6a p.32-33"),
], facets=[M("68R07"), A(CCS_SAT), A(CCS_BACKTRACK)])

# ------------------------------------------------------------------ Algorithm L and its lookahead

C("algorithm-7-2-2-2l", "Algorithm 7.2.2.2L (Satisfiability by DPLL with lookahead)", "algorithm", """
A DPLL solver for clauses of size <= 3 built on eager binary-implication tables, ternary-pair
tables and graded 'degrees of truth', with a lookahead procedure choosing each branch.""", [
    ("contract", 38, "Input: nonempty clauses of size at most 3 on x1...xn (exercise 143 extends the algorithm to longer clauses). Output: a solution iff the clauses are satisfiable."),
    ("construction", 36, "BIMP(l): the literals implied by l through current binary clauses; a binary clause (u OR v) puts u in BIMP(~v) and v in BIMP(~u); sequential lists of length BSIZE(l), memory allocated by the buddy system."),
    ("construction", 36, "TIMP(l): pairs (u,v) whose clause (u OR v) becomes binary when l is true; a ternary clause (u OR v OR w) contributes (v,w) to TIMP(~u), (w,u) to TIMP(~v) and (u,v) to TIMP(~w), the three pairs linked cyclically (eq. (61)); allocated once, since no ternary clauses are generated; active pairs are swapped to the first TSIZE(l) slots."),
    ("definition", 37, "Degrees of truth: x_k is true with degree D if VAL[k] = D and false with degree D if VAL[k] = D+1 (D even). RT = 2^32 - 2 ('real truth'), NT = 2^32 - 4 ('near truth'), PT = 2^32 - 6 ('proto truth'), and lower even degrees down to 2. A literal is fixed in context T iff VAL[|l|] >= T; fixed true if moreover the parity agrees with l."),
    ("construction", 37, "Stack R0...R_{E-1} (E <= n) of literals given values; free variables kept as the first N entries of a permutation VAR with inverse INX, so fixing is a swap and unfixing just increments N; ISTAMP/IST(l)/ISTACK (eq. (63)) record the old BSIZE(l) once per round so the BIMP tables can be downdated on backtracking."),
    ("method", 38, "Each node first calls Algorithm X (unless forced literals are pending), which may finish, report a conflict, or force literals and score candidates. The branch literal and all forced literals are propagated through BIMP at near truth; then each nearly true literal is promoted to real truth, scanning its TIMP pairs (u,v): satisfied pairs are ignored, a pair with both literals false is a conflict, one false literal forces the other, and otherwise the new binary clause (u OR v) is added to BIMP, except that if ~v is already in BIMP(~u) then u is forced (both v and ~v would follow from ~u), and nothing is added if the clause already exists. Conflicts undo near truths, then real truths (reactivating TIMP pairs), downdate BIMP sizes, then try the complementary branch or backtrack."),
    ("method", 39, "Exercise 139 adds 'compensation resolvents', further implications deduced when a binary clause is added."),
    ("data", 39, "Algorithm D / L0 (L with the trivial branch choice) / L+ (L with all lookahead heuristics): waerden(3,10;97) 1430 Gmu, 103 meganodes / 391 Gmu, 31 meganodes / 772 Mmu, 4672 nodes; langford(13) 71.7 Gmu, 14.0 meganodes / 21.5 Gmu, 10.9 meganodes / 45.7 Gmu, 944 kilonodes; rand(3,420,100,0) 184 Mmu, 34 kilonodes / 34 Mmu, 7489 nodes / 626 kilomems, 19 nodes."),
    ("data", 40, "The 420 random ternary clauses rand(3,420,100,0) cost Algorithm B 80.1 teramems and a search tree of 4.50 teranodes."),
    ("cost", 39, "Faster propagation alone (L0) makes L about three times faster than D; a sophisticated lookahead gains another factor of 10 or more on significant problems."),
    ("data", 46, "On rand(3,2062,500,314), 2062 random ternary clauses on 500 variables, L proves unsatisfiability with 684,433,234,661 memory accesses and a search tree of 9,530,489 nodes; none of the other solvers of the section handles such random problems in reasonable time (exercise 173 gives ablations)."),
    ("history", 37, "Degrees of truth follow M. Heule, M. Dufour, J. van Zwieten and H. van Maaren, LNCS 3542 (2005), 345-359."),
], rels=[
    ("solves", "satisfiability-problem", "pf6a p.38"),
    ("implements", "dpll-procedure", "pf6a p.38"),
    ("implements", "unit-propagation", "pf6a p.36-37"),
    ("implements", "lookahead-sat-solving", "pf6a p.39-40"),
    ("requires", "algorithm-7-2-2-2x", "pf6a p.38 step L2"),
], facets=[M("68R07"), M("68T20", "relatedMatch"), A(CCS_SAT), A(CCS_BACKTRACK)])

C("lookahead-sat-solving", "Lookahead (for SAT branching)", "technique", """
Before branching, tentatively assert candidate literals and propagate, to find forced literals,
conflicts and autarkies and to score how much each choice would simplify the problem.""", [
    ("assumption", 40, "Spending a hundred times as much work per node pays when it shrinks the search tree a thousandfold."),
    ("method", 40, "Three stages: preselecting promising free variables by cheap scores, nesting the candidates so they can share implied computation, and exploring each candidate's immediate consequences."),
    ("method", 42, "Failed literal: if propagating l leads to a contradiction, ~l must hold whenever the clauses are satisfiable; it is forced (made proto true) at once."),
    ("method", 43, "Windfall: a ternary clause (~L OR u OR v) whose L became true and u false as consequences of asserting l0 yields the binary clause (~l0 OR v) for the current subproblem."),
    ("method", 45, "Necessary assignment: a literal implied both by l0 (through lookahead) and by ~l0 (through BIMP) is forced."),
    ("data", 39, "With all lookahead heuristics (L+) against none (L0): waerden(3,10;97) 772 Mmu vs 391 Gmu; rand(3,420,100,0) 19 nodes vs 7489 nodes."),
    ("history", 40, "The recommended procedure follows Marijn Heule's lookahead solver march as it existed in 2013."),
], rels=[
    ("applied-to", "satisfiability-problem", "pf6a p.39-40"),
    ("requires", "unit-propagation", "pf6a p.41"),
    ("requires", "autarky", "pf6a p.44"),
    ("specialises", "backtracking", "judgement: the lookahead idea of Section 7.2.2 (pf5b p.10) specialised to clauses"),
], facets=[M("68R07", "relatedMatch"), M("68T20", "broadMatch"), A(CCS_HEUR, "relatedMatch")],
  aliases=["lookahead SAT solver", "failed-literal detection"])

C("algorithm-7-2-2-2x", "Algorithm 7.2.2.2X (Lookahead for Algorithm L)", "algorithm", """
Algorithm L's per-node lookahead: preselect candidates by iterated scores, nest them in a forest,
and explore each by propagation at graded truth degrees, forcing failed literals and scoring the
rest.""", [
    ("contract", 44, "Called at step L2 with L's data structures. Puts U >= 0 forced literals in FORCE and ends by (i) satisfying all clauses, (ii) finding a contradiction, or (iii) computing scores H(l) from which L3 chooses a branch literal; it may also add binary clauses."),
    ("formula", 40, "Rough score (64): h(l) = 0.1 + alpha * sum over u in BIMP(l), u not fixed, of h^(u) + sum over (u,v) in TIMP(l) of h^(u) h^(v), with alpha a magic constant (typically 3.5) and h^ = h normalised so that the sum over all free literals is 2N (average 1)."),
    ("formula", 40, "Refinement (65): h'(l) = 0.1 + alpha * sum_{u in BIMP(l), u free} h(u)/h_ave + sum_{(u,v) in TIMP(l)} (h(u)/h_ave)(h(v)/h_ave), with h_ave = (1/2N) sum_l h(l). Near the root (d <= 1) start from h = 1 and refine about five times; deeper, start from the parent's scores and refine once."),
    ("formula", 40, "Candidate limit (66): C_max = max(C0, C1/d), typically C0 = 30, C1 = 600."),
    ("method", 41, "Preselection: prefer 'participants' (variables some literal of which played u or v in step L8 above this node) over 'newbies', to keep focus while backtracking; rate x by r(x) = h(x) h(~x); while more than 2 C_max candidates remain, drop those rated above the mean (stop if none are dropped); then keep the top C_max."),
    ("formula", 41, "Sharper score (67): H(l) = sum of h(u) h(v) over all binary clauses (u OR v) that asserting l would create in step L9; computed by simulating L4-L9 without changing BIMP."),
    ("example", 41, "waerden(3,3;9) at the root: H(1) = 168.6, H(2) = 157.3, H(3) = 233.4, H(4) = 231.8, H(5) = 284.0 (with symmetry H(6) = H(~6) = H(4), etc.), so the best branch is on x5."),
    ("method", 42, "Nesting: the candidate literals and their BIMP implications form a dependency digraph; its strong components (Tarjan) give: unsatisfiable if l and ~l share a component, else one representative per component (S <= 2C of them). A spanning subforest (the lookahead forest) lets a literal inherit everything implied by its parent."),
    ("construction", 42, "Visit the forest in preorder and assert each literal at truth degree twice its postorder rank (eq. (70)); then, during the lookahead on a node, exactly its ancestors' consequences are visible, because u is a proper ancestor of v iff u precedes v in preorder and follows it in postorder (exercise 2.3.2-20)."),
    ("invariant", 43, "On the stack R the truth degrees never increase from bottom to top (eq. (71)): VAL[|R_{j-1}|] | 1 >= VAL[|R_j|] for 1 < j < E; real truths lie at the bottom, then near truths, proto truths and lower degrees."),
    ("method", 43, "Exploration (72): for each forest literal l0 at degree T, propagate through BIMP, scan the TIMP pairs of each newly true literal, accumulate w = sum h(u)h(v) over pairs with both literals free, propagate pairs with one false literal and record those as windfalls W_i, then add the binary clauses (~l0 OR W_i)."),
    ("method", 44, "Outcomes per literal: a conflict makes ~l0 proto true (forced); w = 0 means the consequences of l0 form an autarky, so l0 is forced, or else the clause (l0 OR ~PARENT(l0)) is added (exercise 166); literals implied by both l0 and ~l0 are forced (exercise 167). The forest is swept repeatedly, BASE rising by 2S per pass and staying below PT, until a full pass forces nothing new."),
    ("history", 40, "Based on M. Heule's lookahead solver march (2013)."),
], rels=[
    ("implements", "lookahead-sat-solving", "pf6a p.40-44"),
    ("implements", "autarky", "pf6a p.44"),
    ("implements", "strong-component", "pf6a p.41-42"),
    ("requires", "algorithm-7-2-2-2l", "pf6a p.44"),
    ("requires", "algorithm-7-2-2-2y", "pf6a p.45 step X10"),
], facets=[M("68R07", "relatedMatch"), M("68T20", "relatedMatch"), A(CCS_SAT, "relatedMatch"), A(CCS_HEUR, "relatedMatch")])

C("algorithm-7-2-2-2y", "Algorithm 7.2.2.2Y (Double lookahead for Algorithm X)", "algorithm", """
A second level of lookahead under the hypothesis l0, run only when l0's score exceeds a
self-tuning trigger, to discover that l0 fails or implies new binary clauses.""", [
    ("contract", 45, "Called in step X10 for a literal l0 under lookahead. Tentatively asserts further literals l^0 under the hypothesis l0, to find branches that die early: new implications of l0 (binary clauses (~l0 OR W_k)) or a proof that l0 is false."),
    ("definition", 45, "Double truth DT bounds a band of truth degrees between the current context T and DT, of width set by a parameter Y (typically below 10); literals fixed at level DT are conditionally true or false ('Dtrue', 'Dfalse') given l0. Double truth is less trustworthy than proto truth."),
    ("method", 45, "The inner loop (73) is (72) without the weight computation: propagate binary implications and act only on ternary pairs with one false literal or two false literals (conflict). A conflict on l^0 makes ~l^0 Dtrue and records it as a new implication of l0; a conflict at the top level makes l0 proto false."),
    ("method", 46, "Self-tuning trigger tau (initially 0): double-look only if H(l0) > tau, otherwise decay tau to beta*tau (damping factor beta, typically 0.999); after a double look that fails to refute l0, set tau = H(l0). DFAIL(l0) = ISTAMP prevents repeating l0 in the same round; it is skipped if T + 2S(Y+1) > PT."),
    ("example", 45, "On waerden(3,3;9) with Y = 8 and S = 8, DT = 130; double lookahead below literal 1 reaches a contradiction that makes 1 proto false before Algorithm X even looks at literal 2."),
    ("history", 46, "Trigger mechanism from M. Heule and H. van Maaren, LNCS 4501 (2007), 258-271."),
], rels=[
    ("implements", "lookahead-sat-solving", "pf6a p.45"),
    ("requires", "algorithm-7-2-2-2x", "pf6a p.45"),
], facets=[M("68R07", "relatedMatch"), A(CCS_HEUR, "relatedMatch")], aliases=["double lookahead"])

# ------------------------------------------------------------------ random clauses (pp.47-54)

C("random-k-sat", "Random k-SAT", "mathematical-object", """
The probability model of m random k-clauses on n variables, studied through the chance of
satisfiability, the number of solutions, and the stopping time at which satisfiability is lost.""", [
    ("definition", 47, "There are N = 2^k C(n,k) clauses of k distinct variables. q_m = Q_m / C(N,m) is the probability that m distinct random clauses are satisfiable, Q_m counting the m-sets of clauses satisfied by at least one vector x1...xn."),
    ("data", 47, "Exact for k = 3, n = 5 (N = 80, Fig. 40): q20 ~ 0.776, q30 ~ 0.179, q40 ~ 0.016; q8 < 1 already (exercise 179); Q70 = 32 and q70 = 32/1646492110120 ~ 2*10^-11. Each vector satisfies exactly (2^k - 1) C(n,k) = (1 - 2^-k) N of the k-clauses."),
    ("data", 48, "Number T_m of satisfying vectors for k = 3, n = 5 (Fig. 41): T0 = 32, T1 = 28, T2 is 24, 25 or 26 with probabilities (2200, 480, 480)/3160 (mean ~ 24.5, sd ~ 0.743); T20 ~ 1.47 +- 1.17, equal to 1 more than 33% of the time, Pr(T20 > 4) ~ 0.013; T30 ~ 0.20 +- 0.45, below 2 more than 98% of the time but up to 11; Pr(T40 > 1) < 1/4700."),
    ("formula", 48, "Stopping time P (number of clauses received when they first become unsatisfiable): Pr(P = m) = p_m = q_{m-1} - q_m; by summation by parts E P = sum_m q_m (74) and E P^2 = sum_m (2m+1) q_m (75)."),
    ("data", 49, "For n = 5 the stopping times are 4.06 +- 1.19 (1SAT), 11.60 +- 3.04 (2SAT), 25.22 +- 5.98 (3SAT; variance ~ 35.73), 43.39 +- 7.62 (4SAT). S_{k,n} = E P_{k,n} (eq. (76))."),
    ("definition", 49, "The natural generator samples clauses with replacement (all N^m sequences equally likely); its satisfiability probability q^_m satisfies q^_m >= q_m, never reaches 0 while q_N = 0, and differs noticeably from q_m when N is small (birthday paradox)."),
    ("formula", 50, "q^_m = sum_{t=0}^{N} {m over t} t! q_t C(N,t) / N^m (eq. (77), Stirling subset numbers); for the stopping time with replacement, E P^ = sum_{m=0}^{N-1} N/(N-m) q_m (78) and E P^2 = sum_{m=0}^{N-1} N/(N-m) q_m (1 + 2(N/(N-1) + ... + N/(N-m))) (79)."),
    ("data", 50, "For k = 3, n = 5 the stopping time with replacement is 30.58 +- 9.56, noticeably above P's; for large n, q^_m and q_m are essentially indistinguishable."),
    ("definition", 50, "S_k(m,n) = Pr(m random kSAT clauses, sampled with replacement, are satisfiable) (eq. (80)); instances rand(k,m,n,seed) are generated pseudorandomly."),
    ("limitation", 47, "Real-world instances are highly nonrandom, and deviations from randomness change running times dramatically, so random-clause theory can mislead about practice; exact formulas seem out of reach for n > 5 (p.50)."),
], rels=[
    ("specialises", "satisfiability-problem", "pf6a p.47"),
    ("requires", "stirling-subset-number", "pf6a p.50 eq. (77)"),
], facets=[M("68Q87"), M("60C05", "relatedMatch"), M("68R07", "relatedMatch"), A(CCS_RANDSTRUCT, "broadMatch")],
  aliases=["random satisfiability", "rand(k,m,n,seed)"])

C("sat-threshold", "Satisfiability threshold (phase transition of random k-SAT)", "mathematical-object", """
The clause density alpha_k at which random k-SAT abruptly turns from almost surely satisfiable to
almost surely unsatisfiable.""", [
    ("definition", 50, "alpha_k = lim_{n -> infinity} S_{k,n}/n (eq. (81)), where S_{k,n} is the expected stopping time of random kSAT on n variables."),
    ("data", 50, "Selman, Mitchell and Levesque (Artificial Intelligence 81 (1996), 17-29) observed a dramatic drop in satisfiability of random 3SAT beyond about 4.27n clauses, sharpening as n grows (Fig. 46)."),
    ("data", 51, "Hardness peaks at the threshold: for large n, random 3SAT with 4.3n clauses typically takes orders of magnitude longer than with 4n or 4.6n; rare unsatisfiable instances with about 3.9n clauses are tougher still."),
    ("theorem", 51, "Proved bounds for k = 3 (eq. (82)): liminf S_{3,n}/n >= 3.52 and limsup S_{3,n}/n <= 4.49 (Kaporis, Kirousis and Lalas, Random Structures & Algorithms 28 (2006); Diaz, Kirousis, Mitsche and Perez-Gimenez, Theor. Comp. Sci. 410 (2009))."),
    ("theorem", 51, "Sharp threshold (Friedgut, J. Amer. Math. Soc. 12 (1999)): for k >= 2 there are functions alpha_k(n) with S_k(floor((alpha_k(n) - eps) n), n) -> 1 and S_k(floor((alpha_k(n) + eps) n), n) -> 0 for every eps > 0 (eq. (83)); they need not converge and might oscillate like the wobble function of 5.2.2-(47)."),
    ("data", 51, "Estimates: alpha_3 = 4.26675 +- 0.00015 from survey-propagation heuristics (Mertens, Mezard and Zecchina, RSA 28 (2006)); alpha_4 ~ 9.931, alpha_5 ~ 21.12, alpha_6 ~ 43.37, alpha_7 ~ 87.79; alpha_k = Theta(2^k) (exercise 195), and alpha_k is a constant for all sufficiently large k (Ding, Sly and Sun, STOC 47 (2015))."),
    ("limitation", 51, "As of the draft, the existence of the limit alpha_k is unproved in general (in particular for k = 3) despite overwhelming empirical evidence."),
    ("theorem", 51, "alpha_2 = 1 (Theorem C); in the author's trial of 1000 random 2SAT problems on a million variables, 999 were satisfiable with 960,000 clauses and none with 1,040,000."),
], rels=[
    ("analyses", "random-k-sat", "pf6a p.50"),
    ("analyses", "satisfiability-problem", "pf6a p.51 (hardness near the threshold)"),
], facets=[M("68Q87", "closeMatch"), M("60C05", "relatedMatch"), A(CCS_RANDSTRUCT, "broadMatch")],
  aliases=["phase transition", "crossover point", "satisfiability threshold alpha_k"])

C("implication-digraph", "Implication digraph of 2SAT clauses", "mathematical-object", """
The digraph on the 2n literals with arcs ~l -> l' and ~l' -> l for each binary clause (l OR l');
its strong components decide 2SAT.""", [
    ("definition", 52, "For each clause (l OR l') draw the arcs ~l -> l' and ~l' -> l; m clauses on n variables give 2m arcs on 2n vertices, arriving in dual pairs u -> v, ~v -> ~u."),
    ("theorem", 52, "(Theorem 7.1.1K) A set of 2SAT clauses is satisfiable iff no strong component of its implication digraph contains both x and ~x."),
    ("assumption", 52, "For a truly random digraph with cn arcs on n vertices, Karp's theorems (Section 7.4.1) give only O(log n) vertices reachable from any vertex when c < 1 and a unique giant strong component of size Theta(n) when c > 1; the 2SAT digraph is only 'halfway random', but behaves similarly."),
    ("data", 52, "Random 2SAT with n = 10^6 and m = .99n: only two complementary pairs of nontrivial strong components (sizes 2,2 and 7,7), satisfiable, still so after 0.01n more clauses; with m = n a strong component of 420 literals (210 variables with their complements) made the instance unsatisfiable."),
    ("construction", 36, "Algorithm L keeps exactly this digraph as its BIMP tables (u in BIMP(~v) and v in BIMP(~u) for each binary clause), and its lookahead takes strong components of the candidates' dependency digraph (pp.41-42)."),
], rels=[
    ("requires", "strong-component", "pf6a p.52"),
    ("applied-to", "two-sat", "pf6a p.52"),
], facets=[M("05C20", "relatedMatch"), M("68R10", "relatedMatch")],
  aliases=["binary implication graph", "dependency digraph"])

C("two-sat", "2SAT", "problem", """
Satisfiability with clauses of at most two literals: solvable through the implication digraph,
with random threshold exactly one clause per variable.""", [
    ("definition", 52, "Instances of SAT all of whose clauses have two literals; every instance corresponds to an implication digraph on the literals."),
    ("theorem", 52, "Decided by strong components: satisfiable iff no variable shares a strong component with its complement (Theorem 7.1.1K)."),
    ("theorem", 51, "Random threshold alpha_2 = 1 (Theorem C)."),
    ("data", 49, "Random 2SAT on n = 5 variables has expected stopping time 11.60 +- 3.04."),
    ("data", 52, "Fig. 47: with n = 100 the satisfaction probability stays non-negligible until roughly 180 clauses; the transition around n clauses sharpens for n = 10^4 and 10^6."),
], rels=[
    ("specialises", "satisfiability-problem", "pf6a p.51"),
    ("requires", "implication-digraph", "pf6a p.52"),
], facets=[M("68R07", "broadMatch"), M("68Q25", "relatedMatch")], aliases=["2-satisfiability", "2-CNF satisfiability"])

C("theorem-7-2-2-2c", "Theorem 7.2.2.2C (the 2SAT threshold is 1)", "theorem", """
Random 2SAT with floor(cn) clauses is almost surely satisfiable if c < 1 and almost surely
unsatisfiable if c > 1.""", [
    ("theorem", 52, "For fixed c, lim_{n -> infinity} S2(floor(cn), n) = 1 if c < 1 and = 0 if c > 1 (eq. (84))."),
    ("definition", 52, "An s-chain is a sequence of s strictly distinct literals l1...ls (2^s n^(s falling) of them); it stands for the clauses (~l1 OR l2), ..., (~l(s-1) OR ls) (85), i.e. the paths l1 -> ... -> ls and ~ls -> ... -> ~l1 (86)."),
    ("definition", 53, "An s-snare (C,t,u), 1 < t <= s, 1 <= |u| < s, adds to the chain's clauses (lt OR l1) and either (~ls OR lu) for u > 0 or (~ls OR ~l(-u)) for u < 0 (87), i.e. ~lt -> l1 and ls -> l|u| or ls -> ~l|u|; there are 2^(s+1) (s-1)^2 n^(s falling) s-snares."),
    ("proof", 53, "c < 1, first moment: every unsatisfiable 2SAT formula contains all clauses of some snare (exercise 200); with X(C,t,u) = [all clauses of the snare present] (88), E X(C,t,u) <= m^(s+1) / (2n(n-1))^(s+1) (89), and summing, E X <= sum_{s>=0} 2^(s+1) s(s-1) n^s (m/(2n(n-1)))^(s+1) = (2/n) (m/(n-1-m))^3 (via eq. 1.2.9-(20)). For m = n - n^(3/4) this is O(n^(-1/4)), so S2(floor(n - n^(3/4)), n) >= Pr(X = 0) >= 1 - O(n^(-1/4)) (90)."),
    ("definition", 53, "A t-snake is the snare (C,t,-t) of a (2t-1)-chain with lt in the middle: its 2t clauses, (85) plus (lt OR l1) and (~ls OR ~lt), close into a strong component containing lt and ~lt, so it makes the formula unsatisfiable (example t = 5 on x1...x9: 10 clauses, 20 arcs)."),
    ("proof", 53, "c > 1, second moment: X_C = [each clause of the snake occurs exactly once] (91) has E X_C = f(2t), where f(r) = m^(r falling) (2n(n-1) - r)^(m-r) / (2n(n-1))^m (92) = (m/(2n(n-1)))^r (1 + O(r^2/m) + O(rm/n^2)) (93). Over all R = 2^(2t-1) n^(2t-1 falling) snakes, E X = R f(2t) and E X_C X_D = f(4t - r) when C and D share r clauses (94); so E X^2/(E X)^2 = sum_{r=0}^{2t} p_r (2n(n-1)/m)^r (1 + O(t^2/n)) (95), p_r being the chance that a random snake shares r clauses with a fixed one."),
    ("proof", 54, "Snake interactions give (2n)^r p_r = O(t^4/n) + O(t)[r >= t] + O(n)[r = 2t] for 1 <= r <= 2t (96, exercise 201); with t = floor(n^(1/5)) and m = floor(n + n^(5/6)) the second moment principle yields S2(floor(n + n^(5/6)), n) = O(n^(-1/30)) (97, exercise 202)."),
    ("theorem", 54, "Sharper window (Bollobas, Borgs, Chayes, Kim and Wilson, Random Structures & Algorithms 18 (2001), 201-256): S2(floor(n - n^(3/4)), n) = exp(-Theta(n^(-1/4))) and S2(floor(n + n^(3/4)), n) = exp(-Theta(n^(1/4))) (eq. (98))."),
    ("history", 52, "Discovered in 1991 by V. Chvatal and B. Reed (FOCS 33 (1992), 620-627), whose proof uses 'snares and snakes'; obtained independently by A. Goerdt (J. Comp. Syst. Sci. 53 (1996), 469-486) and W. Fernandez de la Vega (Theor. Comp. Sci. 265 (2001), 131-146)."),
], rels=[
    ("analyses", "two-sat", "pf6a p.52"),
    ("analyses", "sat-threshold", "pf6a p.51-52"),
    ("requires", "implication-digraph", "pf6a p.52"),
], facets=[M("68Q87"), M("60C05", "relatedMatch"), M("05C80", "relatedMatch")],
  aliases=["Theorem C (7.2.2.2)", "Chvatal-Reed theorem"])

# ------------------------------------------------------------------ resolution (pp.54-60)

C("resolution-rule", "Resolution (inference rule on clauses)", "technique", """
From (x OR A') and (~x OR A'') infer the resolvent (A' OR A''); the single rule behind refutation
proofs, variable elimination and clause learning.""", [
    ("definition", 54, "Given clauses x OR A' and ~x OR A'' (axioms or already derived), the resolvent is A = A' OR A'', written (x OR A') <> (~x OR A'')."),
    ("formula", 56, "Hyperresolution, by induction on r: (...((C0 OR x1 OR ... OR xr) <> (C1 OR ~x1)) <> ...) <> (Cr OR ~xr) = C0 OR C1 OR ... OR Cr (eq. (103))."),
    ("method", 60, "Variable elimination: to remove x from F, resolve every clause x OR A' with every clause ~x OR A'', then discard all clauses containing x or ~x (tautologies vanish); the result F' on the other n - 1 variables is satisfiable iff F is."),
    ("proof", 60, "F satisfiable implies F' satisfiable because a resolvent is true whenever both parents are. Conversely, a setting satisfying F' satisfies A' for every clause x OR A' or else A'' for every clause ~x OR A'' (otherwise some A' OR A'' in F' would be false), so x = 0 or x = 1 extends it. Equivalently, elimination of an existential quantifier (exercise 248)."),
    ("example", 60, "The six clauses 1234, 1~2, ~1~2~3, ~13, 2~3, 3~4 on four variables (eq. (112)): eliminating x4, x3, x2, x1 in turn leaves the empty clause, so they are unsatisfiable."),
    ("definition", 61, "Subsumption: clause C subsumes C' if every literal of C is in C'; then C' may be discarded. Resolvents that are tautologies or subsumed vanish, and new resolvents may subsume old clauses, so repeated elimination need not explode, though in the worst case it is very inefficient."),
    ("cost", 60, "With p clauses containing x and q containing ~x, elimination creates at most pq clauses, so the clause count does not grow when pq <= p + q, i.e. (p-1)(q-1) <= 1: when p = 0 or q = 0 (pure literal), p = 1 or q = 1, or p = q = 2."),
    ("history", 59, "Introduced for first-order logic by J. A. Robinson, JACM 12 (1965), 23-41; equivalent to Gentzen's cut rule for sequents (Math. Zeitschrift 39 (1935)). Variable elimination by resolution was proposed for hand calculation by E. W. Samson and R. K. Mueller in 1955 (p.60)."),
], rels=[
    ("applied-to", "satisfiability-problem", "pf6a p.60"),
    ("generalises", "pure-literal", "judgement: pure-literal elimination is the case q = 0 of variable elimination (pf6a p.60)"),
], facets=[M("03B35", "relatedMatch"), M("68V15", "broadMatch"), M("03B05", "relatedMatch"), A(CCS_AUTOREASON, "broadMatch"), A(CCS_THMPROVE, "relatedMatch")],
  aliases=["resolvent", "variable elimination by resolution", "hyperresolution"])

C("resolution-refutation", "Resolution refutation (proof of unsatisfiability by resolution)", "mathematical-object", """
A dag, tree or chain of resolution steps deriving the empty clause from the axioms; its size and
width measure the inherent difficulty of unsatisfiable clause sets.""", [
    ("definition", 54, "A proof by resolution is a dag whose sources are labelled with axioms and whose other vertices have in-degree 2 and are labelled with the resolvent of their two predecessors; a sink labelled A makes it a proof of A, and a resolution refutation when A is the empty clause."),
    ("definition", 55, "Expanding the dag by replicating vertices of out-degree > 1 gives a refutation tree; it is regular if no root-to-leaf path resolves on the same variable twice (Fig. 48 refutes Rivest's clauses (6))."),
    ("theorem", 55, "Backtracking = treelike resolution: the backtrack tree of Algorithm D on unsatisfiable clauses corresponds to a regular refutation tree unless D makes an unnecessary branch (trying both values of x without using their consequences); conversely each regular refutation tree is a possible run of a backtracking solver. Key fact: the empty clause is derivable from F|~x iff x is derivable from F without resolving on x (exercise 224)."),
    ("limitation", 55, "Hence clause sets without short refutation trees force long runs of Algorithm D, and of Algorithm L despite its lookahead."),
    ("method", 55, "Prover-Delayer game (Impagliazzo and Pudlak, SODA 11 (2000), 128-136): the Prover names a variable; the Delayer answers 0, 1 or '*' (Prover's choice, Delayer scores a point); the game ends when a clause is falsified. A Delayer strategy guaranteeing m points forces at least 2^m leaves in every refutation tree (exercise 226), so at least 2^m - 1 resolutions and Omega(2^m) work for any backtrack-based solver."),
    ("definition", 57, "Resolution chain (104): axioms C1...Cm followed by C(m+1)...C(m+r), each Ci = Cj(i) <> Ck(i) with j(i), k(i) < i; a refutation chain if C(m+r) is empty. Width w(alpha) is the length of the longest clause; w(alpha0 |- eps) is the least width and ||alpha0 |- eps|| the least length r of a refutation chain for alpha0."),
    ("example", 57, "Two refutation chains of Rivest's eight clauses (6): one read off Fig. 48, and chain (105), three steps longer but using only very short clauses after its first few resolvents; short clauses are what short chains need."),
    ("theorem", 57, "Haken (Theor. Comp. Sci. 39 (1985), 297-308): the pigeonhole clauses (106) (each pigeon 0..m in some hole 1..m) and (107) (no two pigeons share a hole) have no refutation chain of polynomial size, the first clause family shown intractable for general resolution."),
    ("theorem", 59, "Chvatal and Szemeredi (JACM 35 (1988), 759-768): almost all random 3SAT instances with n variables and floor(alpha n) clauses, alpha fixed, need refutation width linear in n, hence exponential length (exercise 243)."),
    ("construction", 60, "Extended resolution (Tseytin): adjoin a fresh variable z with clauses (x OR z), (y OR z), (~x OR ~y OR ~z), i.e. z = NAND(x,y); satisfiability is unchanged. It refutes the pigeonhole clauses in O(m^4) steps (exercise 237), but seems not to help on random 3SAT."),
    ("history", 59, "G. Tseytin gave the first nontrivial lower bounds on resolution proof length (graph-based axioms, exercise 245) in 1966 lectures, published 1968 (English translation by A. O. Slisenko, 1970)."),
], rels=[
    ("requires", "resolution-rule", "pf6a p.54"),
    ("analyses", "algorithm-7-2-2-2d", "pf6a p.55"),
    ("analyses", "satisfiability-problem", "pf6a pp.55-59"),
], facets=[M("03F20"), M("68V15", "relatedMatch"), A(CCS_PROOFCX, "broadMatch")],
  aliases=["refutation chain", "refutation tree", "resolution proof", "extended resolution"])

C("theorem-7-2-2-2r", "Theorem 7.2.2.2R (refutation trees for 'no maximal element' need 2^(m-1) - 1 steps)", "theorem", """
The clauses asserting a partial order on {1..m} without a maximal element need exponentially large
refutation trees, although a cubic refutation dag exists.""", [
    ("construction", 56, "On m^2 variables x_jk ('j < k'): (~x_jj) irreflexive (99); (~x_ij OR ~x_jk OR x_ik) transitive (100); (x_j1 OR ... OR x_jm) every j has a successor (101). Together: a partial ordering of {1..m} with no maximal element, which is impossible."),
    ("theorem", 56, "Every refutation tree for (99), (100), (101) represents at least 2^(m-1) - 1 resolution steps."),
    ("proof", 56, "Prover-Delayer game with Lauria's Delayer strategy: keep an ordered set S = {j1,...,js} of 'small' elements (s = score). Query x_jk: if j = k answer 0; if neither is in S answer '*' and add j or k to S according to the Prover's choice; if only j is in S answer 1, if only k is in S answer 0; if both are, answer by their order in S. These answers keep (99) and (100) true and no clause of (101) fails before s = m - 2, when one more '*' is earned: m - 1 points."),
    ("theorem", 56, "Contrast: the same clauses have a refutation dag of size O(m^3) (G. Stalmarck, Acta Informatica 33 (1996), 277-280), so tree-like resolution (and backtracking) can be exponentially weaker than general resolution."),
    ("proof", 56, "Stalmarck's dag: with M_jk = x_j1 OR ... OR x_jk and T_ijk, I_j the axioms, M_im <> T_imk = M_i(m-1) OR ~x_mk (102); hyperresolving M_mm with these and then I_m yields M_j(m-1) for 1 <= j < m, reducing m to m - 1 with (m-1)^2 + (m-1)m resolutions; finally M_11 <> I_1 is empty."),
], rels=[
    ("analyses", "resolution-refutation", "pf6a p.56"),
    ("requires", "resolution-rule", "pf6a p.56"),
], facets=[M("03F20"), A(CCS_PROOFCX)], aliases=["Theorem R (7.2.2.2)"])

C("lemma-7-2-2-2b", "Lemma 7.2.2.2B (Ben-Sasson-Wigderson: wide refutations imply long ones)", "theorem", """
Refutation length is at least exponential in the square of (refutation width - 1) over 8n,
when the axioms are narrow.""", [
    ("theorem", 58, "||alpha0 |- eps|| >= e^((w(alpha0 |- eps) - 1)^2 / (8n)) - 2 for clauses in n >= w(alpha0)^2 variables; so refutation length grows exponentially when w(alpha0) = O(1) and w(alpha0 |- eps) = Omega(n)."),
    ("proof", 58, "Call a clause fat if its length is at least W (W >= w(alpha0), chosen later). If a shortest refutation has f fat derived clauses, some literal l occurs in at least Wf/(2n) of them, and conditioning the chain on l leaves a refutation of alpha0|l with at most floor(rho f) fat clauses, rho = 1 - W/(2n). Induction on b (and on total clause length): if f < rho^(-b) there is a refutation of width <= W + b; for b > 0 refute alpha0|l within width W + b - 1, reinsert ~l to derive ~l from alpha0 (width +1), derive alpha0|~l from alpha0 and ~l, and refute alpha0|~l within W + b by induction. Choosing W (exercise 238) gives the bound."),
    ("history", 57, "E. Ben-Sasson and A. Wigderson, JACM 48 (2001), 149-169: a width-based method that simplified Haken's pigeonhole proof and applies to many other axiom sets."),
], rels=[
    ("analyses", "resolution-refutation", "pf6a p.58"),
], facets=[M("03F20"), A(CCS_PROOFCX)], aliases=["Lemma B (7.2.2.2)", "size-width tradeoff"])

C("theorem-7-2-2-2b", "Theorem 7.2.2.2B (restricted pigeonhole axioms need refutation width m/6000)", "theorem", """
For a bounded-degree bipartite expander G0, the pigeonhole clauses restricted to G0's edges have
refutation width at least m/6000; with Lemma B this gives exponential refutation length and
Haken's theorem.""", [
    ("construction", 58, "Read x_jk as an edge a_j - b_k of a bipartite graph on A = {a0..am}, B = {b1..bm}. Take G0 with every a_j of degree <= 5 and the expansion property (108): every A' subset of A with |A'| <= m/3000 has |boundary(A')| >= |A'|, the boundary being the b_k with exactly one neighbour in A' (such G0 exists, nonconstructively, exercise 240). alpha(G0) is (106)-(107) conditioned on ~x_jk for every non-edge: width <= 5 and at most 5m + 5 variables."),
    ("theorem", 59, "w(alpha(G0) |- eps) >= m/6000 (eq. (109))."),
    ("proof", 59, "Measure mu(C) = min{|A'| : A' subset of A and alpha(A') |- C} (110), alpha(A') being the pigeon axioms of A' plus all hole axioms: mu = 1 on pigeon axioms, 0 on hole axioms, and mu(C' <> C'') <= mu(C') + mu(C'') (111). Since mu(empty) > m/3000 by expansion (exercise 241), the first clause with mu >= m/6000 has m/6000 <= mu(C) < m/3000. For a minimal A' and any boundary hole b_k with unique neighbour a_j in A', some assignment satisfies alpha(A' minus a_j) but falsifies C and pigeon j; if C mentioned no variable of hole k, moving pigeon j into hole k would satisfy alpha(A') yet leave C false. So C meets every boundary hole: w(C) >= |boundary(A')| >= |A'| >= m/6000 (assuming m >= 6000)."),
    ("theorem", 58, "Consequence with Lemma B: every refutation chain of alpha(G0) has length exp(Omega(m)); and since conditioning a refutation of the full pigeonhole clauses on the non-edges gives one of alpha(G0), Haken's exponential lower bound for (106)-(107) follows."),
    ("history", 58, "Ben-Sasson and Wigderson observed that this 5SAT restriction of the pigeonhole axioms is already intractable."),
], rels=[
    ("analyses", "resolution-refutation", "pf6a p.59"),
    ("requires", "lemma-7-2-2-2b", "pf6a p.58"),
    ("requires", "bipartite-matching", "judgement: pigeons and holes as a bipartite graph whose matchings are pigeon placements (pf6a p.58)"),
], facets=[M("03F20"), M("05C70", "relatedMatch"), A(CCS_PROOFCX)], aliases=["Theorem B (7.2.2.2)", "restricted pigeonhole principle"])

# ------------------------------------------------------------------ clause learning (pp.61-77)

C("algorithm-7-2-2-2i", "Algorithm 7.2.2.2I (Satisfiability by clause learning; Cook's Method I)", "algorithm", """
Extend a partial assignment literal by literal; when both values of the newest literal falsify
clauses, learn their resolvent and back up to where it bites.""", [
    ("contract", 61, "Input: m nonempty clauses on x1...xn. Output: either a proof of unsatisfiability (the empty clause is derived) or strictly distinct literals l1...ln satisfying all clauses; resolvents are appended as new clauses C(m+1), ... along the way."),
    ("method", 61, "Choose a new literal l_d. If some clause C_i is falsified, flip l_d to ~l_d; if some clause C_j is then falsified, add the resolvent C_i <> C_j (on the variable of l_d) as a new clause, stop if it is empty, otherwise set d to the largest t with ~l_t in the new clause and repeat the test with the new clause in the role of C_i."),
    ("invariant", 61, "At the flip: ~l_d is in C_i and C_i is a subset of {~l1,...,~ld}, while no clause is contained in {~l1,...,~l(d-1)}."),
    ("proof", 61, "Termination: each resolvent C_i <> C_j lies inside {~l1,...,~l(d-1)}, so it is subsumed by no earlier clause; hence no clause is generated twice and only finitely many clauses exist."),
    ("method", 61, "The three 'let' choices (next literal, falsified C_i, falsified C_j) are free, so Algorithm I is a family of algorithms. Cook's Method IA picks the literal occurring most often among the currently unsatisfied clauses that have fewest unspecified literals; on clauses (112) it sets 3, 2, 1, finds ~1~2~3 false, flips to ~1, finds 1~2 false and learns ~2~3."),
    ("cost", 62, "It handles the anti-maximal-element clauses (99)-(101) in polynomial time (exercise 251), beating every backtrack-based method (Theorem R); Reckhow's experiments (Ph.D. thesis, Toronto, 1976, 81-84) found relatively short refutations."),
    ("limitation", 62, "On large problems it fills memory with learned clauses and offers no efficient way to manage them, so it was not seen as practical."),
    ("history", 61, "Shown by Stephen Cook to his students at Toronto in January 1972 ('Method I'); unpublished for more than forty years. Cook aimed to minimise resolution steps, not running time."),
], rels=[
    ("solves", "satisfiability-problem", "pf6a p.61"),
    ("implements", "clause-learning", "pf6a p.61-62"),
    ("implements", "resolution-rule", "pf6a p.61"),
], facets=[M("68R07"), M("68V15", "relatedMatch"), A(CCS_SAT)], aliases=["Method I", "Method IA"])

C("clause-learning", "Clause learning (conflict analysis)", "technique", """
Turn each conflict into a new clause implied by the current ones, by resolving the conflict clause
with the reasons of its latest literals until one literal of the current level remains.""", [
    ("definition", 63, "A conflict clause on level d has the form ~l OR ~a1 OR ... OR ~ak with l and all a_i on the trail, l and at least one a_i on level d, l rightmost on the trail; l is not the decision, so it has a reason l OR ~a'1 OR ... OR ~a'k'."),
    ("method", 63, "Resolve the conflict clause with the reason of its rightmost level-d literal; while the result still contains more than one literal of level d, repeat. The end result ~l' OR ~b1 OR ... OR ~br has exactly one literal l' on level d and the b's on lower levels."),
    ("theorem", 63, "The learned clause is implied by the existing clauses and contains none of them: every subclause of it would already have forced something at a lower level. Since only finitely many clauses exist, learning must eventually find a solution or learn the empty clause."),
    ("method", 64, "Backjump: discard trail levels above d' = the highest level among b1...br and append ~l' to level d' with the learned clause as its reason; propagation resumes as if the clause had always been present. On waerden(3,3;9), the conflict of trail (113) yields the clause 46, and level 2's decision on x9 proves to have been unnecessary (trail (114))."),
    ("method", 64, "Efficient construction: stamp the literals of the conflict clause with a fresh number s, collect the lower-level ones (above level 0) as the b's, count the stamped level-d literals, and walk back along the trail: at each stamped L_t, if the count exceeds 1, stamp the literals of its reason the same way; when the count reaches 1, L_t is the literal l'."),
    ("method", 65, "Redundant literals: a literal of the learned clause whose reason's other literals are all already in the clause can be resolved away. A 22-literal clause (115) learned on waerden(3,10;97) shrinks by more than half to (116); there learned clauses averaged 19.9 literals before and 11.2 after, and the solver ran about 33% faster (exercise 257)."),
    ("assumption", 64, "Learned clauses need not contain any decision variable (exercise 255), and may be long even when the input clauses are short."),
], rels=[
    ("requires", "resolution-rule", "pf6a p.63"),
    ("applied-to", "satisfiability-problem", "pf6a p.62-63"),
], facets=[M("68R07", "relatedMatch"), M("68V15", "relatedMatch"), A(CCS_SAT, "relatedMatch")],
  aliases=["learned clause", "conflict clause", "backjumping", "learned-clause minimisation"])

C("conflict-driven-clause-learning", "Conflict-driven clause learning (CDCL)", "technique", """
SAT solving by building a trail of decisions and forced literals, learning a clause from each
conflict and backjumping, instead of exploring a backtrack tree.""", [
    ("definition", 62, "A trail L0 L1 ... L(F-1) is a sequence of strictly distinct literals falsifying no clause. A literal forced by a clause l OR ~a1 OR ... OR ~ak whose a's are on the trail is appended with that clause as its reason; otherwise a new literal is chosen heuristically as a decision (reason Lambda). Decisions split the trail into levels with boundaries 0 = i0 <= i1 < i2 < ...; level 0 holds literals forced by unit clauses, and every other level starts with exactly one decision."),
    ("definition", 63, "l depends directly on l' if the reason of l contains ~l'; 'depends on' is the transitive closure. A literal can depend only on earlier literals, and a literal forced at level d > 0 depends directly on some literal of level d, hence on the d-th decision."),
    ("method", 63, "On a conflict (some literal and its complement both forced) learn a clause by conflict analysis, backjump to the highest level of the learned clause's other literals, and assert the clause's remaining literal there."),
    ("construction", 65, "Unit propagation, where most of the time goes, uses two watched literals per clause: a clause need not be examined until one of its first two literals becomes false; then a non-false replacement is sought, and only if none exists does the clause propagate or conflict."),
    ("example", 63, "waerden(3,3;9): decisions ~6, ~9, ~4 and propagations 3, 5, 8, 2, ~7 lead to forcing both 2 and ~2 (table (113))."),
    ("history", 62, "The idea of learning from unsuccessful choices, rediscovered in the 1990s, proved revolutionary: significant industrial instances with thousands or millions of variables became feasible."),
], rels=[
    ("requires", "clause-learning", "pf6a p.63"),
    ("requires", "unit-propagation", "pf6a p.62"),
    ("requires", "watched-literals", "pf6a p.65-66"),
    ("applied-to", "satisfiability-problem", "pf6a p.62"),
], facets=[M("68R07", "relatedMatch"), A(CCS_SAT, "broadMatch")], aliases=["CDCL solver", "trail", "decision level"])

C("algorithm-7-2-2-2c", "Algorithm 7.2.2.2C (Satisfiability by CDCL)", "algorithm", """
A MiniSAT-style CDCL solver: two watched literals, activity-ordered decisions in a heap, phase
saving, conflict analysis with backjumping, and periodic purging of learned clauses and flushing
of the trail.""", [
    ("contract", 68, "Input: clauses on x1...xn. Output: a solution L0...L(n-1) iff the clauses are satisfiable; meanwhile M clauses implied by the originals are learned. After M_p learned clauses it purges some and resets M_p; after M_f it flushes part of the trail and resets M_f."),
    ("construction", 66, "MEM holds every clause of length k > 1 at a position c: literals MEM[c+j], size MEM[c-1], watched literals l0 and l1, the next links of their watch lists in MEM[c-2] and MEM[c-3], purging data in MEM[c-4], MEM[c-5]; learned clauses occupy MINL <= c < MAXL; unit clauses live on level 0 of the trail, not in MEM (after Biere, J. Satisfiability, Boolean Modeling and Comp. 4 (2008), 75-97)."),
    ("construction", 66, "Per variable: stamp S(k), VAL(k), OVAL(k), TLOC(k), HLOC(k), ACT(k). VAL(k) = -1 for a free variable; for a trail literal l = L_t on level d, VAL(|l|) = 2d + (l & 1) and TLOC(|l|) = t (eq. (117)); l is false iff VAL(|l|) >= 0 and VAL(|l|) + l is odd."),
    ("invariant", 67, "Heap order (118): ACT(HEAP[j]) <= ACT(HEAP[(j-1) >> 1]) for 0 < j < h, so HEAP[0] is a variable of maximum activity, the next decision variable if it is free."),
    ("formula", 67, "Activity: a variable stamped in conflicts c1, c2, ... out of M so far has score sum rho^(M - ci) for a damping factor rho (say 0.95). Equivalently and cheaply (Een), add rho^(-M) to each stamped variable's score at conflict M; when a score exceeds 10^100 divide all scores (and DEL, the current increment) by 10^100, which preserves the heap."),
    ("example", 67, "With rho = 0.95, a variable stamped in conflicts 3, 47, 95, 99, 100 and another in 41, 87, 94, 95, 96, 97 have scores rho^0 + rho^1 + rho^5 + rho^53 + rho^97 and rho^3 + rho^4 + rho^5 + rho^6 + rho^13 + rho^59; the first counts as less active unless rho is below about 0.8744."),
    ("method", 67, "Phase saving ('sticking', 'progress saving'): set OVAL(k) = VAL(k) whenever x_k leaves the trail, and give a new decision the polarity of OVAL's parity (initially odd), since recently forced polarities tend to stay good (Frost and Dechter, AAAI 12 (1994); Pipatsrisawat and Darwiche, LNCS 4501 (2007))."),
    ("method", 68, "Outline: start from a random heap order and the unit clauses on level 0. Propagate: for each newly true literal visit the clauses watching its complement; a clause with a true first watch is skipped, otherwise a non-false replacement watch is sought, failing which the other watch is forced or a conflict found. With no pending literal, possibly purge or flush, then open a level with the most active free variable in its saved phase. On conflict at level 0 report unsatisfiable; otherwise learn a clause, bump the stamped variables' activities, backjump, assert the learned clause's literal and scale the activity increment by 1/rho."),
    ("data", 69, "waerden(3,10;97) (97 variables, 2779 clauses): nine runs proved unsatisfiability in 250-300 megamems (median 272 M), more than twice as fast as Algorithm L; about 63 thousand decisions, against 1701 nodes for L and 100 million for A, B and D; about 53 thousand clauses learned, average 11.5 literals (about 19.9 before simplification)."),
    ("data", 69, "fsnark(q), 42q + 3 unsatisfiable clauses on 18q variables (edge 3-colouring of flower snarks, exercise 176): Algorithms A, B, D and L take time proportional to 2^q, over a gigamem at q = 19; Algorithm C finishes q = 99 in about that time, 24 orders of magnitude better, with apparently linear growth (Fig. 49)."),
    ("limitation", 69, "Random choices make its running time more variable than that of A, B, D or L; and no satisfactory theory explains its apparently linear behaviour on fsnark(q)."),
    ("history", 67, "Based on the framework of the pioneering CDCL solver Chaff and its descendant MiniSAT (N. Een and N. Sorensson, LNCS 2919 (2004), 502-518)."),
], rels=[
    ("solves", "satisfiability-problem", "pf6a p.68"),
    ("implements", "conflict-driven-clause-learning", "pf6a p.62-68"),
    ("implements", "clause-learning", "pf6a p.68 step C7"),
    ("implements", "watched-literals", "pf6a p.65-66"),
    ("implements", "clause-purging", "pf6a p.71-75"),
    ("implements", "sat-restarts", "pf6a p.75-77"),
    ("variant-of", "algorithm-7-2-2-2i", "judgement: both learn clauses by resolution from conflicts (pf6a p.62)"),
], facets=[M("68R07"), A(CCS_SAT)], aliases=["Algorithm C (7.2.2.2)"])

C("theorem-7-2-2-2g", "Theorem 7.2.2.2G (learned clauses form a certificate of unsatisfiability)", "theorem", """
When Algorithm C reports unsatisfiability, the sequence of clauses it learned is a certificate
checkable by unit propagation alone.""", [
    ("theorem", 70, "If Algorithm C terminates unsuccessfully, the sequence (C1, C2, ..., Ct) of clauses it learned is a certificate of unsatisfiability in the sense of (119)."),
    ("proof", 70, "Each learned clause C' = ~l' OR ~b1 OR ... OR ~br arises by repeated resolution C' = (...((C <> R_l1) <> R_l2) ...) <> R_ls (120) of the conflict clause C = A0 with reasons R_li = li OR Ai, where all literals of A0 ... As are false, each ~li lies in A0 u ... u A(i-1), and A0 u ... u As = {~l', ~l1, ..., ~ls, ~b1, ..., ~br} (121). Adding the units l', b1, ..., br to the known clauses forces ls through R_ls, then l(s-1), and so on back to a falsified C: unit propagation reaches a contradiction."),
    ("assumption", 71, "The proof only shows that some unit-propagation path to the empty clause exists for each learned clause; it need not retrace the solver's own reasoning."),
    ("history", 70, "E. Goldberg and Y. Novikov, Proc. DATE 6,1 (2003), 886-891, observed that CDCL solvers produce such certificates as a byproduct."),
], rels=[
    ("analyses", "algorithm-7-2-2-2c", "pf6a p.70"),
    ("proves", "rup-certificate", "pf6a p.70"),
    ("requires", "unit-propagation", "pf6a p.70"),
], facets=[M("68R07", "relatedMatch"), M("03F20", "relatedMatch"), A(CCS_PROOFCX, "relatedMatch")], aliases=["Theorem G (7.2.2.2)"])

C("rup-certificate", "Certificate of unsatisfiability (reverse unit propagation)", "mathematical-object", """
A sequence of clauses ending in the empty clause, each of which yields a contradiction by unit
propagation when negated and added to the clauses before it; a compact, easily checked proof of
UNSAT.""", [
    ("definition", 70, "(C1, ..., Ct) is a certificate of unsatisfiability for F if Ct is empty and F AND C1 AND ... AND C(i-1) AND ~Ci |-1 eps for 1 <= i <= t (eq. (119)), where G |-1 eps means unit propagation on G reaches a contradiction and ~Ci, for Ci = a1 OR ... OR ak, is the set of unit clauses ~a1, ..., ~ak."),
    ("theorem", 70, "A certificate proves unsatisfiability: by (119) each Ci holds whenever F, C1, ..., C(i-1) hold, hence finally the empty clause would hold."),
    ("example", 70, "For Rivest's clauses R of (6), (12, 1, 2, eps) is a certificate; each step is checked by a short chain of forced literals."),
    ("assumption", 70, "Checking involves no choices, only forcing, so a simple checker can be trusted even when the solver that produced the certificate is not; this replaces the huge dag of an explicit resolution refutation."),
    ("data", 71, "Certificates are usually longer than needed: about 53,000 learned clauses for waerden(3,10;97) of which fewer than 50,000 were used later, and about 135,000 for fsnark(99) of which fewer than 47,000 were used; exercise 284 shortens a certificate while checking it."),
    ("limitation", 71, "Naive checking can cost more than solving: the waerden(3,10;97) certificate took 272 megamems to find and 2.2 gigamems to check by straightforward unit propagation, worse on larger problems because every clause stays watched. Remedy: annotate the certificate with deletion hints when the solver purges clauses."),
    ("theorem", 71, "Whenever a family of clauses has a certificate of unsatisfiability, a variant of Algorithm C finds one that is not much longer (exercise 386)."),
    ("history", 71, "The checking procedure is called reverse unit propagation (A. Van Gelder, ISAIM 2008); annotated formats extended to extended resolution and generalised autarkies are due to N. Wetzler, M. J. H. Heule and W. A. Hunt, Jr., LNCS 8561 (2014), 422-429."),
], rels=[
    ("requires", "unit-propagation", "pf6a p.70"),
    ("specialises", "resolution-refutation", "judgement: a RUP certificate abbreviates a resolution refutation (each step is derivable by resolution, pf6a pp.70-71)"),
    ("applied-to", "satisfiability-problem", "pf6a p.69"),
], facets=[M("03F20", "relatedMatch"), M("68R07", "relatedMatch"), A(CCS_PROOFCX, "relatedMatch")],
  aliases=["RUP proof", "clausal proof", "reverse unit propagation"])

C("clause-purging", "Purging learned clauses", "technique", """
Periodically discard about half of the learned clauses, keeping those with small literal block
distance and, among ties, high clause activity.""", [
    ("assumption", 71, "Learned clauses steer the search but slow down propagation, since each must be watched; certificates show many are never needed again."),
    ("data", 72, "waerden(3,10;97): never purging, a run learns about 48 thousand clauses in about 800 megamems; with M_p = 10000 it learns about 50 thousand in about 500 megamems and rarely holds more than 10 thousand in memory."),
    ("data", 72, "At the first purge (10002 learned, 6252 still present after the discarding of exercise 271), lengths ran from 2 to 24 with median 11; 12 clauses were reasons for trail literals and may not be purged; the target keeps at most 3126, so 3114 of the other 6240 must go."),
    ("formula", 74, "Ranking (author's implementation): RANGE(c) = min(floor(16(p + alpha q)), 255) from the clause's signature (p,q), 0 <= alpha <= 1 (eq. (123)); RANGE = 0 for reasons and 256 for clauses satisfied at level 0. With m_j clauses of range j and capacity T, take the largest j <= 256 with m_j > 0 and s_j = m_0 + ... + m_(j-1) <= T (124); keep all clauses of range < j plus T - s_j tie-breakers of range j."),
    ("example", 74, "With alpha = 15/16 (which favours small p + q and, for equal p + q, small p) and the waerden data, clauses with p = 1, 2, 3, 4, 5 are kept when q <= 5, 4, 3, 2, 0: s_95 = 12 + 3069 clauses, 45 short of T = 3126, so 45 tie-breakers are taken from the 59 clauses with RANGE 95, (p,q) = (5,1)."),
    ("formula", 74, "Clause activity (125): ACT(c) = sum over the conflicts i that c helped resolve of varrho^(-i), damping varrho (normally 0.999) independent of the variable-activity factor; in the example the 45 most active of the 59 tie candidates include 8 of the 10 that later proved useful."),
    ("formula", 74, "Schedule: M_p = Delta_p initially; after each purge Delta_p += delta_p and M_p += Delta_p. With Delta_p = 10000 and delta_p = 100, purges occur after about 10000, 20100, 30300, 40600, ..., k Delta_p + C(k,2) delta_p learned clauses, and the kth round starts with about 2 Delta_p + 2k delta_p = 20000 + 200k clauses (exercise 289)."),
    ("data", 75, "waerden(3,13;160): with purging (Delta_p = 10000, delta_p = 100) 132 gigamems, 9.5 million clauses learned, 503 thousand MEM cells; without purging 7.1 million learned but 4307 gigamems and 102 million cells."),
], rels=[
    ("requires", "literal-block-distance", "pf6a p.72-74"),
    ("applied-to", "conflict-driven-clause-learning", "pf6a p.71"),
], facets=[M("68R07", "relatedMatch"), A(CCS_SAT, "relatedMatch")], aliases=["clause deletion", "clause database reduction", "clause activity"])

C("literal-block-distance", "Literal block distance (signature of a learned clause)", "mathematical-object", """
The number of trail levels a clause's literals occupy, split into levels with a true literal (p)
and levels with only false ones (q); small values predict useful learned clauses.""", [
    ("definition", 72, "If every literal of C = l1 OR ... OR lr is assigned on the trail, group them by level: p levels contain at least one true l_j, q levels contain only false ones. (p,q) is C's signature and p + q its literal block distance."),
    ("assumption", 72, "Each trail level is a block of related variables, so a long clause whose literals lie on one or two levels can be more useful than a short one spread over three or more (G. Audemard and L. Simon, IJCAI 21 (2009), 399-404)."),
    ("example", 73, "The first clause learned in the author's waerden(3,10;97) run, (122), has signature (3,1) with respect to the trail at purge time, read off the VAL fields of its literals."),
    ("assumption", 73, "Ranking: (p,q) is preferable to (p',q') if p <= p' and q <= q' (not both equal); also, for equal p + q, smaller p, since a clause cannot force anything until literals from at least p + 1 levels change sign."),
    ("data", 73, "waerden(3,10;97), 6240 purgeable clauses tabulated by (p,q) against those later used: e.g. 536 clauses had p = q = 3 and only 86 of them proved useful; small (p,q) raises the useful fraction (Fig. 50)."),
    ("method", 73, "Signatures need every variable assigned: perform a 'full run' that, instead of resolving each conflict immediately, keeps propagating and deciding until every variable is on some level, resolving the conflicts afterwards (A. Goultiaeva and F. Bacchus, LNCS 7317 (2012), 30-43); the VAL fields then pass into OVAL, keeping each block's relationships."),
], rels=[
    ("applied-to", "clause-purging", "pf6a p.72"),
], facets=[M("68R07", "relatedMatch")], aliases=["LBD", "glue level", "signature (p,q)"])

C("sat-restarts", "Literal flushing and restarts in CDCL", "technique", """
Periodically undo the trail down to the first level whose decision is no longer among the most
active variables, gated by an agility measure; a partial restart that keeps useful work.""", [
    ("method", 75, "Let x_k be the unassigned variable of maximum activity. Restarting from level 0 with saved phases would essentially reassign every variable more active than x_k as before, so jump back only partway: d' = 0; while ACT(|L_(i_(d'+1))|) >= ACT(k), d' += 1; if d' < d, backjump to level d' (eq. (126)), flushing levels d'+1..d and keeping the rest."),
    ("formula", 76, "Agility (127): on every literal placed on the trail, AGILITY <- AGILITY - (AGILITY >> 13) + (((OVAL(|l|) - VAL(|l|)) & 1) << 19); i.e. a = AGILITY/2^32 decays by the factor 1 - delta and gains delta when l's polarity differs from its previous one, delta = 2^-13 ~ 0.0001. High agility: many recent flips; low: the solver is in a rut."),
    ("formula", 76, "Flush schedule (Table 4): when M reaches M_f, set M_f = M + Delta_f with Delta_f from the reluctant doubling sequence 1, 1, 2, 1, 1, 2, 4, 1, ... (exercise 293), and flush only if a <= theta^j psi for Delta_f = 2^j, with psi = 1/6 and theta = 17/16 (thresholds about .17, .18, .19, ..., .39 for Delta_f = 1, 2, 4, ..., 16384); psi can be raised or lowered to flush more or less."),
    ("example", 76, "In Table 3, if ACT(49) exceeds every other unassigned variable's activity and the decision activity on level 15, while the decisions on levels 1-14 are at least ACT(49), the literals above level 14 are flushed and a new level 15 starts."),
    ("limitation", 76, "Flushing can be extremely helpful but harmful when it abandons a productive line of search; agility is the guard."),
    ("history", 75, "Literal flushing with trail reuse from P. van der Tak, A. Ramos and M. Heule, J. Satisfiability, Boolean Modeling and Comp. 7 (2011), 133-138; agility from A. Biere, LNCS 4996 (2008), 28-33."),
], rels=[
    ("applied-to", "conflict-driven-clause-learning", "pf6a p.75"),
], facets=[M("68R07", "relatedMatch"), A(CCS_SAT, "relatedMatch")], aliases=["literal flushing", "partial restart", "agility", "reusing the trail"])
