"""Concept content for pf0b Section 7.1.1, in our own words (formulas and numbers are facts).

O(kind, text, page): read in pf0b on that printed page (standing observed).
C(kind, text, check): computed or derived by this investigation (standing provisional), with the
tool or output that establishes it. Nothing here transcribes Knuth's prose, steps or exercises.
"""
U = "pf0b:7.1.1"
SRC = "sources/registry.tsv:fasc0b.ps.gz"
R = "research/inventory/pf0b-boolean-basics/"


def O(kind, text, page):
    return {"kind": kind, "text": text, "at": f"pf0b:p{page.split('-')[0]}", "standing": "observed",
            "evidence": f"{SRC} p.{page}"}


def C(kind, text, check, page):
    return {"kind": kind, "text": text, "at": f"pf0b:p{page}", "standing": "provisional",
            "evidence": R + check}


def rel(r, to, page, standing="observed", ev=None):
    return {"rel": r, "to": to, "standing": standing, "evidence": ev or f"pf0b p.{page} ({SRC})"}


RB = "data/readback-output.txt (tools/readback.py)"
TAB = "data/tables_small-output.txt, data/boolcount-n5-output.txt, data/burnside-output.txt"

CONCEPTS = {
"boolean-normal-forms": dict(
    label="Disjunctive and conjunctive normal forms", aliases=["DNF", "CNF", "full disjunctive normal form", "disjunctive prime form", "conjunctive prime form", "minterm", "minclause", "implicant"],
    type="mathematical-object",
    summary="ORs of ANDs of literals (DNF) and ANDs of ORs (CNF); every function has a unique full DNF of minterms and full CNF of minclauses, and a unique disjunctive prime form (all prime implicants), while a shortest DNF may use fewer prime implicants and is NP-hard to find in general.",
    content=[
        O("formula", "Boole's law of development (20): f(x1..xn) = (g AND NOT xn) OR (h AND xn) with g = f(..., 0), h = f(..., 1); iterating it with the distributive law yields the disjunction of minterms (conjunctions in which every variable or its complement occurs), one per 1 in the truth table.", "6"),
        O("definition", "Full disjunctive normal form: an OR of minterms, unique up to order; full conjunctive normal form (Peirce 1880): an AND of minclauses, one per 0 of the truth table; 0 is the empty disjunction and 1 the empty conjunction. DNF and CNF in general (names after Bernays 1918) are (24) and (25), with literals x or NOT x.", "7"),
        O("definition", "An implicant is a term of a DNF (its truth implies f); a prime implicant (Quine 1952) is one from which no literal can be dropped. The disjunctive prime form is the OR of all prime implicants; a prime clause and the conjunctive prime form are defined dually.", "7-8"),
        O("example", "The function with truth table 1100 1001 0000 1111 (22) has 8 true points (28) and 5 maximal subcubes (29), hence 5 prime implicants (30); two of them are interchangeable, so a shortest DNF has 4 terms.", "6-9"),
        C("example", "Recomputed: the maximal subcubes of (28) are *100, *111, 0*00, 000*, 11** (position order wxyz) and no 3 of them cover the 8 points, so the minimum DNF has exactly 4 terms.", RB, "8"),
        O("limitation", "Finding a best DNF is NP-complete (Section 7.9); for small problems see McCluskey (1965) and Fiser and Hlavicka (2003).", "9"),
        O("construction", "3CNF: every clause has three literals; 3SAT is not really easier than SAT (exercise 39). A 3CNF whose clauses each involve three distinct variables is satisfiable if it has at most 7 clauses (each clause kills 1/8 of the points), so interesting instances have at least 8 clauses; Rivest's 8-clause formula (32), from the associative block design of 6.5-(13), is unsatisfiable while any 7 of its clauses have exactly 2 solutions.", "10"),
        C("data", "Executed: (32) is unsatisfiable, each 7-subset has exactly 2 solutions, and the first seven force x1x2x3 = 001.", RB, "10"),
    ],
    relations=[rel("requires", "subcube", "8"), rel("requires", "prime-implicant", "8")],
    msc=[("06E30", "broadMatch"), ("03B05", "relatedMatch"), ("94C11", "relatedMatch")]),
"multilinear-representation": dict(
    label="Multilinear representation (Zhegalkin polynomial)", aliases=["algebraic normal form", "Reed-Muller expansion", "Zhegalkin polynomial"],
    type="mathematical-object",
    summary="Every Boolean function is uniquely a sum modulo 2 of some of the 2^n monomials x_{i1}...x_{ik}, obtained by repeatedly splitting f = g XOR (h AND xn) with g = f(...,0) and h = f(...,0) XOR f(...,1).",
    content=[
        O("formula", "(16)-(17), after Zhegalkin (1928): f(x1..xn) = g(x1..x(n-1)) XOR (h(x1..x(n-1)) AND xn) with g = f(..., 0) and h = f(..., 0) XOR f(..., 1), where AND binds tighter than XOR.", "5"),
        O("theorem", "Recursing on g and h down to constants and using x AND 0 = 0, x AND 1 = x XOR 0 = x gives a unique polynomial, linear in each variable, over the 2^n terms 1, x1, x2, x1x2, x3, ...; the constant 0 is needed only for f = 0 and the constant 1 only when f(0..0) = 1.", "6"),
        O("example", "Worked instance: f(x,y,z) = (1 + xy + xz + yz + xyz) mod 2.", "6"),
        O("formula", "x XOR y = (x + y) mod 2 (5), so XOR and AND are addition and multiplication in the two-element field; XOR is associative, x XOR x = 0, and (x XOR y) AND z = (x AND z) XOR (y AND z) (6).", "4"),
    ],
    relations=[rel("requires", "bitwise-boolean-operations", "4")],
    msc=[("06E30", "broadMatch"), ("94C11", "relatedMatch")]),
"subcube": dict(
    label="Subcubes of the n-cube (wildcard strings)", aliases=["k-cube", "consensus of subcubes", "maximal subcube"],
    type="mathematical-object",
    summary="Strings over {0, 1, *} naming the points that agree with the fixed positions; an implicant of f is a subcube inside f's set of true points and a prime implicant is a maximal one; two subcubes have a consensus exactly when they clash in one coordinate.",
    content=[
        O("definition", "A subcube is a string with asterisks as wild cards (as in Section 6.5); each implicant corresponds to a subcube contained in the set of points where f = 1, and each prime implicant to a maximal subcube (maximal number of asterisks, minimal number of literals).", "8"),
        O("formula", "Exercise 31(a): the consensus c u c' is computed coordinatewise with x u x = x u * = * u x = x and x u (NOT x) = * (x in {0,1}), * u * = *; it exists iff the clash rule is used in exactly one coordinate; (b) the consensus of a k-cube and a k'-cube, if it exists, is a k''-cube with 1 <= k'' <= min(k, k') + 1.", "37"),
        O("method", "Algorithm E (exercise 31) finds the maximal subcubes of a union of given subcubes by repeated consensus of j-cubes for j = 0, 1, ..., without listing the points; answer 31(c) proves the invariant that every j-cube inside V lies in some current subcube.", "37"),
        O("history", "The consensus notion is due to Archie Blake's Ph.D. thesis (answer 31 references); Algorithm E is credited in the answers to Ann C. Ewing.", "56"),
    ],
    relations=[rel("requires", "boolean-normal-forms", "8")],
    msc=[("06E30", "relatedMatch"), ("68R05", "relatedMatch")]),
"horn-function": dict(
    label="Horn clauses and Horn functions", aliases=["Horn clause", "definite Horn clause", "definite Horn function", "core of a definite Horn function"],
    type="mathematical-object",
    summary="A Horn clause has at most one unnegated literal; a function is a conjunction of Horn clauses iff its set of true points is closed under bitwise AND; definite Horn functions have a least solution (the core), computable in linear time.",
    content=[
        O("definition", "A Horn clause is an OR of literals with at most one unbarred literal, so it reads u1 AND ... AND uk => v (or => false); parameterised Horn clauses underlie Prolog.", "11"),
        O("theorem", "Theorem H: f is a conjunction of Horn clauses iff f(x) = f(y) = 1 implies f(x AND y) = 1 (33).", "11"),
        O("definition", "Horn function: f satisfying (33); definite if moreover f(1..1) = 1, which for a conjunction of Horn clauses means every clause has exactly one unbarred literal. A definite Horn function has a least true vector, the bitwise AND of all solutions; its core is the set of variables true there, which are true whenever f is.", "12"),
        O("example", "Adjacency in the expression grammar (34): propositions Xx (X can end with x), xX (X can start with x) and xy (x can be followed by y), 7*11 + 11*7 + 11*11 = 275 of them, and the schematic clauses (35) expand to 24*11 + 3*11*11 + 13 = 640 definite Horn clauses whose core is the set of true propositions; -E is in it, so '(-' can occur, while '++' and '*-' cannot.", "12-13"),
        O("data", "Answer 46: Algorithm C puts 88 pairs xy in the core for this grammar.", "59"),
        C("data", "Executed: Algorithm C on the 640 clauses yields a core of 148 of the 275 propositions, 88 of them adjacency pairs, and these pairs (and the start/end propositions) coincide with those seen in 20,000 random derivations from each nonterminal of (34); a++b and a*-b are rejected by a parser of (34).", RB, "13"),
        O("cost", "Satisfiability of Horn clauses, definite or not, is decidable in O(N) steps for formulas of length N (a slight change to Algorithm C, exercise 48).", "11-14"),
        O("data", "Table 3 counts Horn functions: 2, 4, 14, 122, 4960, 2771104, 151947502948 for n = 0..6; Table 4 counts them up to permutation: 2, 4, 10, 38, 368, 29328, 216591692.", "33"),
        C("theorem", "Derived and checked: the true-point sets of Horn functions are the AND-closed families of points; a nonempty AND-closed family either contains 1..1 or stays AND-closed when 1..1 is added, so Horn(n) = 2 * M(n), M(n) the number of AND-closed families containing 1..1 (Moore families); Table 3's Horn row halved equals OEIS A102896 for n = 0..6, and the n <= 5 values were recomputed exhaustively.", "data/oeis_match-output.txt; " + TAB, "33"),
    ],
    relations=[rel("requires", "boolean-normal-forms", "11"), rel("requires", "theorem-7-1-1h", "11")],
    msc=[("03B05", "relatedMatch"), ("68R07", "relatedMatch"), ("06E30", "broadMatch")],
    oeis=[("A102896", "relatedMatch")]),
"krom-function": dict(
    label="Krom clauses and Krom functions (2CNF)", aliases=["Krom clause", "2CNF", "2SAT instance", "median set"],
    type="mathematical-object",
    summary="A Krom clause is an OR of exactly two literals; a function is a conjunction of Krom clauses iff its true points are closed under bitwise median, so median sets and 2SAT solution sets coincide.",
    content=[
        O("definition", "A Krom clause is an OR of exactly two literals (x OR x = x allowed); conjunctions of Krom clauses are the 2SAT problem, decidable in linear time.", "11"),
        O("theorem", "Theorem S (Schaefer 1978): f is a conjunction of Krom clauses iff f(x) = f(y) = f(z) = 1 implies f(<x1y1z1>, ..., <xnynzn>) = 1 (68). Hence median sets (sets of vectors closed under componentwise median) are exactly the solution sets of 2CNF formulas.", "26"),
        O("definition", "A median set is reduced if for each coordinate k it has two vectors that differ only in coordinate k; median labels are reduced median sets, and every reduced median set is the label set of a median graph (adjacency = all-but-one equality).", "26"),
        O("data", "Table 3 counts Krom functions: 2, 4, 16, 166, 4170, 224716, 24445368 for n = 0..6; Table 4 up to permutation: 2, 4, 12, 48, 308, 3028, 49490.", "33"),
        C("data", "Recomputed exhaustively from the median-closure test for n <= 5 (all 2^32 functions at n = 5): 224716 functions in 3028 permutation classes, as printed; for n <= 3 the median-closed sets coincide with the sets definable by conjunctions of clauses of at most two literals.", TAB, "33"),
    ],
    relations=[rel("requires", "theorem-7-1-1s", "26"), rel("specialises", "boolean-normal-forms", "11"), rel("applied-to", "two-sat", "11")],
    msc=[("68R07", "relatedMatch"), ("03B05", "relatedMatch"), ("06E30", "broadMatch")]),
"algorithm-7-1-1c": dict(
    label="Algorithm C (Core computation for definite Horn clauses)", aliases=["Horn core", "forward chaining", "unit propagation for definite Horn clauses"],
    type="algorithm",
    summary="Computes the core of a set of definite Horn clauses by counting the unasserted hypotheses of each clause and propagating newly true propositions from a stack through per-proposition lists of hypothesis occurrences.",
    content=[
        O("contract", "Input: propositions P and clauses u1 AND ... AND uk => v with k >= 0 (36). Output: the set Q of propositions true whenever all clauses are true (the core).", "13"),
        O("method", "Fields: CONCLUSION(c), COUNT(c) (hypotheses not yet asserted), TRUTH(p), LAST(p) (last hypothesis record naming p), CLAUSE(h), PREV(h) (previous hypothesis naming the same proposition); a stack of propositions known true but not yet asserted. Initialise: facts (k = 0) go true onto the stack; every hypothesis gets a record linked into its proposition's list. Then pop p and walk p's hypothesis list, decrementing COUNT of each clause; a clause reaching 0 makes its conclusion true and stacked if it was not already.", "13-14"),
        O("cost", "O(N + n) for clauses of total length N on n propositions, with no searching for progress.", "13"),
        O("theorem", "Algorithm 2.2.3T (topological sorting) is the special case in which every proposition is the conclusion of exactly one clause; the order in which C brings propositions into the core is a topological sort (exercise 47; answer 47 on p.59).", "14"),
        O("history", "Dowling and Gallier, J. Logic Programming 1 (1984), discuss Horn satisfiability further; exercise 48 adapts C to non-definite Horn clauses.", "14"),
        C("example", "Readback: implemented literally from steps C1-C6; on the grammar clauses (35) it reproduces answer 46's 88 adjacency pairs and the text's -E true, ++ and *- false.", RB, "14"),
    ],
    relations=[rel("solves", "horn-function", "13"), rel("requires", "horn-function", "12")],
    msc=[("68R07", "relatedMatch"), ("68W40", "relatedMatch"), ("03B05", "relatedMatch")]),
"theorem-7-1-1h": dict(
    label="Theorem H (Horn functions are the AND-closed functions)", aliases=["Horn's theorem"],
    type="theorem",
    summary="A Boolean function is a conjunction of Horn clauses iff its set of true points is closed under bitwise AND.",
    content=[
        O("theorem", "f is expressible as a conjunction of Horn clauses iff f(x) = f(y) = 1 implies f(x AND y) = 1 for all bit vectors x, y (33).", "11"),
        O("proof", "Necessity: if a Horn clause (x0 OR NOT x1 OR ... OR NOT xk) holds at x and y it holds at x AND y, by distributing; sufficiency: under (33) every prime clause of f is a Horn clause (exercise 44). Source: Alfred Horn, J. Symbolic Logic 16 (1951), Lemma 7.", "11"),
        C("data", "Checked: for n <= 3 the AND-closed sets equal the sets definable by conjunctions of Horn clauses (exhaustive), and AND-closure counts reproduce Table 3's Horn row for n <= 5.", "data/tables_small-output.txt", "11"),
    ],
    relations=[rel("proves", "horn-function", "11")],
    msc=[("03B05", "relatedMatch"), ("06E30", "broadMatch")]),
"theorem-7-1-1k": dict(
    label="Theorem K (2SAT via strong components)", aliases=["Krom's theorem"],
    type="theorem",
    summary="A CNF with two literals per clause is satisfiable iff no strong component of its implication digraph contains a variable and its complement.",
    content=[
        O("theorem", "A conjunctive normal form with two literals per clause is satisfiable iff no strong component of the digraph with arcs NOT u -> v and NOT v -> u for each clause u OR v contains both x and NOT x.", "16"),
        O("proof", "Paths x -> NOT x -> x force a contradiction. Otherwise use the antisymmetry u -> v iff NOT v -> NOT u: the complement of a source component is a sink component; set the sink's literals to 1 and the source's to 0, delete both and repeat; the values satisfy u <= v along every arc. Source: Melven Krom (1967), Corollary 2.2.", "16"),
        O("method", "Tarjan's linear-time strong-component algorithm reports sink components first, so giving value 1 to each literal whose component is found before its complement's yields a solution (exercise 54 checks the condition as each component appears).", "16"),
        O("example", "Seven comedians at five hotels over three days (37): 16 conflict constraints (38), the Krom clauses (39) and implications (40)-(41) contain the cycle (42) through u and NOT u, so the full schedule is impossible; dropping v removes 5 constraints and leaves 22 implications with the digraph of Fig. 6 (six strong components) and the solution tuwxyz = 110000.", "14-16"),
        C("example", "Executed from the schedule (37) itself: 16 clauses, unsatisfiable (strong components and brute force); without v, 22 implications, 6 strong components, Tarjan-order assignment 110000; removing any one comedian other than w restores satisfiability.", RB, "15"),
    ],
    relations=[rel("solves", "two-sat", "16"), rel("requires", "implication-digraph", "16"), rel("requires", "strong-component", "16")],
    msc=[("68R07", "relatedMatch"), ("05C20", "relatedMatch")]),
"self-dual-boolean-function": dict(
    label="Self-dual Boolean functions", aliases=["self-dual function", "dual of a Boolean function"],
    type="mathematical-object",
    summary="Functions with f(NOT x1, ..., NOT xn) = NOT f(x1, ..., xn); a monotone formula is self-dual iff AND and OR can be exchanged in it, and every monotone self-dual function is a composition of medians.",
    content=[
        O("definition", "f is self-dual when f(NOT x1, ..., NOT xn) = NOT f(x1, ..., xn) (46); by De Morgan a monotone formula is self-dual iff exchanging AND and OR leaves its value unchanged.", "17"),
        O("theorem", "The median <xyz> is the simplest nontrivial monotone self-dual function: among the binary operations of Table 1 only the two projections are both monotone and self-dual; any median-only expression without constants is monotone and self-dual.", "17"),
        O("formula", "A self-dual function is 1 in exactly half of the 2^n cases; the last half of its truth table is the first half complemented and reversed (p.25), so there are 2^(2^(n-1)) of them (Table 3: 0, 2, 4, 16, 256, 65536, 4294967296).", "18"),
        O("data", "Monotone self-dual functions (Table 3 'both'): 0, 1, 2, 4, 12, 81, 2646 for n = 0..6; up to permutation (Table 4 'both'): 0, 1, 1, 2, 3, 7, 30.", "33"),
        C("data", "Recomputed: self-dual counts and their permutation and complementation classes (Tables 4, 5: 1088 and 83 at n = 5; 6385408 and 109950 at n = 6) by Burnside's lemma with parity union-find; the monotone self-dual 2646 at n = 6 by counting monotone 5-variable f0 with f0 <= dual(f0).", "data/burnside-output.txt", "33"),
    ],
    relations=[rel("requires", "monotone-boolean-function", "17")],
    msc=[("06E30", "broadMatch")],
    oeis=[("A008840", "relatedMatch")]),
"theorem-7-1-1p": dict(
    label="Theorem P (Post: monotone self-dual functions are median compositions)", aliases=["Post's median theorem"],
    type="theorem",
    summary="Every monotone self-dual Boolean function can be written using the median operation alone; the proof builds it by nesting medians over the prime implicants.",
    content=[
        O("theorem", "Every monotone self-dual f(x1..xn) can be expressed entirely with <xyz> (Emil Post, thesis 1920; Annals of Math. Studies 5 (1941)).", "17"),
        O("formula", "(47): <x1 y <x2 y ... y <x(s-1) y xs>...>> = ((x1 OR ... OR xs) AND y) OR (x1 AND ... AND xs), by induction on s; (65) the same nest is the median of 2s-1 values of which s-1 equal y.", "18"),
        O("construction", "With prime implicants t1..tm (Corollary Q; any two share a variable, else self-duality fails), set g0 = x1 and gj = h(variables of tj; g(j-1)) with h the nest of (47) (48); then f <= gm and both are self-dual, so f = gm.", "18"),
        O("example", "For the median of five, <vwxyz>, the ten prime implicants give g10 with 2,046 median-of-3 operations, while (49) <vwxyz> = <v <xyz> <wx <wyz>>> needs four (Miiller and Winder 1962).", "18"),
        C("example", "Executed: the nested construction equals <vwxyz> on all 32 inputs and, as a formula, has 2046 = 2^11 - 2 median nodes (each step costs 2 + 2*size of the previous one); (49), (47) for s <= 6 and (65) checked exhaustively.", RB, "18"),
    ],
    relations=[rel("proves", "self-dual-boolean-function", "17"), rel("requires", "corollary-7-1-1q", "18"), rel("requires", "median-algebra", "17")],
    msc=[("06E30", "broadMatch"), ("08A40", "relatedMatch")]),
"theorem-7-1-1q": dict(
    label="Theorem Q (shortest DNF of a monotone function)", aliases=["Quine's theorem"],
    type="theorem",
    summary="The shortest disjunctive normal form of a monotone Boolean function is its disjunctive prime form.",
    content=[
        O("theorem", "For monotone f the shortest DNF is the OR of all its prime implicants.", "9"),
        O("proof", "A prime implicant of a monotone f has no complemented literal (dropping it would leave an implicant); setting exactly its variables to 1 makes f true while every other prime implicant is false, so each prime implicant occurs in every shortest DNF. Quine, Bol. Soc. Mat. Mexicana 10 (1953).", "9"),
        O("definition", "Monotone (positive): f(x) <= f(y) whenever x <= y bitwise; equivalently f is constant or expressible with AND and OR alone (exercise 21).", "9"),
    ],
    relations=[rel("requires", "monotone-boolean-function", "9"), rel("requires", "boolean-normal-forms", "9")],
    msc=[("06E30", "broadMatch")]),
"corollary-7-1-1q": dict(
    label="Corollary Q (recognising a monotone prime form)", aliases=[],
    type="theorem",
    summary="A DNF is the disjunctive prime form of a monotone function iff it has no complemented literals and no implicant contains another.",
    content=[O("theorem", "A DNF is the disjunctive prime form of a monotone function iff it uses no complemented literal and none of its implicants is contained in another.", "9")],
    relations=[rel("requires", "theorem-7-1-1q", "9")],
    msc=[("06E30", "broadMatch")]),
"median-algebra": dict(
    label="Median algebras and the median operation", aliases=["median", "majority function", "<xyz>", "zero-one principle for medians", "interval [u..v]", "ideal of a median algebra"],
    type="mathematical-object",
    summary="The ternary median <xyz> = (x AND y) OR (y AND z) OR (x AND z); a median algebra is any set with a ternary operation obeying the majority, commutative and associative laws, and then every identity true for bits is true in all median algebras.",
    content=[
        O("definition", "<xyz> = (x AND y) OR (y AND z) OR (x AND z) = (x OR y) AND (y OR z) AND (x OR z) (43); for ordered values with AND = min and OR = max it is the middle value (44); x AND y = <x0y> and x OR y = <x1y> (45).", "16-17"),
        O("definition", "A median algebra is a set with a ternary operation satisfying <xxy> = x (50), full commutativity (51) and <xw<ywz>> = <<xwy>wz> (52). These imply the distributive laws <<xyz>uv> = <x<yuv><zuv>> (53) and <<xyz>uv> = <<xuv><yuv><zuv>> (54) (exercises 75, 76), of which (52) is a special case; (55) <<xyz>yz> = <xyz>.", "19"),
        O("definition", "An ideal C satisfies <xyz> in C for x, y in C and any z (56); the interval [u..v] is {<xuv> : x in M} (57).", "19"),
        O("theorem", "Zero-one principle: every median algebra is represented by labels (bit vectors with componentwise median), so an identity in <xyz> follows from (50)-(52) iff it holds for bits; e.g. <xw<ywz>> = <<xwy>wz> = <xwywz> (64), a median of five.", "22"),
        O("formula", "If u-v is an edge, x -> <xuv> is a homomorphism onto the two-element interval, f(<xyz>) = <f(x)f(y)f(z)> by (54) (62); projecting on every edge gives the labels.", "21"),
        C("data", "Checked on bits exhaustively: (50)-(55), (64), (65) for s <= 6 and (67) for m = 2, 3.", RB, "19"),
    ],
    relations=[rel("requires", "lemma-7-1-1m", "19")],
    msc=[("08A62", "relatedMatch"), ("06E30", "relatedMatch")]),
"lemma-7-1-1m": dict(
    label="Lemma M (intervals of a median algebra)", aliases=[],
    type="theorem",
    summary="Every interval [u..v] of a median algebra is an ideal, and x lies in [u..v] iff x = <uxv>.",
    content=[
        O("theorem", "Every interval [u..v] is an ideal, and x in [u..v] iff x = <uxv>.", "19"),
        O("proof", "<<xuv><yuv>z> = <<xyz>uv> by (51) and (53); and <xuv> = <u<xuv>v> by (51) and (55).", "19"),
        O("formula", "Consequences (58)-(60): [u..u] = {u}; x in [u..v] implies [u..x] contained in [u..v]; and x in [u..v] implies [u..z] meet [v..z] contained in [x..z] for every z (exercise 72).", "19"),
    ],
    relations=[rel("requires", "median-algebra", "19")],
    msc=[("08A62", "relatedMatch")]),
"median-graph": dict(
    label="Median graphs", aliases=["median labels", "partial cube", "hypercube retract", "convex set in a median graph"],
    type="mathematical-object",
    summary="Graphs in which any three vertices have exactly one vertex on shortest paths between each pair; they are exactly the graphs of finite median algebras, their vertices carry unique bit-vector labels (Hamming distance = graph distance), and they are the retracts of hypercubes.",
    content=[
        O("definition", "From a median algebra: u - v iff u != v and <xuv> is u or v for all x (61), i.e. [u..v] = {u, v}. From a graph: [u..v] is the set of points on shortest u-v paths; a finite graph is a median graph if [x..y], [x..z], [y..z] meet in exactly one vertex, taken as <xyz> (exercise 75 shows the axioms hold).", "20-21"),
        O("example", "Free trees, n1 x ... x nm hyperrectangles and Cartesian products of median graphs are median graphs; Fig. 7 shows three intervals in the 4x4x4 cube with x = (0,2,1), y = (3,3,3), z = (2,0,0) meeting only in <xyz> = (2,2,1).", "20-21"),
        O("construction", "Labels: project each vertex onto every edge interval and write 0 or 1 according to the nearer end, normalised so a chosen vertex is 0..0; identical columns are merged. In the eight-vertex tree of (63) (edges ac, bc, cd, de, ef, eg, dh) l(b) = 1100000 and the bitwise median of l(b), l(g), l(h) is l(d); adding edge g-h makes columns eg and dh equivalent and gh equivalent to de, giving six-bit labels.", "21-22"),
        O("theorem", "Edges u-x and v-y of a 4-cycle u-x-v-y-u give the same label coordinate; two edges give equivalent projections iff a chain of such 4-cycle equivalences joins them (exercise 77). The label length is the number of classes, labels are unique once the zero vertex is fixed, the weight of l(v) is the distance from that vertex, and graph distance is Hamming distance.", "23-25"),
        O("theorem", "Every set of t-bit median labels is a retract of the t-cube (Theorem F) and every hypercube retract is a median graph (exercise 94); retracts are isometric subgraphs (exercise 93; Hell 1974). A median graph on n vertices has O(n log n) edges (exercise 79).", "24-28"),
        C("example", "Recomputed: the labels of (63), the hull and median examples, Fig. 7's median and the interval/shortest-path equivalence on the 4x4x4 cube.", RB, "20"),
    ],
    relations=[rel("requires", "median-algebra", "20"), rel("requires", "theorem-7-1-1g", "20")],
    msc=[("05C75", "relatedMatch"), ("05C12", "relatedMatch"), ("08A62", "relatedMatch")]),
"theorem-7-1-1g": dict(
    label="Theorem G (median algebras are connected median graphs)", aliases=[],
    type="theorem",
    summary="The graph (61) of a finite median algebra is connected, and x is in [u..v] iff x lies on a shortest path from u to v.",
    content=[
        O("theorem", "If M is a finite median algebra, the graph defined by (61) is connected, and x in [u..v] iff x lies on a shortest u-v path.", "20"),
        O("proof", "Take a disconnected pair u, v with smallest interval; any x in [u..v] other than u, v gives strictly smaller intervals [u..x], [x..v] by (59), whose pairs are connected, a contradiction. The path characterisation is exercise 73.", "20"),
        O("theorem", "<xyz> lies in [x..y], [x..z] and [y..z] by (55), and exercise 74 shows it is the only point common to all three.", "20"),
    ],
    relations=[rel("requires", "lemma-7-1-1m", "20"), rel("proves", "median-graph", "20")],
    msc=[("05C12", "relatedMatch"), ("08A62", "relatedMatch")]),
"theorem-7-1-1c": dict(
    label="Theorem C (convex hulls in a median graph)", aliases=[],
    type="theorem",
    summary="The convex hull of v1..vm in a median graph is the set of all medians <v1 x v2 x ... x vm>, and x is in it iff x equals that median, which is also the point of the hull closest to x.",
    content=[
        O("definition", "C is convex if [u..v] is contained in C for u, v in C (the geometric name for an ideal); the convex hull is the smallest convex set containing given vertices; [u..v] is the hull of {u, v}.", "22"),
        O("theorem", "The convex hull of {v1..vm} is {<v1 x v2 x ... x vm> : x in M} (66), and x is in it iff x = <v1 x v2 x ... x vm>.", "22"),
        O("proof", "By the zero-one principle, <x <v1 y ... y vm> <v1 z ... z vm>> = <v1 <xyz> v2 <xyz> ... <xyz> vm> (67), so the set is convex; with x = y the median is the point of the hull closest to x and lies in [x..z] for every z of the hull.", "22"),
        C("data", "(67) checked on bits for m = 2, 3.", RB, "22"),
    ],
    relations=[rel("requires", "median-graph", "22")],
    msc=[("05C12", "relatedMatch")]),
"corollary-7-1-1c": dict(
    label="Corollary C (convex hulls from labels)", aliases=[],
    type="theorem",
    summary="In label coordinates the convex hull of v1..vm is the set of vertices that agree with the vj in every coordinate where all vj agree.",
    content=[
        O("theorem", "If l(vj) = vj1...vjt, the hull of {v1..vm} is the set of x whose label has xj = cj wherever v1j = ... = vmj = cj.", "23"),
        O("example", "In the tree of (63) the hull of {c, g, h} is {c, d, e, g, h}, the vertices matching the label pattern of the coordinates on which c, g, h agree.", "23"),
        C("example", "Checked: the label pattern and the closure under shortest paths both give {c, d, e, g, h}.", RB, "23"),
    ],
    relations=[rel("specialises", "theorem-7-1-1c", "23")],
    msc=[("05C12", "relatedMatch")]),
"algorithm-7-1-1h": dict(
    label="Algorithm H (Median labels)", aliases=["Jha-Slutzki labelling", "Hagauer-Imrich-Klavzar median graph recognition core"],
    type="algorithm",
    summary="Computes the 4-cycle equivalence classes of edges and the bit labels of all vertices of a median graph from a source vertex, by a recursive subroutine that peels off, for each edge r-s, the boundary of the s side with a breadth-first search and a union-find on edges.",
    content=[
        O("contract", "Input: a median graph G and source a. Output: the edge classes induced by 4-cycles and labels l(v) of t bits (t = number of classes) with l(a) = 0..0.", "23"),
        O("method", "H1: order vertices by distance from a; each neighbour is early (closer to a) or late; early neighbours first in every adjacency list; each edge in its own class (union-find). H2: call Subroutine I on a, which records a master list of edges rj - sj, one per vertex other than a. H3: number the classes 1..t, set l(a) = 0..0 and for j = 1..n-1 let l(sj) be l(rj) with bit k set, k the class of rj - sj.", "23"),
        O("method", "Subroutine I(r): for each remaining neighbour s of r, record r - s, then breadth-first search from s over vertices of rank 1 (marked with s): for each such v its unique early neighbour u not marked s is its mate; merge u - v with r - s and delete that edge; an early neighbour u of v of rank 1 makes u - v equivalent to MATE(u) - MATE(v); a late neighbour u is marked rank 2 and joins the search with rank 1 unless it has only one early neighbour or its other early neighbour w is marked s with rank 2. Then recurse on s, whose side is now cut off.", "24"),
        O("cost", "Each vertex is met at most lg n times in step I4 (exercise 78) and a median graph has O(n log n) edges (exercise 79), so the running time is O(n (log n)^2) apart from setting bits in H3.", "24"),
        O("example", "Table 2: run from a = w on the 12 monotone self-dual functions of w, x, y, z, it lists 11 edges and 7-bit labels; the labels are bits 2-8 of each function's truth table, and the degree of a vertex is its number of prime implicants (exercises 70, 84).", "24-25"),
        O("history", "P. K. Jha and G. Slutzki, Ars Combin. 34 (1992); improved by J. Hagauer, W. Imrich and S. Klavzar, Theor. Comp. Sci. 215 (1999).", "23"),
        C("example", "Readback: implemented step by step as printed (including I8's second-early-neighbour rule); on the tree (63), the tree plus g-h, the 4x4x4 cube, a 3x5 grid, Table 2's graph and 60 random reduced median sets from random 2CNFs, its labels equal the projection labels up to column order and label weight equals distance in every case; on Table 2's graph it reproduces the printed labels up to column order.", RB, "24"),
    ],
    relations=[rel("solves", "median-graph", "23"), rel("requires", "union-find", "23")],
    msc=[("05C85", "relatedMatch"), ("05C75", "relatedMatch")]),
"theorem-7-1-1s": dict(
    label="Theorem S (Schaefer: 2CNF functions are median-closed)", aliases=["Schaefer's characterisation of 2SAT"],
    type="theorem",
    summary="A Boolean function is a conjunction of Krom clauses iff its true points are closed under componentwise median.",
    content=[
        O("theorem", "f is a conjunction of Krom clauses iff f(x) = f(y) = f(z) = 1 implies f(<x1y1z1>, ..., <xnynzn>) = 1 (68).", "26"),
        O("proof", "Necessity by checking a clause x1 OR x2 at sorted x1 <= y1 <= z1; sufficiency: a prime clause u1 OR ... OR uk with k >= 3 has witnesses x(j) true for f with only uj true, and the median of three of them falsifies the clause. Schaefer, STOC 10 (1978), Lemma 3.1B.", "26"),
        C("data", "Checked: median-closed sets equal 2-clause-definable sets for n <= 3 and the median-closure counts reproduce Table 3's Krom row for n <= 5.", "data/tables_small-output.txt; data/boolcount-n5-output.txt", "26"),
    ],
    relations=[rel("proves", "krom-function", "26"), rel("requires", "median-algebra", "26")],
    msc=[("68R07", "relatedMatch"), ("06E30", "broadMatch")]),
"theorem-7-1-1f": dict(
    label="Theorem F (median labels are retracts by comparator-inverter networks)", aliases=["CI-net", "comparator-inverter network", "Feder's retraction"],
    type="theorem",
    summary="For every set X of t-bit median labels there is a network of comparators and inverters on t lines that maps every t-bit input into X and fixes each element of X; it is built by enforcing the order relations between columns in a fixed topological sequence.",
    content=[
        O("definition", "A comparator sends (x, y) to (x AND y, x OR y) on its upper and lower lines; an inverter complements one line. Every module changes exactly one output bit when one input bit changes, so a CI-net computes a homomorphism of the t-cube; the example network (69) maps 0010 to 0111 and acts on all 16 inputs as listed in (70).", "26-27"),
        O("theorem", "Every set X of t-bit median labels is realised by a CI-net computing f with f(x) in X for all x and f(x) = x for x in X (Feder, Memoirs AMS 555 (1995), Lemma 3.37; Wiedemann, thesis 1986).", "27"),
        O("construction", "For columns i < j at least three of 00, 01, 10, 11 occur; a missing 00, 01, 10 or 11 gives the relation NOT j -> i, j -> i, i -> j or i -> NOT j (with contrapositives). The relations on the 2t literals are acyclic, so sort them topologically into u1..u2t with u(2t+1-j) = NOT uj (72); then for d = 2t-2 down to 1 and k = 1..t - ceil(d/2), if uk <= u(k+d) relates columns i < j, append to lines i, j a comparator, wrapped in inverters on each line whose literal is complemented (73). Exercise 89 shows each cluster keeps earlier relations and enforces a new one; by Theorem S the output lies in X.", "27-28"),
        O("example", "Table 2's labels give the relations (71) (none between columns 3 and 5) and the sort (72); the first clusters enforce 1 -> 7, 1 -> NOT 4, 1 -> NOT 2 and 4 -> 7, giving network (74).", "27-28"),
        O("theorem", "A retraction of G onto X is a homomorphism onto X fixing X (Hell 1974); Theorem F makes every set of t-dimensional median labels a retract of the t-cube.", "28"),
        C("example", "Readback: from Table 2's 12 labels the construction yields 36 literal relations (pairs as in (71)), accepts (72) as an antisymmetric topological sort, emits 18 comparator clusters beginning as printed, and the network maps all 128 inputs onto exactly the 12 labels, fixing each; (69) reproduces all 16 values of (70).", RB, "28"),
    ],
    relations=[rel("requires", "median-graph", "27"), rel("requires", "theorem-7-1-1s", "28")],
    msc=[("68Q06", "relatedMatch"), ("05C60", "relatedMatch"), ("94C11", "relatedMatch")]),
"corollary-7-1-1f": dict(
    label="Corollary F (comparators suffice for AND/OR-closed labels)", aliases=[],
    type="theorem",
    summary="If the median labels are closed under bitwise AND and OR, then after permuting coordinates a network of comparators alone realises the retraction.",
    content=[
        O("theorem", "If X is closed under bitwise AND and OR, there is a permutation of coordinates under which a comparator-only network represents X.", "28"),
        O("proof", "The AND of all labels is 0..0 and the OR 1..1, so only relations i -> j occur; renumbering columns topologically makes every relation i -> j with i < j, and the construction then never inverts.", "28"),
    ],
    relations=[rel("specialises", "theorem-7-1-1f", "28")],
    msc=[("68Q06", "relatedMatch")]),
"threshold-function": dict(
    label="Threshold functions", aliases=["linearly separable Boolean function", "majority function with weights", "pure majority function", "Chow parameters", "positive threshold function"],
    type="mathematical-object",
    summary="Functions [w1x1 + ... + wnxn >= t] with integer weights; with nonnegative weights they are majorities of a multiset of variables and constants, every one is determined by its Chow parameters, and they are counted for n <= 6 in Table 3.",
    content=[
        O("definition", "f(x) = [w1x1 + ... + wnxn >= t] with integer weights and threshold (75); AND, OR, the medians of odd multisets (76)-(78), NOT x = [-x >= 0] (79) and lexicographic comparison [(x1...xn)_2 >= (t1...tn)_2] with weights 2^(n-1)..1 (80) are examples; knapsack feasibility and McCulloch-Pitts neurons are others.", "29"),
        O("method", "A negative weight wj is removed by replacing xj with NOT xj, wj with -wj and t with t + |wj|, giving a positive threshold function.", "29"),
        O("formula", "<0^a 1^b x1^w1 ... xn^wn> = [b + w.x >= b + t] (81) with a = max(0, 2t - 1 - w), b = max(0, w + 1 - 2t), w = w1 + ... + wn (82); one of a, b is 0, and the left side is a median of 2T - 1 values with T = b + t = max(t, w + 1 - t) (84); constants cancel in pairs (85).", "29-30"),
        O("theorem", "Every positive threshold function of n variables is the pure majority g(x0, x1..xn) = <x0^(a+b) x1^w1 ... xn^wn> (86) with x0 set to 0 or 1, so threshold functions of n variables come from the median-of-odd functions of n + 1 variables; the 12 monotone self-dual functions of Table 2 give all 20 positive threshold functions of three variables (87), and the self-dual majorities of answer 84 give all 150 of four variables.", "30"),
        O("example", "Equivalent weights: <x1^2 x2^3 x3^5 x4^7 x5^11 x6^13> = <x1 x2^2 x3^2 x4^3 x5^4 x6^5> (88); the 20-bit lexicographic test against (01100100100001111110)_2 is <1^225028 x1^524288 x2^262144 ... x20> and also the much smaller (89); exercise 103 finds minimum weights by linear programming.", "30"),
        C("data", "Executed: (81)-(82) on 300 random positive cases; b = 2^20 - 2t = 225028 for the 20-bit example; (89) equals the lexicographic test on all 2^20 inputs (x20 has weight 0, a median of 2173 values); (88) on 64 inputs; 20 and 150 positive threshold functions of 3 and 4 variables by LP.", RB, "30"),
        O("data", "Table 3: 2, 4, 14, 104, 1882, 94572, 15028134 threshold functions for n = 0..6; Table 4 (permutation classes) 2, 4, 10, 34, 178, 1720, 590440; Table 5 (complementation/permutation classes) 1, 2, 3, 6, 15, 63, 567.", "33"),
        C("data", "Recomputed for n <= 5: every threshold function is unate, so complementing its decreasing variables makes it positive; 3287 of the 7581 monotone 5-variable functions pass an LP feasibility test with margin 1 and their variable complementations give 94572 functions in 1720 and 63 classes, as printed; enumerating integer weights |wj| <= 5 reaches the same set while |wj| <= 4 reaches only 62572.", "data/boolcount-n5-output.txt; tools/threshold5.py", "33"),
        C("data", "Independent extension: the least B such that every threshold function of n variables has integer weights with max |wj| <= B is 1, 1, 2, 3, 5 for n = 1..5; at n = 5 exactly 32000 functions need 5, for example [5x1 + 3x2 + 2x3 + 2x4 + x5 >= 9].", "data/min_weights-output.txt (tools/min_weights.py)", "30"),
        O("data", "Answer 123: self-dual regular functions number 319,124 for n = 9 (Muroga, Tsuboi and Baugh 1967) and 1,214,554,343 for n = 10; for n < 9 all are threshold functions, with 135 classes for n = 7 and 2470 for n = 8; the threshold test can be restricted to the majorization-minimal true vectors.", "75"),
    ],
    relations=[rel("requires", "theorem-7-1-1t", "31"), rel("requires", "median-algebra", "29"), rel("specialises", "monotone-boolean-function", "29", standing="provisional", ev="positive threshold functions are monotone (pf0b p.29); the relation holds for the positive ones only")],
    msc=[("06E30", "broadMatch"), ("94C11", "relatedMatch"), ("92B20", "relatedMatch"), ("90C05", "relatedMatch")],
    oeis=[("A000609", "relatedMatch")]),
"theorem-7-1-1t": dict(
    label="Theorem T (Chow: threshold functions are determined by N and Sigma)", aliases=["Chow's theorem", "Chow parameters"],
    type="theorem",
    summary="If f is a threshold function and g has the same number of true points and the same vector sum of true points, then g = f.",
    content=[
        O("definition", "N(f) is the number of x with f(x) = 1 and Sigma(f) their vector sum; for x1 OR x2, N = 3 and Sigma = (2, 2) (C. K. Chow, FOCS 2 (1961)).", "30"),
        O("theorem", "If N(f) = N(g), Sigma(f) = Sigma(g) and f is a threshold function, then f = g.", "31"),
        O("proof", "The k points where f = 1, g = 0 and the k where f = 0, g = 1 have equal sums; with f = [w.x >= t], w applied to the first sum is at least kt and to the second less than kt, so k = 0.", "31"),
        C("data", "Checked exhaustively: every threshold function of 3 and of 4 variables has Chow parameters shared by no other function.", RB, "31"),
    ],
    relations=[rel("proves", "threshold-function", "31")],
    msc=[("06E30", "broadMatch")]),
"symmetric-boolean-function": dict(
    label="Symmetric Boolean functions", aliases=["S_{k1,...,kr}", "sideways-sum functions", "Sasaki's parity formula"],
    type="mathematical-object",
    summary="Functions of the sideways sum nu x alone, written S_{k1,...,kr}; they are threshold functions of threshold functions, with two-level majority formulas (Minnick) and Sasaki's median formula for parity.",
    content=[
        O("definition", "f is symmetric iff invariant under all permutations of its arguments, i.e. a function of nu x = x1 + ... + xn; S_{k1,...,kr} is true iff nu x is one of the kj; e.g. S_{1,3,5}(v..z) is parity, S_{3,4,5}(v..z) = <vwxyz>, S_{4,5} = <00vwxyz>; S_k = S_{>=k} AND NOT S_{>=k+1}, and S_{>=k} = [x1 + ... + xn >= k] is a threshold function. There are 2^(n+1) symmetric functions (Table 3: 2, 4, 8, ..., 128).", "31-33"),
        O("formula", "Two levels of thresholds: S_{2,3,6,8,9}(x1..x12) = [nu x >= 2 + 4[nu x >= 4] + 2[nu x >= 7] + 5[nu x >= 10]] = a majority of 25 inputs (91), whose count of 1s for nu x = 0..12 is 11, 12, 13, 14, 11, 12, 13, 12, 13, 14, 10, 11, 12; the scheme is general (Minnick 1961) and more levels need fewer thresholds (exercise 113).", "31"),
        O("formula", "Sasaki (via Muroga): x0 XOR x1 XOR ... XOR x2m = <NOT x0 s1 s2 ... s2m> with sj = <x0 xj ... x(j+m-1) NOT x(j+m) ... NOT x(j+2m-1)>, indices of x beyond 2m wrapping to 1 (92); (93) and (94) are m = 1, 2.", "31-32"),
        C("data", "Executed: (91) for all 13 weights with the printed counts; (92) for m = 1..4 on all inputs.", RB, "31"),
    ],
    relations=[rel("requires", "threshold-function", "31"), rel("requires", "sideways-addition", "31")],
    msc=[("06E30", "broadMatch"), ("94C11", "relatedMatch")]),
"boolean-function-classification": dict(
    label="Counting Boolean functions by class (Tables 3-5)", aliases=["NPN equivalence", "NP equivalence", "canalizing function", "forcing function", "Boolean function equivalence classes"],
    type="mathematical-object",
    summary="Counts of arbitrary, self-dual, monotone, monotone self-dual, Horn, Krom, threshold, symmetric and canalizing functions of n <= 6 variables, as functions, up to permutation of variables, and up to complementation and permutation; all printed values are reproducible exactly from the definitions.",
    content=[
        O("definition", "Canalizing (forcing) functions: n = 0, or some variable xj whose value 0 or whose value 1 makes f constant; introduced by Stuart Kauffman (1972, 1974), important in chemistry and biology (exercises 125-129).", "32"),
        O("data", "Table 3 counts functions of n = 0..6 variables by class, Table 4 classes under permutation of variables, Table 5 classes under permutation, complementation of variables and complementation of the function; under the last, the 256 functions of three variables fall into 14 classes, listed with representatives and class sizes in (95).", "32-33"),
        C("data", "Recomputed: every printed value of Tables 3-5 for n <= 5 and (95)'s class sizes, from the definitions (exhaustively over all 2^32 functions at n = 5); for n = 6 every arbitrary, self-dual and canalizing entry of Tables 3-5 (Burnside's lemma over conjugacy classes, with canalizing functions by inclusion-exclusion over the 2n constant-cofactor events and a parity union-find), Table 3's monotone and both entries, and Table 5's both entry. No disagreement.", TAB + "; data/table5_both-output.txt", "33"),
        C("data", "The row 'both' means different things in different tables: in Tables 3 and 4 it counts monotone self-dual functions (2646 and 30 at n = 6, OEIS A008840 for Table 4), but in Table 5 it counts self-dual threshold functions (21 classes at n = 6, OEIS A001532, which continues with answer 123's 135 and 2470). The two readings agree for n <= 5 and split at n = 6, where 1684 of the 2646 monotone self-dual functions are threshold, in 21 classes. Answer 123 supports the Table 5 reading.", "data/table5_both-output.txt; data/oeis_match-output.txt", "33"),
        C("formula", "Horn(n) = 2 M(n), M the number of Moore families (OEIS A102896), and the Table 3 and Table 5 arbitrary rows equal OEIS A000609 (threshold) and A000370 (NPN classes) terms.", "data/oeis_match-output.txt", "33"),
        C("limitation", "Not recomputed here: the n = 6 entries for Horn, Krom and threshold functions in Tables 3 and 4, monotone in Table 4, threshold in Table 5 (the threshold and Horn n = 6 values match OEIS terms only).", "LOG.md", "33"),
    ],
    relations=[rel("requires", "self-dual-boolean-function", "33"), rel("requires", "horn-function", "33"), rel("requires", "krom-function", "33"),
               rel("requires", "threshold-function", "33"), rel("requires", "symmetric-boolean-function", "33"), rel("requires", "monotone-boolean-function", "33")],
    msc=[("06E30", "broadMatch"), ("05A15", "relatedMatch"), ("05E18", "relatedMatch")],
    oeis=[("A000370", "relatedMatch"), ("A001532", "relatedMatch"), ("A008840", "relatedMatch")]),
"algorithm-7-1-1e": dict(
    label="Algorithm E (Find maximal subcubes)", aliases=["iterated consensus"],
    type="algorithm",
    summary="Given subcubes whose union is V, outputs the maximal subcubes of V (the prime implicants of the function true on V) by taking consensuses of j-cubes for increasing j, never listing V's points.",
    content=[
        O("contract", "Input: a family C of subcubes of the n-cube. Output: the maximal subcubes of V, the union of C, without computing V (exercise 31).", "37"),
        O("method", "Steps E1-E4: discard subcubes contained in others; at stage j every j-cube inside V lies in a member of C and C has no smaller cubes; output the j-cubes that cannot combine further, add consensuses of j-cubes with the family, delete the j-cubes and advance j (exercise 31(c) asks why it works; answer 31 proves the invariant and the output property).", "37-56"),
        O("history", "Credited in the answer to Ann C. Ewing; consensus goes back to Archie Blake's thesis.", "56"),
    ],
    relations=[rel("solves", "subcube", "37"), rel("requires", "prime-implicant", "37")],
    msc=[("06E30", "relatedMatch"), ("68W40", "relatedMatch")]),
}

UPDATES = {  # existing records: append pf0b items and pf0b:7.1.1 to defined_in
    "prime-implicant": [
        O("definition", "Origin of the notion in Section 7.1.1: an implicant from which no literal can be removed (Quine 1952); geometrically a maximal subcube inside f's true points; the disjunctive prime form is the OR of all of them, and for monotone f it is the unique shortest DNF (Theorem Q).", "8-9"),
        O("method", "Answer 30 (Algorithm P, after Morreale 1967-68) lists all prime implicants from the m true points by j-buddy scans on sorted lists, in time about mn plus the number of subcubes of V; Algorithm E (exercise 31) works from subcubes by consensus.", "55"),
    ],
    "monotone-boolean-function": [
        O("definition", "Section 7.1.1: f(x) <= f(y) whenever x <= y bitwise; equivalently constant or expressible with AND and OR only (exercise 21); prime implicants then have no complemented literals (Theorem Q).", "9"),
        O("data", "Table 3: 2, 3, 6, 20, 168, 7581, 7828354 monotone functions for n = 0..6; Table 4: 2, 3, 5, 10, 30, 210, 16353 up to permutation.", "33"),
        C("data", "Recomputed: up to n = 5 exhaustively (7581 in 210 classes) and 7828354 at n = 6 as the number of pairs f0 <= f1 of monotone 5-variable functions.", "data/burnside-output.txt; data/boolcount-n5-output.txt", "33"),
    ],
    "two-sat": [
        O("theorem", "Section 7.1.1 introduces 2SAT through Krom clauses and decides it with Theorem K in linear time using Tarjan's strong-component algorithm; median sets are exactly 2SAT solution sets (Theorem S).", "11-16"),
        O("example", "The comedians' festival (37)-(42): 7 variables, 16 Krom clauses, unsatisfiable through the cycle (42); without v it is solved by tuwxyz = 110000.", "14-16"),
    ],
    "implication-digraph": [
        O("definition", "Section 7.1.1: 2n literal vertices and 2m arcs u -> v, NOT v -> NOT u for the m clauses NOT u OR v; the digraph is antisymmetric (u -> v iff NOT v -> NOT u), so complements of source components are sink components; Fig. 6 shows the comedians' digraph without v, with six strong components.", "15-16"),
    ],
}
