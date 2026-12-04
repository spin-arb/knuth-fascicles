"""Concept data for Section 7.1.4 as printed in pre-fascicle 1b (2008 draft), in our own words.

Each content item is (kind, page, text[, check]) where page is the draft's printed page and check,
when present, names the line of tools/verify_numbers.py output that recomputes a number stated.
Relations are (rel, to, page). Facets are (scheme, code, match); write_concepts.py reads the code's
label from the pinned authority file and refuses unknown codes. Nothing here transcribes Knuth's
prose, steps or exercises; formulas and numbers are stated as facts.
"""

W = "pf1b:7.1.4"
V = "recomputed by research/inventory/pf1b-bdd/tools/verify_numbers.py"

CONCEPTS = []


def C(id, label, type, summary, aliases=(), content=(), rel=(), fac=(), wiki=None, keep=None):
    CONCEPTS.append(dict(id=id, label=label, type=type, summary=summary, aliases=list(aliases),
                         content=list(content), rel=list(rel), fac=list(fac), wiki=wiki, keep=keep))


# ---------------------------------------------------------------- core representations
C("binary-decision-diagram", "Binary decision diagram (BDD)", "data-structure",
  "A reduced, ordered binary decision dag for a Boolean function f(x1..xn): branch nodes (V, LO, HI) test variables in increasing index order down to the sinks FALSE and TRUE, no node has LO = HI and no two nodes share (V, LO, HI); every function has exactly one, whose nodes are the beads of its truth table, and its size B(f) governs the cost of everything done with it.",
  aliases=["BDD", "ordered reduced BDD", "OBDD", "ROBDD", "binary decision dag", "binary-decision program"],
  content=[
    ("definition", 1, "A node is a triple (V, LO, HI): V indexes the variable tested, LO and HI point to nodes or to the sinks bottom (FALSE) and top (TRUE). Ordered: every arc from a branch on xi to a branch on xj has i < j, so no variable is queried twice on a path. Reduced: LO != HI in every branch node, no two nodes have the same (V, LO, HI), and every node is reachable from the root. The draft writes bottom/top rather than 0/1 for the sinks."),
    ("definition", 4, "Sequential form used by the algorithms: instructions I(s-1), ..., I1, I0 with Ik = (vk ? lk : hk) meaning 'if x_vk = 0 go to I_lk else to I_hk'; branches go downward, lk, hk < k and v_lk, v_hk > vk for k >= 2 (eq. (9), p.5); I1 and I0 are the sinks TRUE and FALSE with vk = n+1 and lk = hk = k; the root is I(s-1); s = B(f) except that s = 2 when f is identically 1. Any numbering consistent with a topological order is allowed (eq. (10) is another of 48 for (6))."),
    ("theorem", 3, "Canonicity: the nodes of f's BDD correspond one-to-one with the beads of f's truth table (a branch on xk for each bead of order n+1-k; its LO and HI are the roots of the two halves), so every Boolean function has exactly one BDD. B(f) = number of beads = number of nodes including sinks; B(<x1x2x3>) = 6, and the 'more-or-less random' function with truth table 1100100100001111 has B = 9.", "B(<x1x2x3>), B(1100100100001111)"),
    ("method", 3, "Building the BDD from a truth table: at each level split each bead into halves, replace each half by its square root until it is a bead (identifying duplicates), and continue to order 0; the distinct beads met are the nodes."),
    ("method", 4, "Evaluation of f(x) in at most n branch steps from the root. Lexicographically least solution of f(x) = 1: from the root take LO unless LO goes straight to FALSE; set xj = 1 only where HI was forced; n steps suffice because every branch node is a nonzero bead (fails only if f = 0)."),
    ("cost", 4, "Given the BDD: count solutions in O(n B(f)) bit operations (Algorithm C); uniformly random solutions after counting; list all N solutions in O(nN) (exercise 16); maximise a linear weight over solutions in O(n + B(f)) (Algorithm B); solution generating function by weight (exercise 25); reliability polynomial in O(B(f)) (exercise 26); conjunction and substitution f(x1..x(j-1), g, x(j+1)..xn) are also efficient."),
    ("theorem", 11, "Friendly families: a symmetric function of n variables has B(f) = O(n^2) (triangle of branch nodes indexed by the running sum, then reduced; at most C(n+2, 2) nodes); identifying adjacent variables never increases B (exercise 40), so a threshold function [w1x1 + ... + wnxn >= t] with nonnegative integer weights has B = O((w1 + ... + wn)^2); the lexicographic threshold [ (x1..xn)_2 >= (t1..tn)_2 ] has exactly n+2 nodes when tn = 1 (exercise 170). Knuth's errata for the printed Fascicle 1 replace the bound C(n+2, 2) by C(n+1, 2) + 2.", "B([x >= (101101)_2])", (386, "81")),
    ("data", 7, "Cycle C100 has 1,630,580,875,002 kernels but the kernel BDD has 855 nodes, so one hundred steps generate a uniformly random kernel.", "kernels of C100 (Perrin recurrence)"),
    ("data", 8, "The 49-vertex contiguous-USA graph has kernel BDD 780 (266,137 kernels) and independent-set BDD 428 (p.8-9; 211,954,906 independent sets, p.9); neither family needs listing for optimisation."),
    ("data", 10, "The 8x8 grid connectedness function (112 edge variables; the draft says 'connectivity function', which err4f1 changes to 'connectedness function') has a 43,790-node BDD, against 37 for P3xP3 (Fig. 22); its weight generating function starts 126231322912498539682594816 z^63, the number of spanning trees of the 8x8 grid (OEIS A007341).", None, (382, "80")),
    ("limitation", 31, "Most functions are incompressible: of the 2^(2^98) functions of 98 variables at most 2^(2^46) have B(f) below a trillion, and almost all have B(f) about 2^98/98, roughly 3.2 x 10^27 (exercise 108). BDDs pay off when the problem has more solutions than can be listed and a local structure that keeps few subproblems alive at once (p.56, 'Caveat')."),
    ("history", 55, "Shannon (1938) implicitly (symmetric functions need at most C(n+1, 2) branch nodes); C. Y. Lee (1959) 'binary-decision programs'; S. Akers (1978) named binary decision diagrams, built them bottom-up or top-down, counted root-to-sink paths; Cobham (1966) and Fortune-Hopcroft-Schmidt (1978, free B-schemes = FBDDs) in complexity theory; R. E. Bryant (IEEE Trans. C-35, 1986) made them ordered and reduced, proved canonicity and gave synthesis; Brace-Rudell-Bryant's package (DAC 1990) shaped later toolkits; Wegener's book (SIAM 2000) surveys the field."),
  ],
  rel=[("requires", "truth-table-bead", 3), ("generalises", "quasi-bdd", 32)],
  fac=[("msc2020", "68P05", "broadMatch"), ("msc2020", "06E30", "relatedMatch"), ("msc2020", "94C11", "relatedMatch"),
       ("acm-ccs-2012", "10002950.10003648.10003649.10003653", "relatedMatch"),
       ("acm-ccs-2012", "10010147.10010148.10010164.10010167", "broadMatch")],
  wiki=("Binary decision diagram", "Q864155", "exactMatch"))

C("truth-table-bead", "Bead (of a truth table)", "mathematical-object",
  "A truth table of order n (a binary string of length 2^n) that is not a square alpha alpha; every truth table is a power of a unique bead, its root, and a Boolean function's beads, the bead-valued subtables of its truth table, are exactly the nodes of its BDD.",
  aliases=["bead", "primitive string of length 2^n"],
  content=[
    ("definition", 2, "Order-n truth table: f(0..0), f(0..01), ..., f(1..1) as a string of length 2^n. A bead of order n is such a string that is not of the form alpha alpha (a 'primitive string of length 2^n'). Order 0 beads: 0 and 1; order 1: 01 and 10."),
    ("formula", 2, "There are 2^(2^n) - 2^(2^(n-1)) beads of order n for n > 0; the 12 beads of order 2 are the truth tables of the functions f(x1, x2) that depend on x1 (eq. (3)).", "number of beads of order 2"),
    ("theorem", 2, "Every truth table tau is a power of a unique bead (its root): if tau is not a bead it is a square tau' tau', and by induction tau' = beta^k, so tau = beta^(2k) with k a power of 2."),
    ("definition", 2, "Subtables: tau = tau0 tau1 with tau0, tau1 representing f(0, x2..xn) and f(1, x2..xn) (the subfunctions); subtables of subtables are subtables and tau is its own; there are 2^k subtables of order n-k. The beads of f are its subtables that are beads; for <x1x2x3> (truth table 00010111) they are {00010111, 0001, 0111, 01, 0, 1} (eq. (4))."),
    ("formula", 31, "Profile bound: bk, the number of beads of order n-k, is at most 2^k and at most 2^(2^(n-k)) - 2^(2^(n-k-1)) (eqs. (75)-(76))."),
  ],
  rel=[],
  fac=[("msc2020", "06E30", "relatedMatch"), ("msc2020", "68R15", "relatedMatch")])

C("zead", "Zead", "mathematical-object",
  "The ZDD analogue of a bead: a binary string alpha beta with |alpha| = |beta| and beta nonzero, or of odd length; every binary string has a unique zead obtained by repeatedly dropping an all-zero right half, and the zeads met in a truth table are the nodes of its ZDD.",
  content=[
    ("definition", 48, "A zead is a string alpha beta with |alpha| = |beta| and beta != 0...0, or a string with |alpha| = |beta| - 1 (odd length). The zead of any string is found by lopping off the right half while the length is even and the right half is zero."),
    ("formula", 48, "z-profile (z0, ..., zn): zk is the number of zeads of order n-k in f's truth table (the ZDD nodes branching on x(k+1)), zn the number of sinks; Z(f) = z0 + ... + zn. The C6 independent-set and kernel functions have z-profiles (1,1,2,2,2,1,1) and (1,1,2,2,1,1,2), so Z = 10 for each.", "z-profile of C6 independent-set function"),
  ],
  rel=[("requires", "truth-table-bead", 48)],
  fac=[("msc2020", "06E30", "relatedMatch"), ("msc2020", "68R15", "relatedMatch")])

C("bdd-profile", "Profile and quasi-profile of a BDD", "mathematical-object",
  "The level counts of a BDD (b0..bn: nodes branching on x(k+1), then sinks) and of its QDD (q0..qn: distinct subtables of order n-k); each quasi-profile entry bounds the BDD size from below, and B and Q are within a factor of about (n+1)/2 of each other.",
  aliases=["profile", "quasi-profile", "BDD level profile"],
  content=[
    ("definition", 31, "Profile (b0, ..., b(n-1), bn): bk nodes branch on x(k+1) and bn are sinks; B(f) = b0 + ... + bn (eq. (74)); bk counts the distinct subfunctions of (x(k+1)..xn) that depend on x(k+1) once x1..xk are fixed. bn = 2 when f is not constant and b(n-1) <= 2."),
    ("definition", 33, "Quasi-profile (q0, ..., qn): q(k-1) is the number of nodes on level k of the QDD; qk is the number of distinct subtables of order n-k."),
    ("theorem", 33, "qk >= bk (eq. (83)); qk <= 1 + b0 + ... + b(k-1) and qk <= bk + ... + bn (eq. (84), exercise 115); hence B(f) >= 2qk - 1 for every k (eq. (85)), and B(f) <= Q(f) <= ((n+1)/2)(B(f) + 1) (eq. (86))."),
    ("example", 32, "Worst-case profile for n = 11 is (1,2,4,8,16,32,64,128,240,12,2,2), reached by the truth table listing all 256 bytes in order (eq. (78)); the average profile of a random 11-variable function, (1.0,2.0,4.0,8.0,16.0,32.0,64.0,127.4,151.9,12.0,2.0,2.0), differs from it only at k = 7, 8 (eq. (81); exercise 112).", "profile of (78)"),
    ("formula", 32, "Average count of nodes branching on x(k+1) for a uniformly random f: (2^(2^(n-k)) - 2^(2^(n-k-1))) (2^(2^n) - (2^(2^(n-k)) - 1)^(2^k)) / 2^(2^n) (eq. (80))."),
    ("definition", 38, "For a BDD base of m functions the profile and quasi-profile count nodes per level of the shared base; the (4+4)-bit addition base (36) has profile (2,4,3,6,3,6,3,2,2).", "profile of the (4+4)-bit addition base"),
  ],
  rel=[("requires", "truth-table-bead", 31), ("requires", "quasi-bdd", 33)],
  fac=[("msc2020", "68Q25", "relatedMatch"), ("msc2020", "06E30", "relatedMatch")])

C("quasi-bdd", "Quasi-BDD (QDD)", "data-structure",
  "A reduced decision diagram in which every root-to-sink path tests all n variables in order: the root branches on x1, every level-k node points to two level-(k+1) nodes (LO = HI allowed), and no two nodes share (LO, HI); its nodes are the distinct subtables of the truth table.",
  aliases=["QDD"],
  content=[
    ("definition", 32, "Every function has a unique QDD: root at x1, each node on level k < n branches to two nodes on level k+1, LO and HI may coincide, but distinct nodes have distinct (LO, HI); V fields are redundant and need not be stored. The QDD of <x1x2x3> has 8 nodes, two more than its BDD (eq. (82)).", "QDD size of <x1x2x3>"),
    ("theorem", 33, "Q(f) = q0 + ... + qn satisfies B(f) <= Q(f) <= ((n+1)/2)(B(f)+1) (eq. (86))."),
    ("method", 46, "Used to compute master profile charts (exercise 138: jump-up is easy in a QDD without hashing or garbage collection) and in the upper-bound proofs of Theorems A and Y."),
  ],
  rel=[("variant-of", "binary-decision-diagram", 32), ("requires", "bdd-profile", 33)],
  fac=[("msc2020", "68P05", "broadMatch"), ("acm-ccs-2012", "10002950.10003648.10003649.10003653", "relatedMatch")])

C("zero-suppressed-decision-diagram", "Zero-suppressed decision diagram (ZDD)", "data-structure",
  "Minato's variant of the BDD for families of sets: same nodes, but a branch from xi to xj with j > i+1 means the skipped variables must be 0, and nodes whose HI is FALSE are removed; it is the natural representation of sparse families (exact covers, simple paths, prime implicants) and its size Z(f) never differs from B(f) by more than a factor of about (n+1)/2.",
  aliases=["ZDD", "zero-suppressed BDD", "ZBDD"],
  content=[
    ("definition", 47, "Nodes as in a BDD, interpreted differently: an arc from a branch on xi to a branch on xj, j > i+1, means f is false unless x(i+1) = ... = x(j-1) = 0. LO = HI is permitted and FALSE need not occur at all."),
    ("definition", 48, "As a family of sets: the root names the smallest element in some member; HI and LO are the subfamilies that do and do not contain it; FALSE is the empty family and TRUE the family {emptyset}. The family {{1,3},{2},{2,5}} has the same ZDD for every n >= 5, while its BDD needs extra nodes forcing the absent variables to 0. Nodes correspond to zeads."),
    ("theorem", 48, "As printed in the draft: qk >= zk, qk <= 1 + z0 + ... + z(k-1), qk <= zk + ... + zn, Z(f) >= 2qk - 1 (eqs. (123)-(125)), hence Z(f) <= ((n+1)/2)(B(f)+1) and B(f) <= ((n+1)/2)(Z(f)+1) (eq. (126)). Knuth's errata for the printed Fascicle 1 replace these: q'k, counting only nonzero subtables of order n-k, satisfies q'k >= zk (k < n), q'k <= 1 + z0 + ... + z(k-1), q'k <= zk + ... + zn, Z(f) >= 2q'k - 1, whence Z(f) <= (n/2)(B(f)+1) + 1 and B(f) <= (n/2)(Z(f)+1) + 2.", None, (489, "118")),
    ("data", 48, "C6: about 40% of the BDD nodes of (12) disappear in the ZDDs (122). Contiguous USA: independent-set and kernel BDDs of 428 and 780 nodes become ZDDs of 177 and 385 (160 and 335 after sifting)."),
    ("method", 49, "Synthesis (AND, OR, XOR, ...), counting, optimisation (analogues of Algorithms C and B, a little easier than for BDDs) and sifting all carry over (exercises 197-209). ZDDs win when solutions are sparse (nu x small when f(x) = 1), the more so when they are few."),
    ("construction", 49, "Exact cover: with xj selecting row j of a 0-1 matrix, the solutions are AND over columns j of S1(Xj), where Xj is the set of row variables with a 1 in column j (eq. (129)). Dominoes on the 8x8 board (112 variables): Z = 2300, 12,988,816 tilings; monominoes, dominoes and trominoes: Z = 512,227 on 468 variables, 92,109,458,286,284,989,468,604 coverings, about 75 megamems. Mutilated chessboard: 324,480 near-solutions, all with at least two 1s in column 61, so ANDing [X61 = 1] gives FALSE."),
    ("data", 50, "Dictionaries: the 5757 five-letter words of the Stanford GraphBase as a 25-variable function (5 bits per letter) give Z = 6233 (B = 8870); as a 130-variable one-hot family (letter-position variables), Z = 5020 while B = 46,189. Partial-match and approximate queries are easy."),
    ("construction", 51, "Paths: for a dag whose sources have out-degree 1 and sinks in-degree 1, the ZDD of all source-to-sink paths, on arc variables in topological order, has the dag's shape (Fig. 28, exercise 224). Simple paths in graphs: 12 corner-to-corner paths in the 3x3 grid; 789,360,053,252 in P8xP8 with a ZDD of at most 33,580 nodes (exercise 225); 603,841,648,931 simple cycles of P8xP8 from a ZDD of 22,275 nodes (exercise 226)."),
    ("example", 52, "Bryant's question (2008): a shortest tour of the 48 contiguous-state capitals crossing each state once. Paths CA to ME: ZDD 7850 nodes, 437,525,772,584 simple paths, generating function 4z^11 + 124z^12 + 1539z^13 + ... + 33385461z^46 + 2707075z^47 (eq. (134)), so 2,707,075 Hamiltonian paths CA to ME (ZDD 4726, exercise 227); all Hamiltonian paths from ME: ZDD 28,808 nodes, 68,656,026 paths; Algorithm B then gives the minimum route (exercise 230)."),
    ("history", 47, "Introduced by Shin-ichi Minato, ACM/IEEE Design Automation Conf. 30 (1993), 272-277; retrospective in Software Tools for Technology Transfer 3 (2001) (p.56)."),
  ],
  rel=[("variant-of", "binary-decision-diagram", 47), ("requires", "zead", 48), ("applied-to", "exact-cover-problem", 49), ("requires", "family-algebra", 51)],
  fac=[("msc2020", "68P05", "broadMatch"), ("msc2020", "05A15", "relatedMatch"),
       ("acm-ccs-2012", "10002950.10003648.10003649.10003653", "relatedMatch"),
       ("oeis", "A004003", "relatedMatch"), ("oeis", "A007764", "relatedMatch"), ("oeis", "A140517", "relatedMatch")],
  wiki=("Zero-suppressed decision diagram", "Q8069463", "exactMatch"))

C("bdd-base", "BDD base (shared BDD)", "data-structure",
  "A single reduced dag holding the BDDs of several functions f1..fm on the same variables, one node per bead occurring in any of their truth tables, with a root pointer Fj per function; equal subfunctions are the same node, so equality is a pointer test.",
  aliases=["shared BDD", "multi-rooted BDD", "BDD base"],
  content=[
    ("definition", 13, "The base for {f1, ..., fm} contains one node for every bead of any fj's truth table and m root pointers Fj; the BDD of fj is everything reachable from Fj; Fj is reachable from Fi iff fj is a subfunction of fi. Because the base is reduced, two functions or subfunctions are equal iff they are the same node (p.23)."),
    ("example", 14, "Binary addition (f(n+1) fn ... f1)_2 = (x1 x3 ... x(2n-1))_2 + (x2 x4 ... x(2n))_2, interleaving the operands' bits, has B(f1..f(n+1)) = 9n - 5 for n > 1; the nodes beside each root represent the carry and its complement (eq. (36); exercise 51 on why the numbering matters).", "B(f1..f5) for 4-bit addition"),
    ("data", 27, "Multiplication: the base for all 32 bits of a 16x16-bit product has 136,398,751 nodes (about 56 gigamems with Algorithm U, 6.3 GB, 1.9 billion recursive calls); the separate BDDs total 168,640,131 nodes, the middle bit f16 alone 38,174,143."),
    ("method", 25, "Maintained with reference counts (REF fields count LO/HI and root references, not unique-table entries); a node whose count reaches 0 is dead but stays until garbage collection and can be resurrected by a unique-table or memo-cache hit; collection purges cache memos involving dead nodes and removes dead nodes from their unique tables (exercises 82, 84)."),
    ("cost", 26, "On a one-shot job such as the monotone-function function, the general base machinery runs about 4 times slower and uses about 2.4 times the memory of Algorithm S; a from-scratch implementation of (55) with Algorithm U is about ten times longer than one of Algorithm S (p.25)."),
  ],
  rel=[("generalises", "binary-decision-diagram", 13), ("requires", "unique-table", 24), ("requires", "memo-cache", 24)],
  fac=[("msc2020", "68P05", "broadMatch"), ("acm-ccs-2012", "10002950.10003648.10003649.10003653", "relatedMatch")])

# ---------------------------------------------------------------- synthesis machinery
C("bdd-melding", "Melding of BDDs", "technique",
  "The product of two decision diagrams: the meld of nodes (v,l,h) and (v',l',h') branches on min(v, v') and melds the corresponding children; the melded diagram represents the ordered pair (f, g), and mapping its four sinks to constants and reducing yields any binary Boolean combination of f and g.",
  aliases=["meld", "product of BDDs", "apply operation (product construction)"],
  content=[
    ("definition", 16, "For nodes alpha = (v,l,h), alpha' = (v',l',h') not both sinks: alpha meld alpha' = (v, l meld l', h meld h') if v = v'; (v, l meld alpha', h meld alpha') if v < v'; (v', alpha meld l', alpha meld h') if v > v' (eq. (37))."),
    ("theorem", 17, "Nodes of f meld g are beads of the ordered pair of truth tables (one above the other); the four sinks are the pairs 00, 01, 10, 11 (eq. (39)). Replacing them by FALSE, FALSE, FALSE, TRUE and reducing gives f AND g; by FALSE, TRUE, TRUE, FALSE gives f XOR g; every binary combination has at most B(f meld g) nodes."),
    ("formula", 17, "B(f meld g) <= B(f) B(g); in practice usually nearer B(f) + B(g) (exercise 60 gives a sharper bound; exercises 59(b) and 63 show quadratic growth)."),
    ("method", 17, "Naive synthesis: tabulate all B(f)B(g) melds, relabel the four sinks, reduce with Algorithm R; generating only melds reachable from the root brings time to O(B(f meld g)), but space stays B(f)B(g), and BDD work fails by 'spaceout' more often than by timeout."),
    ("formula", 23, "Recursive form: with v = min(fv, gv) and f = (xv ? fl : fh), g = (xv ? gl : gh), f op g = (xv ? fl op gl : fh op gh) (eqs. (52)-(53)); fl, fh here are taken with respect to the common v, not f's own first variable."),
  ],
  rel=[("requires", "binary-decision-diagram", 16), ("requires", "algorithm-7-1-4r", 17)],
  fac=[("msc2020", "68P05", "relatedMatch"), ("msc2020", "06E30", "relatedMatch"),
       ("acm-ccs-2012", "10010147.10010148.10010149.10010160", "relatedMatch")])

C("bdd-synthesis-recursion", "Top-down BDD synthesis with memoization (AND(f, g) and its kin)", "technique",
  "The depth-first recursion that computes f op g in a BDD base by splitting on the first variable, with terminal cases, a memo cache to prevent exponential re-expansion and the unique table to keep the result reduced; it costs O(B(f)B(g)) and works on overlapping BDDs, unlike Algorithm S.",
  aliases=["apply", "ITE-style recursion", "AND(f, g)", "OR(f, g)", "XOR(f, g)", "BUTNOT(f, g)"],
  content=[
    ("method", 23, "AND(f, g): return an obvious value if there is one (f AND 1 = f, 1 AND g = g, 0 AND g = f AND 0 = 0, f AND f = f); otherwise split both on v = min(fv, gv), recurse on (fl, gl) and (fh, gh), and return the node (xv ? rl : rh) (eq. (54))."),
    ("limitation", 23, "Without memory the recursion doubles at every level (2^k calls at depth k) although at most B(f)B(g) distinct subproblems exist."),
    ("method", 24, "Full form (eq. (55)): after the terminal test, look up 'f AND g = r' in the memo cache; otherwise recurse, form r = UNIQUE(v, rl, rh) with Algorithm U, store the memo and return r. Memos stay valid across top-level calls, so the cache need not be cleared. Refinement: swap f and g when f > g so that AND(g, f) reuses AND(f, g) (p.25)."),
    ("cost", 28, "O(B(f)B(g)) worst case for any binary operator; the other operators (OR, XOR, BUTNOT, NOR, ...) differ only in terminal cases (exercise 81)."),
  ],
  rel=[("implements", "bdd-melding", 23), ("requires", "unique-table", 24), ("requires", "memo-cache", 24), ("requires", "algorithm-7-1-4u", 24)],
  fac=[("msc2020", "68P05", "relatedMatch"), ("msc2020", "68W40", "relatedMatch"),
       ("acm-ccs-2012", "10003752.10003809.10011254.10011258", "relatedMatch")])

C("unique-table", "Unique table", "data-structure",
  "The dictionary from (V, LO, HI) to the node with that content, kept per variable in a BDD base, which enforces reducedness: a node is created only if its triple is new and LO != HI.",
  aliases=["unique tables"],
  content=[
    ("definition", 24, "A content-addressed dictionary of all existing nodes (V, LO, HI), traditionally called the unique table because it forbids duplicates; better kept as one smaller table per variable, so that all nodes branching on a variable can be found (needed for reordering)."),
    ("assumption", 26, "Unique-table entries are not counted as references; finding a dead node there resurrects it (and its descendants' counts are restored recursively)."),
  ],
  rel=[("applied-to", "bdd-base", 24)],
  fac=[("msc2020", "68P05", "broadMatch"), ("msc2020", "68P10", "relatedMatch")],
  wiki=("Hash consing", "Q3366087", "closeMatch"))

C("memo-cache", "Memo cache (computed table) for BDD operations", "data-structure",
  "A direct-mapped, lossy hash table of results 'f op g = r' consulted by recursive BDD operations: each key is looked up in one slot only and collisions overwrite, which is safe because forgotten results can be recomputed while unique-table entries cannot be lost.",
  aliases=["computed table", "operation cache", "memo cache"],
  content=[
    ("definition", 24, "Hash the key (f, op, g) to a single position p and keep only the most recent memo there, ignoring collisions; adequate in practice when the table is large enough (named by analogy with hardware caches)."),
    ("assumption", 24, "Memos are optional for correctness (a lost memo is recomputed) but needed for efficiency; exponential blowup is avoided as long as answers to subproblems are remembered with high probability."),
    ("construction", 27, "Ternary memos (op, f, g, h, r) fit in two octabytes when there are at most 2^31 distinct node addresses; composition memos store f[G] = r with G an identifier for the argument sequence (p.31, exercise 102); when BDDs and ZDDs share nodes the memos must say which kind of fact they record (p.54)."),
    ("method", 26, "During garbage collection all memos mentioning a dead f, g or r are purged; a memo that leads to a dead r resurrects it."),
  ],
  rel=[("applied-to", "bdd-base", 24)],
  fac=[("msc2020", "68P05", "relatedMatch")],
  wiki=("Memoization", "Q1376168", "broadMatch"))

C("bdd-ternary-operations", "Ternary BDD operations (MUX, ANDAND)", "technique",
  "Three-operand recursions on a BDD base, splitting all operands on v = min(fv, gv, hv): the multiplexer (f ? g : h) and the three-way AND, with three-pointer memos; cost O(B(f)B(g)B(h)).",
  aliases=["MUX(f, g, h)", "ITE", "if-then-else", "ANDAND(f, g, h)"],
  content=[
    ("formula", 27, "With v = min(fv, gv, hv): <fgh> = (xv ? <fl gl hl> : <fh gh hh>) (eq. (60)) and (f ? g : h) = (xv ? (fl ? gl : hl) : (fh ? gh : hh)) (eq. (61)); MUX is the recursion (62) with memo cache and Algorithm U."),
    ("cost", 27, "O(B(f)B(g)B(h)) time; memo keys include an operation code and three pointers."),
    ("method", 27, "ANDAND(f, g, h): sort pointers so f <= g <= h; return 0 if f = 0; AND(g, h) if f = 1 or f = g; AND(f, g) if g = h; otherwise split all three."),
    ("data", 28, "For f = mu5 on odd variables, g = mu5 on even variables, h = G64: AND(f, AND(g, h)) costs 7.0 megamems, AND(g, AND(h, f)) 7.1, AND(h, AND(f, g)) 30.0, ANDAND 7.5; the order of binary operations matters, and sometimes the ternary routine wins (exercise 88)."),
  ],
  rel=[("generalises", "bdd-synthesis-recursion", 27), ("requires", "memo-cache", 27)],
  fac=[("msc2020", "68P05", "relatedMatch"), ("acm-ccs-2012", "10010147.10010148.10010149.10010160", "relatedMatch")],
  wiki=("Boole's expansion theorem", "Q2277040", "relatedMatch"))

C("boolean-quantification", "Boolean quantifiers and the Boolean difference on BDDs", "technique",
  "Existential and universal quantification of a variable (f0 OR f1, f0 AND f1), the Boolean difference f0 XOR f1 and the yes/no quantifiers, computed on BDDs; multiple existential quantification is Rudell's binary operation f E g with g a conjunction of the quantified variables, which yields Boolean matrix products and queries on implicit graphs.",
  aliases=["existential quantification", "universal quantification", "Boolean difference", "yes/no quantifiers", "EXISTS(f, g)", "relational product"],
  content=[
    ("definition", 28, "For fc = f(x1..x(j-1), c, x(j+1)..xn): EXISTS xj f = f0 OR f1, FORALL xj f = f0 AND f1 (eq. (63)); several quantifiers OR or AND all 2^m restrictions."),
    ("definition", 29, "Boolean difference: f0 XOR f1, true exactly where f depends on xj; yes/no quantifiers: (NOT f0) AND f1 and f0 AND (NOT f1) (eq. (66), operators read on the page image). If f = (xj g + h) mod 2 with g, h multilinear in the other variables, the difference is g mod 2, a derivative over GF(2). f is monotone iff the OR over j of f0 AND NOT f1 is 0 (exercise 105 is faster)."),
    ("construction", 28, "Boolean matrix product: if f(i, j) and g(j, k) are the entries of 2^l x 2^m and 2^m x 2^n Boolean matrices, h(i, k) = EXISTS j1..jm (f(i, j) AND g(j, k)) is the product matrix (eq. (64))."),
    ("method", 28, "Rudell: for g = x(j1) AND ... AND x(jm), compute f E g recursively: if v != fv recurse on (f, gh); otherwise use the memo cache, recurse on (fl, gh) and (fh, gh), then make UNIQUE(v, rl, rh) when v != gv, or OR(rl, rh) when xv is quantified (eq. (65))."),
    ("cost", 28, "Highly variable: up to order B(f)^(2^m) when the quantified variables are near the root (only O(B(f)^2) for m = 1), but O(B(f)) when they are near the sinks (exercise 97)."),
    ("example", 29, "Kernel graph: IND(x) = NOT OR over edges (xu AND xv), KER(x) = IND(x) AND AND over v (xv OR OR over neighbours u of xu) (eq. (67)); a(x) = [nu(x) = 2] AND NOT IND(x); ADJ(x, y) = a(x XOR y) AND KER(x) AND KER(y) (eqs. (68)-(69)); isolated kernels ISO(x) = KER(x) AND NOT EXISTS y ADJ(x, y) (eq. (70)). Interleaving x and y keeps B(a(x XOR y)) <= 3B(a). Knuth's errata for the printed Fascicle 1 drop a(x): ADJ(x, y) = [nu(x XOR y) = 2] AND KER(x) AND KER(y), with f(x XOR y) at most 3 times B(f) in zipper order.", None, (390, "99")),
    ("data", 30, "For the USA graph: B(a) = 286, B(ADJ) = 7260 on 98 variables, B(EXISTS y ADJ) = 842, B(ISO) = 77, exactly three isolated kernels, about 4 megamems and 1.6 MB in all."),
  ],
  rel=[("requires", "bdd-synthesis-recursion", 28), ("requires", "memo-cache", 28)],
  fac=[("msc2020", "03B05", "relatedMatch"), ("msc2020", "06E30", "relatedMatch"),
       ("acm-ccs-2012", "10010147.10010148.10010149.10010160", "relatedMatch")],
  wiki=("Boolean differential calculus", "Q893021", "relatedMatch"))

C("bdd-functional-composition", "Functional composition of BDDs (COMPOSE)", "technique",
  "Computing f(g1, ..., gn) from BDDs for f and the gj by recursing on f's top variable and combining the two results with MUX(gv, rl, rh); the general substitution operation, potentially expensive because intermediate results range over all variables.",
  aliases=["COMPOSE", "substitution", "vector composition"],
  content=[
    ("method", 30, "If f is constant return it; else f = (xv ? fl : fh); if v > m (all gj = xj for j > m) return f; else consult the cache, compute rl = COMPOSE(fl, g...), rh = COMPOSE(fh, g...), set r = MUX(gv, rl, rh) via (62), store and return (eq. (72))."),
    ("limitation", 30, "Unlike the binary recursions, rl and rh can involve every variable, so the running time can be huge; many practical cases (such as a(x XOR y) in (69)) are cheap."),
    ("construction", 31, "Memo keys store f[G] = r, where G is an identification number for the argument sequence (g1..gn), renewed when the sequence changes (exercise 102 gives an alternative)."),
    ("example", 31, "4-colouring the USA graph with two bits (a, b) per state: COLOR = IND(a AND b) AND IND(a AND NOT b) AND IND(NOT a AND b) AND IND(NOT a AND NOT b), each IND applied by composition (854 nodes, about 70 kilomems each) (eq. (73), complements read on the page image); B(COLOR) = 25,579 on 98 variables; Algorithm C gives 25,623,183,458,304 colourings (about 1.1 trillion up to the 4! colour permutations), total under 3.5 megamems in 2.2 MB."),
    ("data", 44, "With the improved state ordering (110), B(COLOR) = 22,037 instead of 25,579; sifting reduces it to 16,098."),
  ],
  rel=[("requires", "bdd-ternary-operations", 30), ("requires", "memo-cache", 31)],
  fac=[("msc2020", "06E30", "relatedMatch"), ("acm-ccs-2012", "10010147.10010148.10010149.10010160", "relatedMatch")],
  wiki=("Function composition", "Q244761", "broadMatch"))

# ---------------------------------------------------------------- bottom-up evaluation
C("reliability-polynomial", "Reliability polynomial (multilinear representation)", "mathematical-object",
  "The unique multilinear integer polynomial F(x1..xn) agreeing with f on 0-1 inputs; evaluated at probabilities it is the probability that f = 1 when each xj is independently 1 with probability pj, and it is computed from the BDD bottom-up by Boole's law of development in O(B(f)) steps.",
  aliases=["multilinear representation", "network reliability polynomial", "Boole's law of development"],
  content=[
    ("definition", 9, "Every Boolean f has a unique polynomial F with F = f on {0,1}^n and degree at most 1 in each variable; F has integer coefficients (exercise 7.1.1-12)."),
    ("formula", 9, "F(x1..xn) = (1 - x1) F0(x2..xn) + x1 F1(x2..xn), with F0, F1 the representations of f(0, ...) and f(1, ...) (eq. (20)), Boole's 'law of development'; the same recurrence makes F the reliability polynomial F(p1..pn)."),
    ("method", 10, "Work upward through the BDD computing the reliability of each bead from those of its LO and HI beads with (20) (exercise 26, O(B(f)) steps); exercise 29 also gives F'(p); exercise 30 finds the single solution of maximum probability contribution."),
    ("example", 9, "Edge-connectivity of P3xP3 with independent edge probabilities p_uv; for P8xP8 (112 edge variables, BDD 43,790 nodes) F(p) and F'(p) are computed in a second or two and plotted in (21)."),
  ],
  rel=[("requires", "binary-decision-diagram", 10), ("specialises", "bdd-semiring-evaluation", 11)],
  fac=[("msc2020", "90B25", "relatedMatch"), ("msc2020", "62N05", "relatedMatch"), ("msc2020", "06E30", "relatedMatch"),
       ("acm-ccs-2012", "10003033.10003083.10003095", "relatedMatch")],
  wiki=("Pseudo-Boolean function", "Q7254398", "relatedMatch"))

C("boolean-programming-problem", "Linear Boolean programming problem", "problem",
  "Maximise w1x1 + ... + wnxn subject to f(x1..xn) = 1 for a Boolean constraint f; solved by Algorithm B in O(n + B(f)) once f's BDD is known, which realised the 1960s programme of Boolean methods in operations research.",
  aliases=["Boolean programming", "0-1 programming with a Boolean constraint"],
  content=[
    ("definition", 4, "Given integer weights (w1..wn) and a Boolean function f, find x maximising w1x1 + ... + wnxn subject to f(x) = 1 (eq. (7))."),
    ("example", 8, "Thue-Morse weights wj = (-1)^(nu j) (defined on p.7) on kernels of C100: an optimum kernel of 38 vertices containing only five odd-parity vertices {1, 25, 41, 73, 97} attains 28 (eq. (16)). USA kernels weighted by the letter sums of postal codes: minimum 155 (eq. (18)); the maximum-weight kernel can come from the smaller independent-set BDD (428 nodes) since all weights are positive."),
    ("example", 53, "Minimum-length Hamiltonian path through the contiguous-state capitals: Algorithm B on the ZDD of all Hamiltonian paths from ME (exercise 230)."),
    ("history", 56, "K. Maghout (1959) expressed maximal independent and minimal dominating sets as prime implicants of monotone functions; R. Fortet (1959) Boolean approaches including 2-bit 4-colouring; P. Camion (1960) integer programming as Boolean algebra; Hammer and Rudeanu, Boolean Methods in Operations Research (1968); the approach stalled until BDDs. Lin and Somenzi (ICCAD 1990) introduced the all-nonnegative-weights case of Algorithm B; Minato converted linear inequalities between integer variables to BDDs (the draft cites Formal Methods in System Design 10 (1999); Knuth's errata for the printed Fascicle 1 change the year to 1997).", None, (524, "126")),
  ],
  rel=[("requires", "binary-decision-diagram", 7)],
  fac=[("msc2020", "90C09", "closeMatch"), ("msc2020", "90C10", "broadMatch"),
       ("acm-ccs-2012", "10002950.10003714.10003716.10011141.10010045", "relatedMatch")])

C("bdd-semiring-evaluation", "Bottom-up BDD evaluation over a distributive algebra (fully elaborated truth table)", "technique",
  "Knuth's 'sweeping generalization': any algebra with two associative operators o and * where * distributes over o assigns a value to the fully elaborated truth table of f, and that value is computed bottom-up on the BDD; counting (+, x), maximum weight (max, +) and reliability are instances.",
  aliases=["sweeping generalization", "fully elaborated truth table", "semiring evaluation on a BDD"],
  content=[
    ("assumption", 10, "Two associative binary operators o and * with both distributive laws alpha * (beta o gamma) = (alpha * beta) o (alpha * gamma) and (beta o gamma) * alpha = (beta * alpha) o (gamma * alpha) (eq. (22))."),
    ("definition", 10, "Fully elaborated truth table: the o-combination over all 2^n inputs of the *-product of literals (x-bar j or xj by input bit) and the value (bottom or top); for truth table 0010 it is (x1' * x2' * bot) o (x1' * x2 * bot) o (x1 * x2' * top) o (x1 * x2 * bot) (eq. (23), primes for the overbars read on the page image)."),
    ("method", 10, "Elaborate the sinks as themselves; elaborate a node branching on xv from its children's elaborations, inserting (x-bar j o xj) factors for every variable skipped by an arc; expanding by (22) reproduces the 2^n-term elaboration (eq. (24); exercise 31 gives the general procedure)."),
    ("theorem", 11, "Algorithm C is the instance o = +, * = x, bottom = 0, top = 1, both literals = 1. Algorithm B is o = max, * = +, bottom = minus infinity, top = 0, x-bar j = 0, xj = wj; then the elaboration equals max{w1x1 + ... + wnxn : f(x) = 1} (eq. (25))."),
  ],
  rel=[("requires", "binary-decision-diagram", 10), ("generalises", "algorithm-7-1-4c", 11), ("generalises", "algorithm-7-1-4b", 11)],
  fac=[("msc2020", "06E30", "relatedMatch"), ("msc2020", "16Y60", "relatedMatch")],
  wiki=("Semiring", "Q1333055", "relatedMatch"))

# ---------------------------------------------------------------- notable functions
C("hidden-weighted-bit-function", "Hidden weighted bit function h_n", "mathematical-object",
  "Bryant's 'navel-gazing' multiplexer h_n(x) = x_{nu x} (with x0 = 0), whose BDD is exponential under every variable ordering (Theorem B) yet only about 2^(0.2029n) under the best known one; in the standard order B(h_n) grows like the plastic constant to the n.",
  aliases=["HWB", "h_n", "hidden weighted bit"],
  content=[
    ("definition", 33, "h_n(x1..xn) = x_{x1+...+xn} = x_{nu x}, with x0 = 0 (eq. (88)); h4 has truth table 0000 0111 1001 1011.", "truth table of h4"),
    ("data", 34, "Standard order: profile of h11 is (1,2,4,8,15,27,46,40,18,7,2,2), B(h11) = 172 (eq. (89)); bk = F(k+4) - k - 2 for k < n/2, growing like the Fibonacci rather than doubling; B(h32) = 86,636, B(h100) = 17,530,618,296,680 with b59 = 2,947,635,944,748.", "profile of h11"),
    ("formula", 34, "B(h_n) = c chi^n + O(n^2) where chi = 1.32471 79572... is the plastic constant (positive root of chi^3 = chi + 1, eq. (90)) and c = 7 chi - 1 + 14/(3 + 2 chi), about 10.75115 (exercise 125)."),
    ("definition", 35, "Slates: after x1..xk are fixed with s = c1 + ... + ck, a subfunction of h_n^pi is described by [r0, ..., r(n-k)], rj its value when x(k+1) + ... + xn = j (a constant cj' or a remaining variable), first and last entries constant; two subfunctions are equal iff their slates are equal, so qk counts slates (exercises 123-124; Algorithm H in answer 124)."),
    ("data", 35, "A permutation (95) reduces B(h100^pi) from 17.5 trillion to 1,124,432,105."),
    ("data", 36, "Bollig, Lobbing, Sauerhoff and Wegener (Theoretical Informatics and Applications 33, 1999) give orderings with B(h_n^pi) = O(2^(0.2029n)) (large constant): the first n/5 positions alternate between indices above 9n/10 and at most n/10, the rest in colex order of 9n/10 - j."),
    ("data", 38, "For n = 25, Bmin(h25) = 2090 and Bmax(h25) = 35,441 (master profile chart)."),
  ],
  rel=[("variant-of", "multiplexer-function", 33)],
  fac=[("msc2020", "06E30", "relatedMatch"), ("msc2020", "68Q06", "relatedMatch")],
  wiki=("Plastic ratio", "Q2345603", "relatedMatch"))

C("multiplexer-function", "2^m-way multiplexer M_m", "mathematical-object",
  "M_m(x1..xm, x(m+1)..xn) = x_{m+1+(x1..xm)_2}, n = m + 2^m: tiny BDD (2^(m+1) + 1 nodes) when the address bits come first, nearly worst-possible (2^(n-m+1) - 1) when they come last, the standard example of order sensitivity.",
  aliases=["M_m", "multiplexer", "storage access function"],
  content=[
    ("definition", 12, "M_m(x1..xm; x(m+1)..xn) = x_{m+1+(x1...xm)_2} with n = m + 2^m (eq. (30); Eq. 7.1.2-(31))."),
    ("formula", 12, "Address bits first: 2^(k-1) branch nodes on xk for 1 <= k <= m (a complete binary tree), then one node for each data variable: B(M_m) = 1 + 2 + ... + 2^(m-1) + 2^m + 2 = 2^(m+1) + 1 < 2n.", "B(M_3)"),
    ("formula", 33, "Address bits last: M3(x9, x10, x11, x1..x8) has truth table (78) and B = 511, the worst case U_11; in general B jumps from 2n - 2m + 1 to 2^(n-m+1) - 1. Thus Bmin(M_m) ~ 2n and Bmax(M_m) ~ 2^n/n (p.37).", "M3 with perverse order has truth table (78)"),
  ],
  rel=[("exemplifies", "theorem-7-1-4u", 33)],
  fac=[("msc2020", "06E30", "relatedMatch"), ("msc2020", "94C11", "relatedMatch")],
  wiki=("Multiplexer", "Q189434", "relatedMatch"))

C("monotone-function-function", "Monotone-function function mu_n", "mathematical-object",
  "The Boolean function of 2^n variables that is true iff its argument is the truth table of a monotone function; its solutions number the Dedekind numbers, and it is built by Algorithm S from a three-way AND recursion.",
  aliases=["mu_n"],
  content=[
    ("definition", 21, "mu_n(x1..x(2^n)) = AND over 0 <= i <= j < 2^n with i a submask of j (i & j = i) of [x(i+1) <= x(j+1)] (eq. (48))."),
    ("formula", 22, "mu_0(x1) = 1 and mu_n(x1..x(2^n)) = mu_(n-1)(odd-indexed x) AND mu_(n-1)(even-indexed x) AND G_(2^n), with G_(2^n) = [x1 <= x2] AND [x3 <= x4] AND ... AND [x(2^n - 1) <= x(2^n)], which has a very simple BDD (eq. (49), Fig. 25)."),
    ("data", 22, "B(mu6) = 103,924 nodes (about 4.8 million mems with Algorithm S) characterising the 7,828,354 monotone functions of six variables; B(mu7) = 155,207,320 (6.7 billion mems) for 2,414,682,040,998; B(mu8) = 69,258,301,585,604 is out of reach (exercise 77).", "solutions of mu_3 (monotone functions)"),
  ],
  rel=[("exemplifies", "algorithm-7-1-4s", 21)],
  fac=[("msc2020", "06E30", "relatedMatch"), ("msc2020", "06A07", "relatedMatch"), ("oeis", "A000372", "relatedMatch")],
  wiki=("Dedekind number", "Q5249753", "relatedMatch"))

C("read-once-function", "Read-once function", "mathematical-object",
  "A Boolean function given by a formula using each variable exactly once (x1 alone, or g(x1..xk) o h(x(k+1)..xn) for a binary operator o and read-once g, h); BDD sizes obey exact recurrences and an optimum variable order is found in O(n) steps.",
  aliases=["read-once formula", "fanout-free function"],
  content=[
    ("definition", 44, "f is read-once if n = 1 and f = x1, or f = g(x1..xk) o h(x(k+1)..xn) with o one of AND, OR, NAND, NOR, the four implication-type operators, XOR, EQUIV, and g, h read-once (operators read on the page image)."),
    ("formula", 44, "B(f) = 3 for n = 1; B(f) = B(g) + B(h) - 2 for the eight non-parity operators and B(g) + B(h, h-bar) - 2 for XOR and EQUIV (eq. (112), exercise 163); B(f, f-bar) = 4 for n = 1, 2B(g) + B(h, h-bar) - 4 or B(g, g-bar) + B(h, h-bar) - 2 respectively (eq. (113))."),
    ("example", 44, "u(m+1) = v_m AND v_m and v(m+1) = u_m XOR u_m on the two halves, u0 = v0 = x1 (eq. (114)): B(u(2m)) = 2^m F(2m+2) + 2, B(u(2m+1)) = 2^(m+1) F(2m+2) + 2, B(v(2m)) = 2^m F(2m+2) + 2, B(v(2m+1)) = 2^m F(2m+4) + 2 (eq. (115), exercise 165), so sizes grow as Theta(n^beta), beta = 1/2 + lg phi about 1.19424 (eq. (116)); these sizes are optimum over all orderings (Theorem W).", "B(u_3), B(v_3)"),
    ("cost", 45, "Exercise 167 finds an optimum ordering of any read-once function in O(n) steps, and then B(f^pi) = O(n^beta) (exercise 168). Example: (x1 OR x2) XOR (x3 AND x4 AND x5) has candidates (1,2,3,4,5) with B = 10 and (4,5,1,2,3) with B = 9."),
  ],
  rel=[("requires", "theorem-7-1-4w", 45)],
  fac=[("msc2020", "06E30", "broadMatch"), ("msc2020", "94C11", "relatedMatch")],
  wiki=("Read-once function", "Q25305410", "exactMatch"))

C("sweet-boolean-function", "Sweet Boolean function", "mathematical-object",
  "A monotone Boolean function whose BDD is identical to the ZDD of its prime implicants; characterised recursively by Theorem S, and including every graph's connectedness function (Corollary S).",
  aliases=["sweet function"],
  content=[
    ("definition", 54, "f is sweet if it is monotone and the ZDD for PI(f) is exactly the BDD for f; constants are sweet. Example: x1 OR (x2 AND x3) and <x1x2x3> are sweet; g = (x1 AND x3) OR x2 is not (its BDD and PI-ZDD differ)."),
    ("example", 54, "The BDD of Fig. 22 for the 431 connected spanning subgraphs of P3xP3 is also the ZDD of its 192 spanning trees.", "G(z) coefficients z^8..z^12"),
  ],
  rel=[("requires", "prime-implicant", 54), ("requires", "theorem-7-1-4s", 54)],
  fac=[("msc2020", "06E30", "relatedMatch")])

C("prime-implicant", "Prime implicants as a ZDD family", "mathematical-object",
  "For a monotone Boolean function, the prime implicants are its minimal solutions; regarded as a family of sets they obey PI(f) = PI(f0) union (e1 join (PI(f1) minus PI(f0))), which defines their ZDD recursively and lets BDD and ZDD nodes share one store.",
  aliases=["PI(f)", "minimal solutions", "disjunctive prime form"],
  content=[
    ("definition", 53, "By Theorem 7.1.1Q a monotone f has a unique shortest OR-of-ANDs, the disjunction of its prime implicants; x(i1) AND ... AND x(is) is a prime implicant iff e(i1) join ... join e(is) is a minimal solution (f(x') = 1 and x' <= x imply x' = x). A shorter implicant absorbs a longer one."),
    ("formula", 54, "f = (x1-bar ? f0 : f1) = (x1-bar AND f0) OR (x1 AND f1) (eq. (136)); for monotone f also f = f0 OR (x1 AND f1) since f0 is contained in f1; and PI(f) = PI(f0) union (e1 join (PI(f1) minus PI(f0))) (eq. (137), exercise 253), with PI(0) = FALSE and PI(1) = TRUE as ZDDs. For general f (exercise 253): PI(f) = A union (e1' join B) union (e1 join C) with A = PI(f0 AND f1)."),
    ("method", 54, "BDD nodes (for f) and ZDD nodes (for PI) can coexist in one base, sharing identical (V, LO, HI) nodes, provided memos record which kind of fact they state and variables are not reordered."),
    ("data", 54, "Y12 (a self-dual function of 91 variables, exercise 7.1.1-67) has B = 748,416 and 2,178,889,774 prime implicants, yet Z(PI(Y12)) = 217,388 (about 13 gigamems, 660 MB)."),
    ("history", 56, "Maghout (1959): maximal independent sets and minimal dominating sets of a graph as prime implicants of a monotone function; Coudert (Integration 17, 1994) surveys BDD-based two-level minimisation."),
  ],
  rel=[("requires", "zero-suppressed-decision-diagram", 54), ("requires", "family-algebra", 53)],
  fac=[("msc2020", "06E30", "broadMatch"), ("msc2020", "94C11", "relatedMatch")],
  wiki=("Implicant", "Q1291626", "closeMatch"))

C("family-algebra", "Family algebra (join, meet, delta of set families)", "notation",
  "Operations on finite families of finite sets that ZDDs implement: union, intersection, difference and symmetric difference (OR, AND, BUTNOT, XOR on ZDDs) and three new constructions, join {a union b}, meet {a intersect b} and delta {a xor b}, with the empty family, the unit family {emptyset} and the elementary families e_j.",
  aliases=["join", "meet", "delta", "e_j", "orthogonal families"],
  content=[
    ("definition", 70, "Empty family (ZDD FALSE), unit family {emptyset} (ZDD TRUE), elementary families e_j = {{j}} (a node branching on j with LO = FALSE, HI = TRUE); union, intersection, difference, symmetric difference via OR, AND, BUTNOT, XOR; join f join g = {a union b}, meet {a intersect b}, delta {a symmetric-difference b}, all commutative and associative (exercise 203)."),
    ("example", 51, "A five-letter word as a set of letter-position variables, written f1 join u2 join n3 join n4 join y5, replaces a 130-variable minterm; family algebra builds collections of words and fragments (exercise 222)."),
    ("example", 53, "The minimal solutions 100 and 011 of x1 OR (x2 AND x3) are written e1 and e2 join e3."),
  ],
  rel=[("requires", "zero-suppressed-decision-diagram", 51)],
  fac=[("msc2020", "05A18", "relatedMatch"), ("msc2020", "06E30", "relatedMatch")])

# ---------------------------------------------------------------- ordering
C("master-profile-chart", "Master profile chart", "mathematical-object",
  "The n-cube on subsets of the variables, each edge X -> X+{x} weighted by the number of subfunctions (over all settings of X) that depend on x; every root-to-top path is a variable ordering and its weight plus 2 is that ordering's BDD size, so a least-weight path gives Bmin(f).",
  aliases=["Bmin", "Bmax", "optimal variable ordering"],
  content=[
    ("definition", 37, "Bmin(f) and Bmax(f) are the least and greatest B(f^pi) over orderings pi. The chart has 2^n vertices (subsets of variables) and n 2^(n-1) edges; the weight from X to X + {x} counts distinct subfunctions, with X set to constants in all 2^|X| ways, that depend on x."),
    ("theorem", 37, "The path emptyset -> {a1} -> {a1, a2} -> ... corresponds to the ordering with a1 first; its weight plus 2 (sinks) is B(f^pi). For (92) the single minimal path emptyset -> {4} -> {2,4} -> {1,2,4} -> all gives B = 6.", "B(f^pi), pi = (3,2,4,1)"),
    ("cost", 38, "The chart, though exponential, is far smaller than n!; for n up to about 25 it is computable and yields an optimum ordering (exercise 138, via the QDD and Algorithm E in its answer); partial exploration can find a least path (exercise 140); windows of 16 consecutive levels can be optimised (exercise 139). Finding the best ordering is NP-complete (exercise 137)."),
    ("data", 38, "Hidden weighted bit, n = 25: Bmin = 2090 with ordering (3,5,...,17,25,24,...,18,16,...,2,1) and Bmax = 35,441."),
    ("data", 43, "USA independent sets: window optimisation of width 16 (34 windows, about 9.6 gigamems, exercise 139) improves sifting's 354 to 339 with ordering (110), unimprovable by sifting or by width-25 windows, so perhaps optimum; but ordering (111) is likewise locally unimprovable and has 606 nodes (p.44)."),
    ("example", 37, "Order sensitivity: the subset function (x1-bar OR x2) AND (x3-bar OR x4) AND ... (n even) has B = Bmin = n + 2, but organ-pipe order (pairing x1 with xn, x2 with x(n-1), ...) gives Bmax = 2^(n/2+1) (eqs. (100)-(101)).", "B in organ-pipe order, n=8"),
  ],
  rel=[("requires", "bdd-profile", 37), ("analyses", "binary-decision-diagram", 37)],
  fac=[("msc2020", "68Q25", "relatedMatch"), ("msc2020", "06E30", "relatedMatch"), ("msc2020", "68Q17", "relatedMatch")])

C("bdd-level-swap", "Swapping adjacent levels of a BDD base (Rudell's swap in place)", "technique",
  "Interchanging the order of two adjacent variables in a BDD base by rewriting only the nodes on those two levels: solitary nodes move down, visible ones move up, tangled ones are transmogrified (extended truth table abcd becomes acbd), hidden ones die and newbies may appear; no pointer from outside the two levels changes.",
  aliases=["swap in place", "adjacent variable swap", "level exchange", "jump-up", "jump-down"],
  content=[
    ("definition", 38, "Before swapping x1 and x2: a top-level node is tangled if it has level-2 descendants, else solitary; a level-2 node is visible if it is a source function, else hidden (reachable only from level 1). Nodes created by the swap are newbies."),
    ("method", 39, "Treat lower nodes as sinks: a source f(x1, x2) has extended truth table abcd = f(0,0) f(0,1) f(1,0) f(1,1); after the swap it is acbd. abcd points to a solitary node when a = b != c = d, to a visible node when a = c != b = d, otherwise to a tangled node (unless all equal). A tangled node with LO = ab, HI = cd becomes LO = ac, HI = bd (newbies, visibles or sinks). (tangled, solitary, visible, hidden) become (tangled, visible, solitary, newbie)."),
    ("theorem", 39, "The size decreases iff hidden nodes outnumber newbies; with (s, t, v, h, nu) solitary, tangled, visible, hidden and newbie nodes the top two levels end with s + t + v + nu <= m + 2t nodes for m sources, so one swap at most doubles the size plus the number of sources (p.40)."),
    ("assumption", 40, "Works for any adjacent pair xj, xk because the upper levels define source functions for a lower BDD base; all sources keep their memory addresses and sinks their identity."),
    ("method", 40, "Any reordering is a sequence of adjacent swaps; jump-up brings xk to the top with k - 1 swaps (Theorem J+), jump-down is its inverse (Theorem J-)."),
    ("history", 39, "Richard Rudell, IEEE/ACM ICCAD-93 (1993), 42-47; implementation with Algorithm U conventions and reference counts in exercise 147 (Algorithm T in its answer)."),
  ],
  rel=[("requires", "bdd-base", 38), ("requires", "unique-table", 39)],
  fac=[("msc2020", "68P05", "relatedMatch"), ("acm-ccs-2012", "10010583.10010682.10010690", "relatedMatch")])

# ---------------------------------------------------------------- algorithms
C("algorithm-7-1-4c", "Algorithm C (Count solutions)", "algorithm",
  "Counts the solutions of f(x) = 1 from its BDD in sequential form, bottom-up: ck, the number of 1s in node k's bead, is the sum of its children's counts scaled by powers of 2 for skipped variables.",
  aliases=["BDD model counting", "#SAT on a BDD"],
  content=[
    ("contract", 5, "Input: the BDD of f as instructions I(s-1)..I0. Output: |f|, the number of x with f(x) = 1, and c0..c(s-1), ck the number of 1s in the bead of Ik."),
    ("formula", 5, "c0 = 0, c1 = 1; ck = 2^(v_lk - vk - 1) c_lk + 2^(v_hk - vk - 1) c_hk for 2 <= k < s; answer 2^(v(s-1) - 1) c(s-1). On (8) it gives c2..c8 = 1,1,2,2,4,4,8 and 8 solutions."),
    ("invariant", 5, "0 <= ck < 2^(n+1-vk) for 2 <= k < s, and the bound is best possible (eq. (11))."),
    ("example", 6, "Decorating the C6 BDDs (13) bottom-up gives 18 independent sets and 5 kernels. The draft calls ck the number of paths from node k to TRUE; Knuth's errata for the printed Fascicle 1 correct this to the number of ways to reach TRUE from node k by choosing values for xl..xn, where l is the node's label (skipped variables count twice).", "independent sets of C6", (375, "76")),
    ("cost", 4, "B(f) additions of n-bit numbers, O(n B(f)); multiprecision may be needed, or run modulo several single-precision primes and combine by the Chinese remainder algorithm (Eq. 4.3.2-(24)); floating point usually suffices (p.5)."),
    ("method", 6, "Uniform random solution: with the counts, choose LO or HI at each node with probability proportional to the counts below, and set every variable skipped by an arc independently to a random bit; one pass of at most n steps per sample (C100: 100 steps per random kernel)."),
    ("method", 9, "Extensions: weight generating function by number of 1s (exercise 25; P3xP3 connected spanning subgraphs G(z) = 192z^8 + 164z^9 + 62z^10 + 12z^11 + z^12, eq. (19)); reliability polynomial (exercise 26).", "G(z) coefficients z^8..z^12"),
  ],
  rel=[("requires", "binary-decision-diagram", 5), ("specialises", "bdd-semiring-evaluation", 11)],
  fac=[("msc2020", "05A15", "relatedMatch"), ("msc2020", "68R05", "relatedMatch"),
       ("acm-ccs-2012", "10002950.10003624.10003625.10003632", "relatedMatch")])

C("algorithm-7-1-4b", "Algorithm B (Solutions of maximum weight)", "algorithm",
  "Solves the linear Boolean programming problem on a BDD bottom-up: the best weight below each node is the better of its LO child and its HI child plus the branching variable's weight, with the positive weights of skipped variables added in; then reads off an optimal x top-down.",
  aliases=["BDD max-weight solution"],
  content=[
    ("contract", 7, "Input: BDD instructions I(s-1)..I0 for f (s > 1) and integer weights w1..wn. Output: x with f(x) = 1 maximising w1x1 + ... + wnxn. Uses m1..m(s-1), W1..W(n+1) and bits t2..t(s-1)."),
    ("formula", 7, "W(n+1) = 0, Wj = W(j+1) + max(wj, 0) (suffix sums of positive weights); mk = max(m_l + W(v+1) - W(v_l), m_h + W(v+1) - W(v_h) + wv) for Ik = (v ? l : h) (eq. (14)), with tk recording which side wins; when v_l = v_h = v+1 this is max(m_l, m_h + wv)."),
    ("method", 7, "Avoid fetching m0 (which is minus infinity) by treating l = 0 or h = 0 specially; then walk from the root, setting skipped xj = [wj > 0] and branch variables from tk."),
    ("cost", 4, "O(n + B(f)) steps (p.4)."),
    ("theorem", 11, "Instance of the semiring scheme with (max, +): the full elaboration equals max{w.x : f(x) = 1}."),
  ],
  rel=[("solves", "boolean-programming-problem", 7), ("specialises", "bdd-semiring-evaluation", 11)],
  fac=[("msc2020", "90C09", "relatedMatch"), ("msc2020", "90C39", "relatedMatch"),
       ("acm-ccs-2012", "10003752.10003809.10011254.10011258", "relatedMatch")])

C("algorithm-7-1-4r", "Algorithm R (Reduction to a BDD)", "algorithm",
  "Reduces any ordered binary decision diagram of N nodes on n variables to the BDD in O(N + n) steps with one extra pointer field AUX per node and two sign bits, by a marking DFS and then level-by-level bucket sorting from the bottom up (after Sieling and Wegener 1993).",
  aliases=["BDD reduction", "Sieling-Wegener reduction"],
  content=[
    ("contract", 14, "Input: an ordered but possibly unreduced diagram with fields (V, LO, HI, AUX), AUX initially nonnegative, ROOT, sinks at nodes 0 and 1. Output: a valid BDD; deleted nodes go on an AVAIL stack linked by HI, with LO holding the complement of the surviving equivalent node; AUX ends nonnegative."),
    ("method", 15, "R1 marks every node reachable from ROOT (making AUX negative) by a depth-first search and threads each node onto HEAD[V]; then for v from vmax down to V(ROOT): reroute LO and HI to surviving equivalents, delete nodes with LO = HI, bucket nodes by LO (R3-R4), then within each bucket remove nodes with a duplicate HI (R5-R8); finally redirect ROOT if it was deleted (R9)."),
    ("invariant", 15, "At step R3, every remaining node whose V exceeds v is properly reduced and has nonnegative AUX."),
    ("cost", 14, "O(N + n) time; one AUX field plus two state bits stored in the signs of LO and AUX (so a 28-bit LO addresses only 2^27 nodes, about 134 million); on MMIX one might use even addresses and add 1 instead of complementing."),
    ("method", 16, "Restriction (hardwiring variables): between R1 and R2 set HI(p) = LO(p) for variables fixed at 0, LO(p) = HI(p) for those fixed at 1, and recycle nodes made inaccessible (exercise 57)."),
    ("history", 14, "Based on D. Sieling and I. Wegener, Information Processing Letters 48 (1993), 139-144."),
  ],
  rel=[("requires", "binary-decision-diagram", 14)],
  fac=[("msc2020", "68P05", "relatedMatch"), ("msc2020", "68W40", "relatedMatch"),
       ("acm-ccs-2012", "10003752.10003809.10010031", "relatedMatch")])

C("algorithm-7-1-4s", "Algorithm S (Breadth-first synthesis of BDDs)", "algorithm",
  "Replaces the top two BDDs f, g on a sequential stack by the BDD of f op g for any of the 16 binary operators, building meld templates level by level with a small per-level hash table and then reducing them bottom-up in place, using about sixteen bytes per node of the meld.",
  aliases=["breadth-first BDD synthesis", "BDD calculator engine"],
  content=[
    ("contract", 18, "Pool layout: f in [f0..g0), g in [g0..NTOP), free space above, templates (L, H, LEFT, RIGHT; two node-widths each) growing down from POOLSIZE. op is the operator's 4-bit truth table (op = 6 gives XOR, op = 1 AND). Result: the BDD of f op g in [f0..NTOP). Inputs have s = B+(f) and s' = B+(g) instructions, where B+(f) = B(f) + [f identically 1] (eq. (40)), and V of both sinks is vmax + 1 (eq. (42))."),
    ("method", 19, "Phase one builds a template for every relevant meld alpha meld alpha' with LEFT = alpha, RIGHT = alpha', L/H pointing to the child templates (eq. (43)); find_level(f, g) returns the level of the meld's root, or the constant value when op makes the result obvious (subroutine (46)), so no template is made for it. Phase two reduces templates bottom-up as in Algorithm R, turning them into the form (44) with clone addresses, and emits the result nodes on the stack."),
    ("method", 20, "Level-at-a-time hashing: before building level l, the number Nl of requests is known, so 2^b slots, b = ceil(lg Nl), are allocated at the top of free space and templates are chained there (make_template, (47), with multiplicative hash 314159257f + 271828171g); breadth-first order improves locality and outputs nodes grouped by variable."),
    ("cost", 18, "Working space O(B(f meld g)), about sixteen bytes per meld node; worst-case time and space O(B(f meld g)) are also attainable by bucket sorting (exercise 72); bounds checks NTOP <= TBOT are added in exercise 69."),
    ("data", 22, "Builds mu6 (103,924 nodes) in about 4.8 million mems and mu7 (155,207,320 nodes) in 6.7 billion mems."),
    ("data", 43, "From alphabetic state order the USA independent-set BDD (306,214 nodes) takes about 380 megamems with Algorithm S versus about 565 with (55) and Algorithm U."),
    ("limitation", 22, "Operands must be disjoint BDDs and are destroyed; for overlapping functions kept for reuse a BDD base with Algorithm U is needed."),
  ],
  rel=[("implements", "bdd-melding", 19), ("variant-of", "algorithm-7-1-4r", 19)],
  fac=[("msc2020", "68P05", "relatedMatch"), ("msc2020", "68W40", "relatedMatch"),
       ("acm-ccs-2012", "10003752.10003809.10010031", "relatedMatch")])

C("algorithm-7-1-4u", "Algorithm U (Unique table lookup)", "algorithm",
  "UNIQUE(v, p, q): returns p if p = q, else the existing node (xv ? p : q) found in xv's unique table, else a newly created and registered node; the primitive that keeps a BDD base reduced.",
  aliases=["UNIQUE(v, p, q)", "find-or-add"],
  content=[
    ("contract", 25, "Given v and nodes p, q of variable rank greater than v, return a node representing (xv ? p : q), adding one only if it was absent."),
    ("method", 25, "U1: if p = q return p. U2: search xv's unique table with key (p, q) and return a hit. U3: allocate r with V = v, LO = p, HI = q, insert it under (p, q), return r."),
    ("cost", 25, "The infrastructure behind it (table sizing, resizing as the base grows or shrinks, garbage collection) makes (55) plus Algorithm U about ten times longer to implement than Algorithm S."),
  ],
  rel=[("implements", "unique-table", 25)],
  fac=[("msc2020", "68P05", "relatedMatch"), ("msc2020", "68P10", "relatedMatch")])

C("algorithm-7-1-4j", "Algorithm J (Sifting a variable)", "algorithm",
  "Rudell's sifting step: move one variable through every position of the current order by adjacent swaps, remember the smallest BDD-base size seen, and return the variable there; applied once per variable it is the standard dynamic reordering heuristic.",
  aliases=["sifting", "Rudell sifting", "autosifting"],
  content=[
    ("contract", 41, "Moves xk to an optimum position relative to the fixed order of the other variables, by repeated adjacent swaps xj-1 <-> xj (exercise 147); S is the current size of the base."),
    ("method", 41, "Sift towards the nearer end first (up if k <= n/2, else down), recording the minimum size s; then go back past the start to the other end; finally return to the position where S = s (steps J1-J7)."),
    ("invariant", 42, "During the swaps the original variable xk occupies the moving position; the draft says it is the variable currently called xj, and Knuth's errata for the printed Fascicle 1 correct this to 'currently called either x(j-1) or xj'.", None, (475, "112")),
    ("cost", 42, "About n to 2.5n swaps per variable; aborting a direction when S exceeds 1.2s, 1.1s or 1.05s saves time with little loss. Full sifting applies Algorithm J once to each variable (exercise 151); it explores only about (n-1)^2 orderings of n!."),
    ("data", 42, "USA independent sets: the hand ordering (104) gives 428 nodes; moving WV up between MD and DC saves 18; sifting every variable (4663 swaps, under 4 megamems) gives 345 with ordering (106). From alphabetic order (306,214 nodes) sifting yields 2871 for 430 megamems (210 M with the 1.1s abort, 155 M and 2946 nodes with 1.05s); autosifting during construction whenever the size doubles gives 419 nodes in about 60 megamems with ordering (108), and further sifts give 354 (ordering (109))."),
    ("limitation", 43, "Sifting can be stuck at a non-optimum ordering even for a function of four variables (exercise 134); repeated passes usually gain little."),
    ("history", 41, "Proposed by Richard Rudell together with the swap-in-place algorithm (ICCAD-93)."),
  ],
  rel=[("implements", "bdd-level-swap", 41), ("analyses", "binary-decision-diagram", 42)],
  fac=[("msc2020", "68P05", "relatedMatch"), ("msc2020", "68W40", "relatedMatch"),
       ("acm-ccs-2012", "10010583.10010682.10010690", "relatedMatch")])

# ---------------------------------------------------------------- theorems
C("theorem-7-1-4m", "Theorem M (BDD size of a linear network of modules)", "theorem",
  "If f is computed by modules M1..Mn in a row, module k reading xk with a_k wires forward and b_k wires backward to its neighbour, then B(f) <= sum over k of 2^(a_k 2^(b_k)); bounded wire counts give B(f) = O(n).",
  content=[
    ("assumption", 12, "Module Mk receives xk, a(k-1) wires from M(k-1) and bk wires from M(k+1), and sends ak forward and b(k-1) back (a0 = b0 = bn = 0, an = 1, the output); every input x determines exactly one consistent setting of all wires (Fig. 23)."),
    ("theorem", 12, "B(f) <= sum_{k=0}^{n} 2^(a_k 2^(b_k))."),
    ("proof", 12, "Show at most 2^(a(k-1) 2^(b(k-1))) branch nodes on xk: with no backward wires, a(k-1) bits are all that x1..x(k-1) can convey. Otherwise replace the a forward and b backward wires by a 2^b forward ones: Alice (module k-1) sends her whole response table A(b) for every possible b, and Bob (module k) finds the unique consistent (a, b) himself."),
    ("example", 13, "Three-in-a-row on a circular necklace (eq. (32)) via modules carrying (u, v, w) forward and (y, z) back (eqs. (33)-(34), exercise 45): ak <= 3, bk <= 2, so B(f) <= 2^12 n = 4096n; actually B(f) < 9n (exercise 46).", "B(three-in-a-row), n=12 below 9n"),
  ],
  rel=[("analyses", "binary-decision-diagram", 12)],
  fac=[("msc2020", "68Q06", "relatedMatch"), ("msc2020", "94C11", "relatedMatch")])

C("theorem-7-1-4u", "Theorem U (worst-case BDD size)", "theorem",
  "Every n-variable Boolean function has B(f) <= U_n = 2 + sum_{k<n} min(2^k, 2^(2^(n-k)) - 2^(2^(n-k-1))) = 2^(n - lambda(n - lambda n)) + 2^(2^(lambda(n - lambda n))) - 1, and the bound is attained for every n; U_n is between about 2^n/n and 2 x 2^n/n.",
  content=[
    ("theorem", 32, "B(f) <= U_n with U_n = 2 + sum_{k=0}^{n-1} min(2^k, 2^(2^(n-k)) - 2^(2^(n-k-1))) = 2^(n - lambda(n - lambda n)) + 2^(2^(lambda(n - lambda n))) - 1 (eq. (79), lambda = floor of lg); explicit fn with B(fn) = Un exist for all n (exercise 110).", "sum form equals closed form"),
    ("proof", 31, "Level k has at most 2^k nodes (two branches each) and at most the number of beads of order n-k; summing the smaller bound gives Un; a truth table containing every 8-bit byte once (eq. (78)) attains U_11 = 511 since all short beads appear and all longer subtables are beads.", "U_11"),
    ("formula", 32, "Replacing lambda by lg gives 2^n/(n - lg n) + 2^n/n - 1; Un = un 2^n/n with un between 1 and 2 + O(log n / n); such a BDD needs at most about 2^(n+2) bits, four times the truth table."),
    ("data", 32, "The average case is nearly the worst case: see the average profile (80)-(81)."),
  ],
  rel=[("analyses", "binary-decision-diagram", 32), ("requires", "bdd-profile", 31)],
  fac=[("msc2020", "68Q17", "relatedMatch"), ("msc2020", "06E30", "relatedMatch")])

C("theorem-7-1-4b", "Theorem B (Bryant: hidden weighted bit needs exponential BDDs)", "theorem",
  "For every ordering pi, B(h_n^pi) > 2^floor(n/5): the hidden weighted bit function has no polynomial-size BDD.",
  content=[
    ("theorem", 35, "B(h_n^pi) > 2^(floor(n/5)) for all permutations pi."),
    ("proof", 35, "Two subfunctions are equal iff their slates are; the number of slates for given k, n and s is a sum of binomial coefficients (eq. (97), exercise 123). Take k = floor(3n/5) + 1 and two offsets s = k - ceil(n/2), s' = floor(n/2) + 1; the free-index counts w and w' satisfy w + w' >= ceil(2n/5) + 1, so one exceeds floor(n/5) and qk > 2^(floor(n/5) - 1); conclude by B >= 2qk - 1 (eq. (85))."),
    ("history", 33, "R. E. Bryant, IEEE Trans. C-40 (1991), 208-210."),
  ],
  rel=[("analyses", "hidden-weighted-bit-function", 35), ("requires", "bdd-profile", 36)],
  fac=[("msc2020", "68Q17", "relatedMatch"), ("msc2020", "06E30", "relatedMatch")])

C("theorem-7-1-4k", "Theorem K (permutation-matrix function needs large BDDs)", "theorem",
  "For every ordering, the BDD of P_m (true iff an m x m 0-1 matrix is a permutation matrix) has more than m 2^(m-1) branch nodes; the bound is within a factor of 4 of the truth since B(P_m) < m 2^(m+1).",
  aliases=["permutation function P_m"],
  content=[
    ("definition", 36, "P_m(x1..x(m^2)) = AND over rows of S1(row) AND AND over columns of S1(column), with x((i-1)m+j) in row i, column j."),
    ("theorem", 36, "B(P_m^pi) > m 2^(m-1) for all permutations pi."),
    ("proof", 36, "Each of the m! solutions tests every variable on its path; let vk(x) be where the path takes its kth HI branch. If paths of x and x' share such a node, splicing them gives another solution, so the node has the same k and the same set of earlier (row, column) pairs (eq. (99)). Colouring nodes by k, at most (k-1)!(m-k)! solutions use a node of colour k, so at least m!/((k-1)!(m-k)!) = k C(m, k) nodes have colour k; summing over k gives m 2^(m-1). After Wegener, Branching Programs and BDDs, Theorem 4.12.3. Knuth's errata for the printed Fascicle 1 restate (99) as equality of the row sets and of the column sets separately, and the spliced vector is a solution of P_m^pi.", None, (448, "106")),
    ("data", 36, "B(P_m) < m 2^(m+1) (exercise 184); B(P20) = 38,797,317 for a function of 400 variables, growth exponential in sqrt(n) only.", "m 2^{m-1} < B(P_3) - 2"),
  ],
  rel=[("analyses", "binary-decision-diagram", 36)],
  fac=[("msc2020", "68Q17", "relatedMatch"), ("msc2020", "05A05", "relatedMatch")])

C("theorem-7-1-4j-plus", "Theorem J+ (jump-up at most doubles a BDD base)", "theorem",
  "Moving one variable to the top of the order (k - 1 adjacent swaps) leaves a BDD base of m functions with fewer than m + 2B nodes, no worse than a single swap.",
  content=[
    ("theorem", 40, "After a jump-up, B(f1^pi, ..., fm^pi) < m + 2B(f1, ..., fm)."),
    ("proof", 40, "The extended truth table a1 a2 ... a(2^k) of a source becomes a1 a3 ... a(2^k - 1) a2 a4 ... a(2^k) (a sheep-and-goats permutation, 7.1.3-(81)); each new bead on level j comes from a bead on level j-1 and each old bead spawns at most two half-size beads, so b0' <= m, bj' <= 2b(j-1) for j < k, and lower levels are unchanged."),
    ("history", 41, "B. Bollig, M. Lobbing and I. Wegener, Information Processing Letters 59 (1996), 233-239."),
  ],
  rel=[("analyses", "bdd-level-swap", 40)],
  fac=[("msc2020", "68Q25", "relatedMatch"), ("msc2020", "68P05", "relatedMatch")])

C("theorem-7-1-4j-minus", "Theorem J- (jump-down can square a BDD base)", "theorem",
  "Moving the top variable down k - 1 levels leaves fewer than B^2 nodes, and nearly quadratic growth does occur; consequently a jump-up can shrink a base to about its square root while a jump-down cannot shrink it below about half.",
  content=[
    ("theorem", 40, "After a jump-down, B(f1^pi, ..., fm^pi) < B(f1, ..., fm)^2."),
    ("proof", 40, "The extended truth table becomes the zipper of its halves, a1 a(2^(k-1)+1) a2 a(2^(k-1)+2) ... (7.1.3-(76)); each new bead is identified with an ordered pair of old subfunctions, as in melding (e.g. 12345678 -> 15263748, bead 1526 = meld of 12 and 56)."),
    ("example", 41, "f = x1 ? M_m(x2..x(m+1); x(2m+2)..xn) : M_m(x(m+2)..x(2m+1); NOT x(2m+2)..NOT xn), n = 1 + 2m + 2^m (eq. (103), complements read on the page image): a jump-down of 2m levels turns B(f) = 4n - 8m - 3 into B(f^pi) = 2n^2 - 8m(n - m) - 2(n - 2m) + 1, which the draft calls approximately (1/2)B(f)^2."),
    ("history", 41, "Bollig, Lobbing and Wegener (1996); see also exercise 149."),
  ],
  rel=[("analyses", "bdd-level-swap", 40), ("requires", "bdd-melding", 40)],
  fac=[("msc2020", "68Q25", "relatedMatch"), ("msc2020", "68P05", "relatedMatch")])

C("theorem-7-1-4w", "Theorem W (optimal orderings of read-once functions keep subformulas contiguous)", "theorem",
  "If f = g(x1..xk) o h(x(k+1)..xn) is read-once, some ordering minimises both B(f^pi) and B(f^pi, f-bar^pi) and places x1..xk entirely first or entirely last; with (112)-(113) this yields optimum orderings in O(n).",
  content=[
    ("theorem", 44, "For read-once f = g(x1..xk) o h(x(k+1)..xn) there is a permutation pi minimising B(f^pi) and B(f^pi, f-bar^pi) simultaneously in which {x1, ..., xk} occur either first or last."),
    ("proof", 45, "From any pi form the 'unshuffled' sigma that keeps the relative order within {1..k} and within {k+1..n} but puts one group first; exercise 166 shows B(f^sigma) <= B(f^pi) and B(f^sigma, f-bar^sigma) <= B(f^pi, f-bar^pi) in the appropriate cases."),
    ("history", 44, "M. Sauerhoff, I. Wegener and R. Werchner."),
  ],
  rel=[("analyses", "read-once-function", 44)],
  fac=[("msc2020", "06E30", "relatedMatch"), ("msc2020", "68Q25", "relatedMatch")])

C("theorem-7-1-4x", "Theorem X (Woelfel: the middle bit of multiplication needs exponential BDDs)", "theorem",
  "There is a constant multiplier a for which every BDD of the middle product bit Z_{n,a}(x) (the middle bit of x times a) has Bmin(Z_{n,a}) > (5/288) 2^(floor(n/2)) - 2; Theorem Y shows this is tight up to a constant factor.",
  content=[
    ("definition", 45, "For (x_m..x1)_2 x (y_n..y1)_2 = (z_(m+n)..z1)_2, Z_k(x1..xk, y1..yk) is the middle bit of the k x k product; Z_{n,a}(x) = Z_n(x, a) fixes the second operand."),
    ("theorem", 45, "There is a constant a = (an..a1)_2 such that Bmin(Z_{n,a}) > (5/288) 2^(floor(n/2)) - 2 (constant read on the page image)."),
    ("proof", 45, "Assume n = 2t. After t branches of a BDD with ordering pi, split x into known bits q = x & mask and unknown p; the subfunctions are f_q(p) = ((pa + qa) >> (n-1)) & 1 for the 2^t values of q (eq. (119)), with P and Q the sets of possible p and q (eq. (118)); Z_{2t+1, 2a} = Z_{2t, a} reduces odd n to even; one shows a large set of q whose subfunctions pairwise differ (eq. (120), exercise 176). P. Woelfel, J. Computer and System Sci. 71 (2005), 520-534."),
    ("data", 47, "Bmin(Z_n) for n = 1..12: 4, 8, 14, 31, 63, 136, 315, 756, 1717, 4026, 9654, 21931, close to 2^(6n/5) (2, 5, 12, 28, 64, 147, 338, 776, 1783, 4096, 9410, 21619); exercise 179 [M47] asks whether Bmin(Z_n) = Theta(2^(6n/5)). Tables 1-2 give best and worst orderings for Z8, Z12 and all bits.", "Bmin(Z_4)"),
  ],
  rel=[("analyses", "binary-decision-diagram", 45)],
  fac=[("msc2020", "68Q17", "relatedMatch"), ("msc2020", "68Q06", "relatedMatch")])

C("theorem-7-1-4a", "Theorem A (Amano-Maruoka upper bound for the middle bit)", "theorem",
  "With the operands' bits interleaved, the middle bit of an n x n product has B(f) <= Q(f) < (19/7) 2^(ceil(6n/5)), via a QDD that remembers only three (n-k)-bit residues at level 2k.",
  content=[
    ("theorem", 46, "For f(x1..x2n) = Z_n(x1, x3, ..., x(2n-1), x2, x4, ..., x2n): B(f) <= Q(f) < (19/7) 2^(ceil(6n/5)) (eq. (121), constant read on the page image)."),
    ("proof", 46, "Write x = 2^k xh + xl, y = 2^k yh + yl with the low k bits known; for k >= n/2 the middle bit is fixed by the sum of xh yl mod 2^(n-k), xl yh mod 2^(n-k) and (xl yl >> k) mod 2^(n-k), so level 2k of the QDD remembers 3n - 3k bits: q(2k) <= 2^(3n-3k); combined with qk <= 2^k (exercise 177)."),
    ("history", 46, "K. Amano and A. Maruoka, Discrete Applied Math. 155 (2007), 1224-1232."),
  ],
  rel=[("analyses", "binary-decision-diagram", 46), ("requires", "quasi-bdd", 46)],
  fac=[("msc2020", "68Q06", "relatedMatch"), ("msc2020", "68Q25", "relatedMatch")])

C("theorem-7-1-4y", "Theorem Y (any product bit with one constant operand has small BDDs)", "theorem",
  "For every constant (a_m..a1)_2 and every bit position p, the BDD and QDD of bit p of a x (x_n..x1)_2 have fewer than 3 x 2^(n/2) nodes; so Theorem X is tight up to a constant factor.",
  content=[
    ("theorem", 46, "For all constants a and all p, the BDD and QDD of Z^(p)_{m,n}(a1..am, x1..xn) have fewer than 3 x 2^(n/2) nodes (read on the page image)."),
    ("proof", 46, "Exercise 180 shows qk <= 2^(n+1-k); combine with qk <= 2^k."),
  ],
  rel=[("analyses", "binary-decision-diagram", 46), ("requires", "quasi-bdd", 46)],
  fac=[("msc2020", "68Q06", "relatedMatch"), ("msc2020", "68Q25", "relatedMatch")])

C("corollary-7-1-4y", "Corollary Y (BDD base of all product bits)", "theorem",
  "For m <= n, the BDD base of all m + n bits of an m-bit by n-bit product has fewer than 3(m + n) 2^(m + (n+1)/2) nodes, far below the 2^(m+n)-order size typical of m + n random functions of m + n variables.",
  content=[
    ("theorem", 47, "If m <= n, B(Z^(1)_{m,n}, ..., Z^(m+n)_{m,n}) < 3(m + n) 2^(m + (n+1)/2)."),
    ("data", 47, "Empirically Bmax/Bmin is surprisingly small for the full base (Table 2), so all orderings might be roughly equivalent; best orderings for Zn and the full base remain mysterious."),
  ],
  rel=[("requires", "theorem-7-1-4y", 47), ("analyses", "bdd-base", 47)],
  fac=[("msc2020", "68Q06", "relatedMatch")])

C("theorem-7-1-4s", "Theorem S (characterisation of sweet functions)", "theorem",
  "A function depending on x1 is sweet iff its prime implicants are P union (x1 join Q) with P and Q sweet and independent of x1 and every member of P absorbed by some member of Q.",
  content=[
    ("theorem", 54, "A Boolean function that depends on x1 is sweet iff PI(f) = P union (x1 join Q), where P and Q are sweet families independent of x1 and every member of P is absorbed by some member of Q."),
    ("proof", 54, "Exercise 246 (via the recursion (137) for PI and the BDD recursion (136))."),
  ],
  rel=[("proves", "sweet-boolean-function", 54), ("requires", "prime-implicant", 54)],
  fac=[("msc2020", "06E30", "relatedMatch")])

C("corollary-7-1-4s", "Corollary S (graph connectedness functions are sweet)", "theorem",
  "The connectedness function of any graph (true iff the chosen edges connect all vertices) is sweet: its BDD is also the ZDD of its prime implicants, the spanning trees.",
  content=[
    ("theorem", 54, "The connectedness function of any graph is sweet."),
    ("proof", 54, "Prime implicants are the spanning trees; every spanning tree avoiding edge x1 contains a subtree that becomes spanning when x1 is added, and all subfunctions are connectedness functions of smaller graphs; apply Theorem S."),
    ("example", 54, "P3xP3: the Fig. 22 BDD (431 connected subgraphs) is the ZDD of the 192 spanning trees.", "G(z) coefficients z^8..z^12"),
  ],
  rel=[("requires", "theorem-7-1-4s", 54), ("exemplifies", "sweet-boolean-function", 54)],
  fac=[("msc2020", "05C40", "relatedMatch"), ("msc2020", "05C05", "relatedMatch"), ("oeis", "A007341", "relatedMatch")])
