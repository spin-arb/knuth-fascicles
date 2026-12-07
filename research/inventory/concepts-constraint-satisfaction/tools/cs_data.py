"""Concept data condensed from Section 7.2.2.3 pp.38-79 of pre-fascicle 7a (alpha test, 5 Dec 2024).

Each content item is (kind, page, text). The text is our own wording; formulas and numbers are
restated as facts. Notation: D_v is the current domain of variable v; [P] is Iverson's bracket;
~x is a complemented literal; G/M/K after a running time mean giga/mega/kilomems unless 'nodes'
is said; 'T' means teramems. Relations are (rel, target, page-or-judgement). Facets are
(scheme, code, match); write_cs.py checks every code against the pinned authority file and copies
its label into the evidence. `defines=False` records gain this unit in occurs_in, not defined_in.
"""

SRC = "sources/registry.tsv:fasc7a.ps.gz"
U = "pf7a:7.2.2.3"
LO, HI = 38, 79
CONCEPTS = []


def C(id, label, type, summary, content, rels=(), facets=(), aliases=(), defines=True):
    CONCEPTS.append(dict(id=id, label=label, type=type, summary=" ".join(summary.split()),
                         content=list(content), relations=list(rels), facets=list(facets),
                         aliases=list(aliases), defines=defines))


M = lambda code, match="broadMatch": ("msc2020", code, match)  # noqa: E731
A = lambda code, match="broadMatch": ("acm-ccs-2012", code, match)  # noqa: E731

CCS_CLP = "10003752.10003790.10003795"           # Theory of computation > Logic > Constraint and logic programming
CCS_DS = "10003752.10003809.10010031"            # ... > Design and analysis of algorithms > Data structures design and analysis
CCS_BACKTRACK = "10003752.10003809.10011254.10011255"  # ... > Algorithm design techniques > Backtracking
CCS_SAT = "10010583.10010717.10010721.10010727"  # Hardware > ... > Theorem proving and SAT solving
CCS_HEUR = "10010147.10010178.10010205.10010206"  # Computing methodologies > Search methodologies > Heuristic function construction
CCS_DISCSEARCH = "10010147.10010178.10010205.10010207"  # ... > Search methodologies > Discrete space search
CCS_COMBALG = "10002950.10003624.10003625.10003628"  # Mathematics of computing > ... > Combinatorial algorithms
CCS_GRAPHCOL = "10002950.10003624.10003633.10003639"  # Mathematics of computing > ... > Graph coloring

# ------------------------------------------------------------------ the problem

C("constraint-satisfaction-problem", "Constraint satisfaction problem (CSP)", "problem", """
Find values for variables, each drawn from its own finite domain, so that every constraint (a
relation on a subset of the variables, its scope) is satisfied; the subject of Section 7.2.2.3.""", [
    ("method", 38, "Knuth's four general routes to a new CSP: (1) a tailored standalone backtrack program (Algorithm 7.2.2B remains the method of choice for simple or unstructured tasks; refinements such as backmarking, exercise 306); (2) formulate it as an XCC problem and use Section 7.2.2.1's solvers (exercises 4, 44, 69; car sequencing as MCC, exercise 20); (3) formulate it as SAT and use Section 7.2.2.2's solvers, often best when one solution suffices; (4) use a purpose-built CSP solver."),
    ("history", 38, "Knuth notes in a footnote that he still turns to Algorithm 7.2.2B about once a month, customising it, after some 60 years of experience."),
    ("theorem", 49, "Deciding whether a set of constraints is inconsistent (has no solution) is coNP-complete, so the practical aim is subproblems that are not easily shown inconsistent; degrees of consistency trade checking cost against pruning."),
    ("example", 49, "Four ternary variables w, x, y, z with six binary constraints (eq. (87)): propagation alone (z != 1, then x != 0, y != 2, z != 0 so z = 2, then w != 0, y != 0, x != 1, w != 2) leaves the unique solution wxyz = 1212 without trying the 81 possibilities."),
    ("definition", 50, "Search-tree view: each node a carries current domains D_{a,v} contained in its parent's; a node with an empty domain fails; branching is either d-way on a branch variable (one child per remaining value) or binary on v = a (children with D_v = {a} and D_v minus a). A variable assigned at a node or an ancestor is inactive; a node solves the CSP iff no active variable remains, and assigned values must satisfy every constraint whose variables are all assigned."),
    ("definition", 50, "A binding is a pair (v, a) with a in v's domain; it is an assignment when a has been assigned to v."),
    ("construction", 54, "Every XCC problem is a CSP: the variables are the primary items, the domain of item i is the set of options containing i, and two assignments are allowed together iff the options are equal or meet only in secondary items with the same explicit colour (compatibility, eq. (92)). The bindings are the pairs (i, o) with i in o."),
    ("method", 57, "Current domains must be updated on assignment and restored on backtrack: copying all domains per level is usually too costly; the common approach is Floyd's reversible memory, a trail of (variable, old value) pairs, optionally with stamps that suppress redundant trail entries (Fig. 117)."),
    ("method", 58, "With values renumbered 0..d-1, a domain needs four operations: membership, deletion (with later undeletion), size, and iteration. For d <= 64 a bit vector BITS(v) does all four with bitwise operations (size by sideways addition, iteration by extracting the lowest 1-bit); with only binary constraints, forward consistency after v <- a is one AND per neighbour w with a precomputed row C_{v,a,w} of the constraint matrix (eq. (100))."),
    ("method", 58, "A doubly linked list per variable (PREV/NEXT in an array of d+1 entries, entry d the list head, plus a membership bit array IN_v) supports the four operations, and the dancing-links protocol makes undeletion trivial (eqs. (101)-(105))."),
    ("assumption", 56, "Knuth's moral from his experiments: a CSP solver should usually maintain forward consistency throughout the search, and think twice before paying for domain consistency."),
], rels=[
    ("reduces-to", "xcc-problem", "pf7a p.38 (any CSP can be formulated as XCC)"),
    ("reduces-to", "satisfiability-problem", "pf7a p.39 (any CSP can be formulated as SAT)"),
    ("requires", "backtracking", "pf7a p.38, p.50"),
    ("requires", "reversible-memory-stack", "judgement: the trail of pf7a p.57 is Floyd's reversible memory of Eq. 7.2.2-(24)"),
], facets=[M("68T20"), M("68R05", "relatedMatch"), A(CCS_CLP), A(CCS_DISCSEARCH, "relatedMatch")],
  aliases=["CSP", "Constraint satisfaction"])

# ------------------------------------------------------------------ translating CSP to SAT

C("csp-sat-translation", "Translating CSP to SAT (domain encodings)", "technique", """
Represent multivalued CSP variables by Boolean variables and constraints by clauses so that a SAT
solver can decide the CSP; Knuth compares nine encodings of ternary nonequality and measures them
on graph-colouring benchmarks.""", [
    ("definition", 40, "Table 2 gives nine clause encodings of the constraint u != v for ternary u and v: direct, multivalued, log, binary, support, weakened, reduced, prefix and order; each has clauses for u alone, for v alone, and for u and v together."),
    ("definition", 41, "Multivalued encoding: the direct encoding without the at-most-one clauses (a solution with two values set still yields valid ones). Binary encoding: like the log encoding but accepting both 11 and 00 for value 0, so six quadruples must be forbidden. Reduced encoding: the most economical, eight permitted values of u0u1v0v1 each forcing u != v (exercise 219). Weakened and prefix encodings are defined in exercise 218."),
    ("example", 41, "Colouring a graph with d colours is exactly the CSP with domains {0,...,d-1} and constraints u != v on the edges, so every encoding applies to graph colouring; S. Prestwich (LNCS 2919, 2004) compared the first seven encodings, generalised to d colours, using WalkSAT."),
    ("construction", 41, "Sierpinski gasket graph S(3)_n (Fig. 113): 3^(n-1) triangles with ternary labels, corners pasted by a relabelling rule, (3^n + 3)/2 vertices; its 3-colouring is essentially unique (exercise 221). The pinched graph additionally identifies corners 0...0 and 1...1 and is not 3-colourable."),
    ("data", 42, "Plain backtracking colours S(3)_{n+1} in about 3 + sqrt 5 (about 5.24) times the time for S(3)_n (exercise 226 links this to Fibonacci numbers)."),
    ("data", 42, "Proving the pinched gasket of order 9 uncolourable with Algorithm 7.2.2.2C (median of nine runs, gigamems): log 8.1, reduced 8.6, prefix 11.2, direct 12.0, multivalued 13.1, support 13.3, weakened 27.0, binary 338.0."),
    ("method", 42, "Clique hints: for each triangle u-v-w add one clause per colour saying some vertex of the triangle has it (eq. (69), for direct, multivalued and support encodings; other encodings in exercise 228). With hints the order-9 times become prefix 4.8, log 5.8, reduced 6.5, multivalued 7.5, direct 7.9, support 9.6, weakened 39.2 gigamems."),
    ("example", 43, "On the small pinched gasket the CDCL solver's first learned clause says that colour 2 at vertex 0202 forces colour 2 at vertex 0122, derived via the clique hint; after 21 learned clauses it reaches the empty clause."),
    ("data", 43, "With default parameters the prefix encoding's time grows by more than a factor 15 per order (1.36K at n = 3 up to 1460G at n = 11), far worse than backtracking's 3 + sqrt 5; Algorithm 7.2.2.1X does n = 11 in 2.34G, over 600 times faster. With parameters found by F. Stappers using ParamILS (eq. (71)) the times drop to 13.2G at n = 11, a ratio near 3 + sqrt 5; that instance has 3^11 + 1 = 177148 variables and 4*3^11 + 6 = 708594 clauses."),
    ("data", 44, "Armin Biere's Kissat (2022 experiments) also shows growth of order (3 + sqrt 5)^n on the pinched gaskets; Knuth concludes that this kind of clause learning does not break that asymptotic barrier."),
    ("data", 44, "Flower snark line graphs L(J_q) (fsnark(q) with clique hints), q = 99, megamems: log 240, reduced 305, prefix 339, weakened 402, direct 448, multivalued 520, support 1091; log-encoded times grow roughly quadratically in q (249M at q = 99 to 630G at q = 6399), contrary to the linear growth seen in Fig. 92 for q <= 99."),
    ("construction", 44, "Sierpinski simplex graphs S(d)_n paste d^(n-1) d-cliques and have (d^n + d)/2 vertices (Fig. 114); S(4)_n is the Sierpinski tetrahedron graph, used by A. G. Bell in kite designs (1903). For even d the augmented graph adds edges from 0...0 to each j...j and is not d-colourable for n > 1 (eq. (72))."),
    ("data", 45, "For d = 4 with d-clique hints the ranking is roughly direct ~ multivalued ~ order < reduced < support < log ~ weakened (exercise 244); direct-encoding times 57.8K, 1.99M, 23.8M, 1.16G, 135G for n = 3..7, while the backtrack tree already has about 10^13 nodes at n = 4. For d = 5 the reduced encoding wins (156M, 1.78G, 17.9G, 172G for n = 3..6) and the log encoding is outclassed."),
    ("limitation", 44, "Why encodings rank differently on similar colouring families, and how the solver's parameters should be adapted to each encoding, is not understood."),
], rels=[
    ("applied-to", "constraint-satisfaction-problem", "pf7a p.39"),
    ("requires", "satisfiability-problem", "pf7a p.39"),
    ("requires", "algorithm-7-2-2-2c", "pf7a pp.42-43 (the solver of the experiments)"),
], facets=[M("68R07"), M("05C15", "relatedMatch"), A(CCS_SAT), A(CCS_GRAPHCOL, "relatedMatch")],
  aliases=["CSP to SAT", "SAT encodings of CSPs"])

C("csp-direct-encoding", "Direct encoding (CSP to SAT)", "technique", """
Encode each CSP variable v by one Boolean v_a = [v = a] per domain value, with at-least-one and
at-most-one clauses, and each constraint by one preclusion clause per forbidden tuple.""", [
    ("definition", 39, "For a ternary variable v: Boolean v_j = [v = j]; one clause v0 OR v1 OR v2 (at least one value, eq. (66)) and three binary clauses forbidding two values (at most one, eq. (67))."),
    ("definition", 46, "For a general (table) constraint: each nogood, a tuple of values that violates the constraint, gives a preclusion (or conflict) clause made of the complemented literals of that tuple; this works for k-ary constraints as directly as for binary ones. Nonequality of ternary u, v has three nogoods."),
    ("example", 47, "The ternary relation R(u,v,w) with seven allowed triples (eq. (78)) has 27 - 7 = 20 nogoods and so 20 preclusion clauses (eq. (79)) besides the per-variable clauses."),
    ("method", 48, "Encoded projections: projecting a k-ary relation onto pairs and adding preclusions for the forbidden pairs approximates it; for (78) the three binary projections need 3 + 3 + 1 preclusions and admit one extra triple (011), so one more ternary preclusion (eq. (86)) recovers the relation."),
    ("data", 48, "Exercise 256: about 1.2% of ternary relations on ternary domains equal the join of their binary projections (a lossless join dependency); of the other 98.8%, nearly half need five or fewer extra preclusions (exercise 257)."),
    ("limitation", 48, "The direct encoding is smallest when nogoods are few and is usually not forcing: asserting ~u0 in (79) lets unit propagation deduce nothing."),
    ("data", 48, "For n queens (exercise 7.2.2.2-400) the direct encoding is preferable for finding one solution, the support encoding for finding all; the two may also be used together."),
], rels=[
    ("specialises", "csp-sat-translation", "pf7a p.39, p.46"),
    ("applied-to", "constraint-satisfaction-problem", "pf7a p.46"),
], facets=[M("68R07"), A(CCS_SAT)], aliases=["direct encoding"])

C("csp-log-encoding", "Log encoding (CSP to SAT)", "technique", """
Encode a d-valued variable by the ceil(lg d) bits of its value in binary, forbidding the unused bit
patterns.""", [
    ("definition", 39, "For ternary v, drop v0 from the direct encoding: the pairs v2v1 = 00, 01, 10 read as binary numbers are 0, 1, 2, and the single clause ~v1 OR ~v2 (eq. (68)) forbids the fourth pattern; in general ceil(lg d) Boolean variables, which is also the minimum needed to distinguish d values."),
    ("definition", 41, "Ternary u != v in the log encoding takes three clauses forbidding u2u1v2v1 = 0000, 0101 and 1010 (Table 2)."),
    ("construction", 46, "u <= v for 4-bit log-encoded u and v (d = 16) is expressed by ten clauses using three auxiliary variables a1, a2, a3 private to this constraint (eq. (75), from Eq. 7.2.2.2-(169)); exercise 248 extends this to u <= v + t."),
    ("theorem", 48, "The log-encoded clauses (75) for u <= v are forcing (exercise 7.2.2.2-433): e.g. u4 = u1 = 1 and v2 = v1 = 0 make unit propagation set v8 = 1 and u8 = 0."),
    ("data", 42, "Fastest of the unhinted encodings on the pinched Sierpinski gasket of order 9 (8.1 gigamems) and on flower snark line graphs with q = 99 (240 megamems), but totally outclassed for d = 5 colours."),
    ("data", 45, "For d = 4 the prefix encoding coincides with the log encoding; the order encoding becomes distinct from the others only for d > 3."),
], rels=[
    ("specialises", "csp-sat-translation", "pf7a p.39"),
    ("applied-to", "constraint-satisfaction-problem", "pf7a p.39"),
], facets=[M("68R07"), A(CCS_SAT)], aliases=["log encoding", "binary-number encoding"])

C("csp-order-encoding", "Order encoding (CSP to SAT)", "technique", """
Encode a d-valued variable v by Booleans v_j = [v >= j], a monotone (unary) representation that
makes order constraints short 2SAT clauses.""", [
    ("definition", 41, "Also called the unary encoding: v_j = [v >= j] (as in Eq. 7.2.2.2-(163)). For d = 3 it is not really new: v1v2 = 00, 10, 11 correspond to log-encoded v2v1 = 10, 00, 01 under a renaming of the two variables (with one complemented)."),
    ("formula", 46, "For any fixed t, u <= v + t on domain {0,...,d-1} is the conjunction of the binary clauses ~u_j OR v_{j-t} over the appropriate j (eq. (73), omitting ~u0 or v_d when they arise); u < v (t = -1) becomes v1, ~u1 OR v2, ..., ~u_{d-2} OR v_{d-1}, ~u_{d-1} (eq. (74))."),
    ("method", 46, "Exercises 7.2.2.2-405 and 406 give 2SAT encodings of au + bv <= c, uv <= a and uv >= a for constants a, b, c; exercise 7.2.2.2-407 gives a 3SAT form of u + v <= w when all three are order-encoded."),
    ("data", 45, "With d = 4 colours and clique hints the order encoding ties with direct and multivalued for best on the augmented Sierpinski tetrahedron benchmarks (exercise 244)."),
], rels=[
    ("specialises", "csp-sat-translation", "pf7a p.41, p.46"),
    ("applied-to", "constraint-satisfaction-problem", "pf7a p.46"),
], facets=[M("68R07"), A(CCS_SAT)], aliases=["order encoding", "unary encoding"])

C("csp-support-encoding", "Support encoding (CSP to SAT)", "technique", """
Encode each binary constraint by support clauses: if u takes value a then v takes one of the
values compatible with a, and symmetrically; k-ary constraints go through a hidden variable whose
values are the allowed tuples.""", [
    ("definition", 47, "For a binary relation R(u,v) with domains D_u, D_v, start with the per-variable at-least-one and at-most-one clauses and add, for each a in D_u, the clause ~u_a OR (OR of v_b over b with ab in R), and symmetrically for each b in D_v (eq. (76)). Example: ~u0 OR v1 OR v2 says u = 0 implies v = 1 or v = 2."),
    ("construction", 47, "A k-ary relation R(v1,...,vk) is split into k binary relations R_j(v_j, R) with a new hidden variable R whose domain is the set of tuples satisfying R, R_j(a, a1...ak) holding iff a = a_j (eq. (77)); this mirrors representing a hypergraph by a bipartite graph (Eq. 7-(57)). For the seven-tuple relation (78) the encoding is (80)-(82); at-most-one clauses for R are unnecessary (exercise 252)."),
    ("theorem", 48, "The support encoding is always forcing (exercise 260, treating the hidden-variable Booleans as auxiliary): in the example, asserting ~u0 propagates to falsify five tuple variables and three literals of v and w and then forces w1."),
    ("theorem", 49, "The support clauses coincide with the dual Horn clauses of domain filtering (eq. (89)), apart from those subsumed by at-least-one clauses; this is why SAT solvers handle them efficiently."),
    ("assumption", 48, "The support encoding is smallest when few tuples are allowed, the direct encoding when few are forbidden; the trade-off is often tricky."),
], rels=[
    ("specialises", "csp-sat-translation", "pf7a p.41, p.47"),
    ("applied-to", "constraint-satisfaction-problem", "pf7a p.47"),
], facets=[M("68R07"), A(CCS_SAT)], aliases=["support encoding", "support clauses"])

# ------------------------------------------------------------------ consistency

C("definition-7-2-2-3v", "Definition V (viable and weakly viable bindings; forward and domain consistency)", "mathematical-object", """
Knuth's Definition V: a binding (v, a) is viable at a search node when every constraint on v has a
tuple with v = a whose other values all lie in current domains, and weakly viable when this holds
for the constraints in which v is the only active variable; forward consistency and domain
consistency require every active binding to be weakly viable, respectively viable.""", [
    ("definition", 50, "Definition V: (v, a) is viable in subproblem alpha when every constraint involving v contains a tuple with v = a and every other variable's value in its current domain; weakly viable when this holds for the constraints in which v is the only active variable. A non-viable value can be deleted from D_v without losing solutions."),
    ("definition", 51, "Forward consistency (FC) holds at a node iff every active binding is weakly viable: a constraint with a single active variable restricts that variable to values consistent with the values already assigned."),
    ("definition", 51, "Domain consistency (DC) holds at a node iff every active binding is viable; equivalently no value of an active variable would wipe out (empty) another active variable's domain; equivalently every binding has a supporting tuple in every constraint on its variable; equivalently domain filtering changes nothing (exercise 263)."),
    ("example", 51, "Eight queens as a 16-variable CSP (r_i = j and c_j = i for a queen at row i, column j): from a three-queen position FC must branch through subproblems (b)-(e) before finding the extension impossible (Fig. 115), while DC detects impossibility without branching (Fig. 116), e.g. binding (r6, 5) would wipe out r3."),
    ("cost", 51, "FC is cheap to maintain: after v = a only constraints with exactly one remaining active variable w need examining, and w's domain is restricted to the values completing an allowed tuple. DC is harder because constraints not involving the newly assigned variable can also lose supports (p.52)."),
    ("theorem", 54, "Algorithm 7.2.2.1X essentially maintains forward consistency, and so does Algorithm 7.2.2.1C for any XCC problem viewed as a CSP: covering, hiding and purifying remove exactly the options incompatible with the chosen one, leaving every active binding weakly viable; LEN(i) is the number of active bindings of item i."),
], rels=[
    ("requires", "constraint-satisfaction-problem", "pf7a p.50"),
], facets=[M("68T20"), A(CCS_CLP)], aliases=["Definition 7.2.2.3V", "viable binding", "forward consistency", "FC"])

C("generalized-arc-consistency", "Domain consistency (DC)", "technique", """
Keep every active binding viable (Definition V) during a CSP search, by filtering domains after
each branch; Knuth's measurements show when this look-ahead repays its cost over forward
consistency. (The record id follows the constraint-programming name, generalised arc consistency;
that identification is our judgement and is not made on these pages.)""", [
    ("definition", 51, "DC holds when every value in every active domain has a supporting tuple in every constraint on that variable (Definition V)."),
    ("data", 54, "16 queens (14772512 solutions): the plain backtrack tree has 1,141,190,303 nodes; as exact cover with Algorithm 7.2.2.1X (forward consistency and MRV) 193,021,021 nodes, a 6-fold reduction; maintaining full DC before each branch 139,562,927 nodes, under 10 per solution; with symmetry (exercise 483) about 5 million."),
    ("data", 54, "Time per node decides: the bitwise backtracker (Algorithm 7.2.2W) finds all 16-queens solutions in 9 G against 40 G for Algorithm 7.2.2.1X; the 5-meganode DC method of exercise 483 with C. Bessiere's AC6 (Artificial Intelligence 65, 1994) still needs 26 G."),
    ("data", 55, "Knuth found FC faster than DC in most problems he studied; preprocessing an XCC with Algorithm 7.2.2.1P is like applying DC once. D. Sabin and E. Freuder (LNCS 874, 1994) showed random CSPs with suitable parameters favour DC, but random problems can mislead."),
    ("example", 55, "(d,n)-modstep problem: d-ary sequences x0...x_{n-1} with each next value equal to the current one or one more mod d (eq. (93)); for d = 3, n = 4 there are 15 solutions. For d = 4, n = 5 after x0 <- 0, FC reduces two domains while DC also shrinks the other two."),
    ("data", 56, "Exercise 283: the (n-1,n)-modstep tree has about 2^n n nodes under FC but about n^(3/2) under DC. The (23,24) case: Algorithm 7.2.2.1C finds its 575 solutions in 267 gigamems, Algorithm S in 29 megamems."),
    ("data", 56, "Slow growth permutations (p_{k+1} <= p_k + 1; 2^(n-1) of them, exercise 287), n = 24: Algorithm 7.2.2.1C takes 3 teramems and a 3.5-giganode tree, Algorithm S 96 gigamems and 42 meganodes; but an improved model (exercise 288) lets Algorithm 7.2.2.1C win with FC only (17.4 gigamems, 33.6 meganodes) while Algorithm S slows to 132 G."),
    ("data", 56, "Algorithm S beats Algorithm 7.2.2.1C on modstep for n >= 8 and on slow growth for n >= 12, but is usually worse than the best FC methods on Section 7.2.2.1's problems; exceptions include double word squares, alphabet blocks, radio link frequency assignment (RLFAP; Cabon, de Givry, Lobjois, Schiex and Warners, Constraints 4, 1999) and fillomino puzzles (exercises 289-297)."),
    ("data", 74, "On thirteen XCC benchmarks (table (130)) FC was always the method of choice, marginally (D, O, R, Y) or spectacularly (L, S); DC sometimes even gave larger trees (C, R, S) yet cut nodes by an order of magnitude on H, O, U, Y (65-fold on O); mems per node ranged from about 200 (FC on L, M, S) to over 100,000 (DC on U, Y) and a million (O)."),
    ("data", 74, "On eleven problems chosen as hard for FC (table (131): A, E, F, G, I, N, P, T, V, Z) a DC variant of Algorithm S won all but G, where the FRB heuristic with FC won (41.7 G); e.g. Z (the (23,24)-modstep) 203.7 G with the best FC against 29.4 M with DC-MRV, F (a fillomino) 10.5 G against 139.1 M with DC-WTD."),
], rels=[
    ("applied-to", "constraint-satisfaction-problem", "pf7a pp.50-56"),
    ("requires", "definition-7-2-2-3v", "pf7a p.51"),
], facets=[M("68T20"), A(CCS_CLP), A(CCS_DISCSEARCH, "relatedMatch")],
  aliases=["domain consistency", "DC", "maintaining domain consistency"])

C("domain-filtering", "Domain filtering (constraint propagation)", "technique", """
Repeatedly delete from a variable's domain the values that have no supporting tuple in some
constraint, until nothing changes (domain consistency) or a domain empties (wipeout).""", [
    ("example", 49, "In the four-variable example (87) filtering alone determines the unique solution 1212; Knuth names this process domain filtering."),
    ("construction", 49, "Each binary relation R(u,v) gives |D_u| + |D_v| definite (in fact dual) Horn clauses: if v takes none of the values compatible with a then u != a, and symmetrically (eq. (89)), omitting those with impossible premises; filtering is then exactly the Horn-core computation of Algorithm 7.1.1C, which is efficient."),
    ("definition", 52, "revise(c, v): delete from D_v every value a for which constraint c has no tuple with v = a and all other variables in their current domains (eq. (90)); applying it to all (c, v) until no change yields domain consistency."),
    ("example", 52, "Line labelling of the histoscape (26 variables with four labels each, 6 binary and 13 ternary constraints): filtering fixes every interior line and leaves two labels on each boundary line (eq. (91)), essentially finding the four solutions without search; FC does badly here unless ternary constraints become binary through hidden variables (exercises 270, 273, 274)."),
    ("method", 53, "Stronger filters: making the hidden variables mutually domain consistent (exercise 271); singleton domain consistency removes a from D_v when assigning v = a gives a subproblem that cannot be made DC (exercise 275); path consistency deletes a pair ab from a binary constraint R_uv when no value c has ac in R_uw and bc in R_vw, adding binary rather than unary constraints (exercise 276)."),
    ("history", 48, "Consistency was championed by A. K. Mackworth (Artificial Intelligence 8, 1977) and extended by many others."),
], rels=[
    ("applied-to", "constraint-satisfaction-problem", "pf7a pp.49-53"),
    ("requires", "algorithm-7-1-1c", "pf7a p.49 (filtering is the Horn core computation)"),
    ("requires", "horn-function", "judgement: filtering is stated as Horn-clause propagation, pf7a p.49"),
], facets=[M("68T20"), A(CCS_CLP)], aliases=["constraint propagation", "propagation", "revise"])

C("algorithm-7-2-2-3d", "Algorithm D (Domain filtering)", "algorithm", """
Knuth's Algorithm 7.2.2.3D: a queue-driven domain-filtering loop with time stamps that reduces the
domains of a CSP to domain consistency, or reports a wipeout.""", [
    ("contract", 52, "Input: a CSP, possibly with some variables already assigned (all constraints without active variables assumed satisfied). Output: wipeout if some domain becomes empty; otherwise domains reduced to domain consistency with the set of solutions unchanged."),
    ("method", 53, "Six steps D1-D6: queue all active variables; repeatedly take a variable v from the queue; for each constraint c on v certified before v last changed, revise every active variable w of c (including v, exercise 267), then certify c with a new time stamp; a changed domain stamps w and re-queues it, an emptied domain ends with wipeout."),
    ("invariant", 53, "A queued v has changed since constraint c was certified exactly when STAMP(v) > STAMP(c); the stamps avoid needless revise calls, and INQ(v) records queue membership."),
    ("limitation", 53, "Can still make many redundant tests; exercises 268-269 reach DC with near-minimum work using the Horn core algorithm."),
], rels=[
    ("implements", "domain-filtering", "pf7a pp.52-53"),
    ("solves", "constraint-satisfaction-problem", "judgement: it establishes domain consistency or detects inconsistency, a partial solution of the CSP"),
], facets=[M("68T20"), M("68W40", "relatedMatch"), A(CCS_CLP)], aliases=["Algorithm 7.2.2.3D", "Domain filtering"])

# ------------------------------------------------------------------ domain representation, dancing cells

C("sparse-set", "Sparse-set data structures", "data-structure", """
Paired permutation and inverse arrays that support constant-time deletion and exact undoing during
backtracking.""", [
    ("definition", 59, "Domain of v as two mutually inverse permutations DOM_v and IDOM_v of {0,...,d-1} plus SIZE(v): D_v is the first SIZE(v) entries of DOM_v, in any order, and a is in D_v iff IDOM_v[a] < SIZE(v) (eqs. (106)-(109))."),
    ("method", 59, "Deletion swaps a with the last element of the live prefix and decrements SIZE(v); undeletion is free (increment SIZE), so a whole round of deletions is undone by restoring the old SIZE(v), the only value that needs trailing."),
    ("invariant", 60, "Reading DOM_v from position d-1 down to SIZE(v) lists the values not in D_v in exactly the order they were deleted, so the most recent changes sit together at positions SIZE(v), SIZE(v)+1, ...; the array is more cache-friendly than a linked list but does not preserve element order (exercise 302)."),
    ("construction", 60, "Reversible sparse bitset: a set of d elements stored as q = ceil(d/e) words of e bits (eq. (111)) plus a sparse-set list D[0..q-1] with a count S of the nonzero words (eq. (112)); intersections touch only the first S words (exercise 304), and the structure is made reversible by trailing word changes and the old S (Fig. 118)."),
], rels=[
    ("applied-to", "constraint-satisfaction-problem", "pf7a pp.59-60 (domain representation)"),
], facets=[M("68P05"), A(CCS_DS)], aliases=["sparse set", "reversible sparse bitset"], defines=False)

C("dancing-cells", "Dancing cells", "technique", """
Knuth's sparse-set replacement for dancing links in exact-cover solvers.""", [
    ("history", 61, "Christine Solnon asked the author in 2020 whether sparse sets could compete with the dancing links at the core of Algorithm 7.2.2.1C; the answer was yes, she proposed the name 'dancing cells', and Algorithm 7.2.2.3C includes many of her ideas."),
    ("construction", 61, "Memory layout (Table 3, for the toy problem 7.2.2.1-(49)): arrays ITEM, SET and NODE; NODE entries have fields ITM, LOC, CLR. SET[i...] lists where item i occurs, SET[i-1] is SIZE(i) and SET[i-2] is POS(i), the item's index in ITEM; spacers between options store the option lengths."),
    ("invariant", 62, "ITEM/POS and SET/LOC are inverse pairs like DOM/IDOM: POS(ITEM[k]) = k, ITEM[POS(i)] = i, LOC(SET[i]) = i and SET[LOC(x)] = x (eqs. (114)-(115)); active items occupy ITEM[0..ACTIVE-1] and i's current options are SET[i..i+SIZE(i)-1], its domain when the XCC is seen as a CSP (eq. (116)); ITM and CLR never change."),
    ("method", 62, "One routine hide(i, c) replaces cover, hide, commit and purify: it removes each option of i's list (except, for secondary i with colour c != 0, those colouring i with c) from the lists of its other items; no unhide is needed. If a primary item is about to lose its last option, hide sets FLAG and stops so the search backtracks at once (exercises 313, 317)."),
    ("data", 64, "Extreme XC with all 2^n - 1 options on n = 15 items: all 1,382,958,545 solutions in 432 gigamems (313 mems per solution, 10.8 per update) against 611 gigamems (442, 15.2) for dancing links; 108,056,025 matchings of the 'bizarre' graph (q = r = 6) in 15.2 G against 19.4 G."),
    ("data", 64, "On thirteen XCC benchmarks (table (119)) the dancing-cells/dancing-links time ratio ranges from 0.558 (O) to 5.816 (R); Knuth: you win some, you lose some, and it is not clear why. With the forced-move streamlining of Algorithm C+ (exercise 318, table (120)) the range becomes 0.557 to 3.515."),
], rels=[
    ("implements", "sparse-set", "pf7a p.61"),
    ("variant-of", "dancing-links", "pf7a p.61 (sparse sets in place of doubly linked lists)"),
    ("applied-to", "xcc-problem", "pf7a p.63"),
], facets=[M("68P05"), M("05B40", "relatedMatch"), A(CCS_DS), A(CCS_BACKTRACK, "relatedMatch")],
  aliases=["Solnon's dancing cells"])

C("algorithm-7-2-2-3c", "Algorithm C (Exact covering with colors, dancing cells)", "algorithm", """
Knuth's Algorithm 7.2.2.3C: visits all solutions of an XCC problem with the conventions of
Algorithm 7.2.2.1C but on sparse-set ('dancing cells') structures, trailing list sizes instead of
relinking.""", [
    ("contract", 63, "Input: an XCC problem (primary and secondary items, options with colours) as in Algorithm 7.2.2.1C. Output: every solution, as the nodes x0...x_{l-1} of the chosen options. Uses backtrack lists x and y and a trail of (item, size) pairs."),
    ("method", 63, "Eleven steps C1-C11: set up Table 3 (stop if a primary item has no options); choose an active primary item i of minimum SIZE (MRV; exercise 312 tie-break); deactivate i and hide it; trail the sizes of all active items; try each option in i's list in turn, deactivating its other items and hiding them with their colours, backtracking at once if hide raises FLAG; on backtrack restore sizes from the trail and ACTIVE from the saved count."),
    ("assumption", 66, "Step C4 hides i once before trying any of its options, valid only for d-way branching (the same optimisation as step C4 of Algorithm 7.2.2.1C, impossible in Algorithm 7.2.2.1M)."),
    ("data", 64, "Benchmarks against Algorithm 7.2.2.1C (table (119)), e.g. C (MacMahon's 30 cubes) 42.2 G vs 51.9 G, O (chunky-octs, preprocessed) 7105.4 G vs 12732.0 G, R (radio-colouring Mycielski's M4) 4.8 G vs 0.8 G, L (Langford pairs, n = 16) 881.2 G vs 1123.3 G."),
    ("method", 65, "Algorithm C+ (exercise 318) streamlines items with a single remaining option (forced moves) and improves the scorecard, e.g. H 407.4 G (was 623.4 G), S 125.9 G (was 211.4 G)."),
    ("method", 67, "Algorithm B (answer to exercise 322) reformulates C+ with binary branching (search tree with stages and levels, diagram (121)) and an arbitrary heuristic h(i) for choosing the branch item, minimised over active primary items with ties broken by internal code; h(i) = SIZE(i) gives MRV."),
], rels=[
    ("solves", "xcc-problem", "pf7a p.63"),
    ("implements", "dancing-cells", "pf7a p.63"),
    ("variant-of", "algorithm-7-2-2-1c", "pf7a p.63 (same conventions, sparse sets instead of linked lists)"),
    ("implements", "mrv-heuristic", "pf7a p.63 step C2"),
], facets=[M("05B40"), M("68P05", "relatedMatch"), A(CCS_BACKTRACK), A(CCS_COMBALG, "relatedMatch")],
  aliases=["Algorithm 7.2.2.3C", "Exact covering with colors (dancing cells)", "Algorithm C+"])

C("dynamic-variable-ordering", "Dynamic ordering of choices (minimum remaining values)", "technique", """
Letting each node of a backtrack search decide which variable to branch on next from the current
state, rather than fixing the order.""", [
    ("data", 66, "MRV's own cost is small: at most 8% of the running time in table (120) except Problem R; in Problem L about 33 G of 814.7 G is spent in step C2, and in C, O, U and W it is negligible, which invites spending more effort on the choice."),
    ("method", 66, "Without MRV, binary branching suits better: after exploring item i covered by option o, the heuristic may next branch on a different item (exercise 320)."),
    ("method", 68, "FRB (failure rate based; H. Li, M. Yin and Z. Li, LIPIcs 210, 2021): each primary item keeps FR(i) (initially 0.5) and TRY(i) (initially 1); after trying to cover i, TRY increases and FR moves to FR/TRY on success or FR + (1 - FR)/TRY on failure, failure meaning another item lost its last option (eq. (123)); branch on minimum SIZE(i)/FR(i) (eq. (124)). It is dual to WTD, crediting the item tried rather than the item wiped out; after m tries FR is an odd multiple of 1/(2m+2), exact in floating point."),
    ("data", 69, "On fourteen benchmarks (table (125)) MRV (Algorithm C+) won 8, WTD 3 and FRB 3: e.g. Problem Y MRV 23.6 G, WTD 6.6 G, FRB 2.6 G; Problem J (24 independent copies of a small option set on which MRV has 'bad focus') MRV 50.3 G against 0.8 M for WTD and 1.9 M for FRB. FRB takes 11.0 G on queens-and-knights against 7.9 G for MRV."),
    ("data", 76, "On Problem P (prime queen attacking, 10 x 10) FRB with FC unexpectedly came second only to DC methods."),
], rels=[
    ("applied-to", "constraint-satisfaction-problem", "pf7a pp.65-69"),
    ("applied-to", "xcc-problem", "pf7a pp.65-69"),
], facets=[M("68T20"), A(CCS_HEUR)], aliases=["variable ordering heuristics", "FRB", "failure rate based heuristic"], defines=False)

C("dom-wdeg-heuristic", "WTD (weighted) variable ordering, dom/wdeg", "technique", """
Conflict-directed branching: give each item (constraint) a weight that grows whenever it causes a
backtrack, and prefer items whose domain size is small relative to that weight.""", [
    ("definition", 67, "In XCC terms, each primary item i has WT(i), initially 1, incremented whenever the search must backtrack because i lost its last option; the heuristic (122) favours small SIZE(i) relative to WT(i). Knuth calls it WTD ('weighted')."),
    ("history", 67, "Introduced in 2004 by F. Boussemart, F. Hemery, C. Lecoutre and L. Sais (European Conf. on AI 16, 146-150) as a 'conflict-directed heuristic'; for general CSPs they weight each constraint and give a variable the sum of the weights of constraints containing it and another unassigned variable, under the name dom/wdeg."),
    ("example", 67, "Queens and knights: place 8 nonattacking queens and 5 knights forming a cycle of knight moves; impossible since knight cycles have even length. MRV places the queens first (at most 8 options each, knights over 50) and re-proves the knight failure 92 times, once per queen solution."),
    ("data", 68, "Algorithm B with WTD needs the knight failure only five times and proves unsatisfiability in about 759 megamems, against 7.9 gigamems for MRV-based Algorithm C+ (exercise 326)."),
    ("data", 68, "On real instances: Problem Y 6.6 G (MRV 23.6 G), Problem H 19.6 G (MRV 407.4 G), small gains on K and M, but slower on the other nine problems of (120), e.g. L 1080.5 G against 814.7 G."),
], rels=[
    ("specialises", "dynamic-variable-ordering", "pf7a p.67"),
    ("applied-to", "xcc-problem", "pf7a pp.67-68"),
    ("applied-to", "constraint-satisfaction-problem", "pf7a p.68"),
], facets=[M("68T20"), A(CCS_HEUR)], aliases=["WTD", "dom/wdeg", "conflict-directed heuristic", "weighted degree heuristic"])

# ------------------------------------------------------------------ XCC supports and Algorithm S

C("xcc-supports", "Support matrix and trigger stacks for XCC", "technique", """
Maintain domain consistency in an exact-cover-with-colours search by recording, for each active
option and active primary item, a compatible option containing that item; losing a support
triggers repair or purging.""", [
    ("definition", 70, "Support matrix S[o, i] over active options o and active primary items i: '#' when i is in o, otherwise an option o' compatible with o (eq. (92)) that contains i, a witness that choosing o does not wipe out i's domain. A set of options is domain consistent iff a complete support matrix exists."),
    ("example", 70, "Toy problem (113) with an extra option 'r y:A': the matrix (126) has an unavoidable hole at S[10, q], so option 10 is purged; S[19, p] is then repaired to 00 but S[16, p] cannot be, so 16 is purged, leaving a valid matrix (127)."),
    ("construction", 71, "Algorithm S stores the inverse: each option o' has a trigger stack of the pairs (o, i) it supports; each option has a fixit stack of holes triggered by lost supports, and a queue Q holds options with nonempty fixit stacks."),
    ("definition", 71, "An option becomes inactive by being chosen, blocked (incompatible with a choice), removed (on backtracking to its stage) or purged (no support); forward consistency uses only the first three."),
    ("invariant", 72, "Ages: c_r and the options it blocks get age 2r - 1; a removed c_{r+1} drops from 2r + 1 to 2r; purged options inherit the age of the latest deactivation; the stage option sets are then given by thresholds on AGE (eq. (129), exercise 336), and each is domain consistent."),
    ("cost", 72, "The matrix has nearly MN non-# entries for M options and N items, so trigger stacks average nearly N entries; a naive opt_out is too slow, and the remedy is to keep trigger stacks sorted by age (Algorithm O+, exercise 344). Supports never need undoing on backtrack."),
], rels=[
    ("applied-to", "xcc-problem", "pf7a pp.69-72"),
    ("implements", "generalized-arc-consistency", "pf7a p.70"),
], facets=[M("68T20"), M("05B40", "relatedMatch"), A(CCS_CLP), A(CCS_DS, "relatedMatch")],
  aliases=["XCC supports", "support matrix", "trigger stack", "fixit stack"])

C("algorithm-7-2-2-3s", "Algorithm S (XCC with supports)", "algorithm", """
Knuth's Algorithm 7.2.2.3S: solves XCC problems like Algorithm C while maintaining full domain
consistency, purging options that have lost all support.""", [
    ("contract", 72, "Same problems as Algorithm 7.2.2.3C; looks ahead by purging unsupported options. Requires the first item of every option to be primary."),
    ("method", 72, "Eleven steps S1-S11 with binary branching by stages: initialise as in C1 and establish DC (Algorithm A, exercise 341); in each stage pick an active primary item by any heuristic (forced moves first), trail sizes, choose its first option, block everything incompatible (exercise 347) and fill holes with empty_q (Algorithm E, exercise 340); on failure or after the subtree, untrail and remove that option with opt_out (Algorithm O+, exercise 344) and refill."),
    ("data", 56, "(23,24)-modstep: 575 solutions in 29 megamems against 267 gigamems for Algorithm 7.2.2.1C; slow growth permutations, n = 24: 96 gigamems and 42 meganodes against 3 teramems and 3.5 giganodes."),
    ("data", 73, "Table (130): with MRV, WTD or FRB in step S4, Algorithm S was never faster than the best FC method on the thirteen standard benchmarks (e.g. L: 7.0 T vs 814.7 G; O: 8.2 T and 7.1 meganodes vs 6.1 T and 461.5 meganodes)."),
    ("data", 74, "Table (131): on eleven FC-hard problems a DC variant wins all but G, e.g. A (alphabet blocks) 13.0 G with WTD vs 59.1 G, P (prime queen attacking) 531.7 G with WTD vs 1.4 T, Z 29.4 M vs 203.7 G."),
    ("history", 76, "Knuth solved two 10 x 10 prime-queen-attacking variants with Algorithm S in 2022 (the closed-tour one after 6.4 T), the first problem he solved with DC that he could not solve with FC; Problem P uses Peter Weigel's refined options exploiting bipartiteness of knight moves (exercise 349)."),
], rels=[
    ("solves", "xcc-problem", "pf7a p.72"),
    ("implements", "xcc-supports", "pf7a pp.71-72"),
    ("implements", "dancing-cells", "pf7a p.69"),
    ("variant-of", "algorithm-7-2-2-3c", "pf7a p.72 (same problems, adds domain consistency)"),
], facets=[M("05B40"), M("68T20", "relatedMatch"), A(CCS_BACKTRACK), A(CCS_CLP, "relatedMatch")],
  aliases=["Algorithm 7.2.2.3S", "XCC with supports"])

C("mcc-sparse-set-method", "Sparse-set MCC solving (Algorithm F)", "technique", """
Multiple covering with colours solved on dancing-cells structures by binary branching on the
first option of a chosen primary item, with per-item SLACK and BOUND.""", [
    ("definition", 77, "MCC: options are sets of items; each primary item i has an interval [u_i .. v_i] with u_i <= v_i and v_i > 0; a solution is a set of mutually compatible options (secondary colours agreeing) containing each primary item between u_i and v_i times; blank colours are unique, so two options blank on the same item are incompatible; XCC is the case u_i = v_i = 1."),
    ("history", 77, "Filip Stappers showed in 2023 that MCC problems suit dancing cells, extending Algorithm B to Algorithm F (exercise 352), which usually beats Algorithm 7.2.2.1M."),
    ("method", 77, "Binary branch on an option o (o in S or not); SIZE(i) counts i's current options; SLACK(i) = v_i - u_i is fixed and BOUND(i), initially v_i, drops when an option containing i is chosen (eq. (132)); items with SIZE 0 are made inactive, the problem being unsatisfiable if such an i is primary with u_i > 0."),
    ("formula", 78, "Item i with SIZE(i) = s faces a d_i-way choice of its first included option, d_i = SIZE(i) + 1 - (BOUND(i) monus SLACK(i)) with x monus y = max(x - y, 0); MRV picks minimum d_i, and d_i = 1 is a forced move (all options of i must be included), generalising SIZE(i) = 1 for XCC."),
    ("data", 78, "Table (134) of fifteen MCC benchmarks: e.g. N (16 queens with no three in a line) 1786.8 G with dancing links against 87.4 G with dancing cells (MRV); T (Tullis's tapestry) 1081.4 G against 283.0 G with FRB; but D (5-queens domination) 4.2 G against 17.4 G, and W (Wainwright's partridge puzzle, n = 6) 3048.4 G with WTD against 4.7 G with MRV."),
    ("limitation", 79, "The results are the tip of an iceberg: other branching strategies and problem families remain, a portfolio of techniques is expected to evolve, and many of these problems lie at the edge of feasibility."),
], rels=[
    ("applied-to", "mcc-problem", "pf7a pp.76-78"),
    ("requires", "dancing-cells", "pf7a p.77"),
    ("requires", "mcc-problem", "pf7a p.77"),
], facets=[M("05B40"), A(CCS_BACKTRACK), A(CCS_DS, "relatedMatch")],
  aliases=["Algorithm F (MCC with dancing cells)", "Stappers's Algorithm F"])
