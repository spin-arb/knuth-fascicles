"""Concept condensations for Section 7.2.1.6 (pre-fascicle 4a, revision 15, 28 October 2005).

Authored as data; write_concepts.py checks and writes inventory/concepts/<id>.toml.
Every content statement is our own wording with formulas restated as mathematical facts;
`p` is the draft's printed page; `ev` adds the exercise/answer/equation it rests on.
Statements marked R are also re-checked by tools/reproduce.py (see LOG.md).
"""

SEC = "pf4a:7.2.1.6"


def c(kind, text, p, ev=""):
    return {"kind": kind, "text": text, "p": p, "ev": ev}


def r(rel, to, ev):
    return {"rel": rel, "to": to, "ev": ev}


def f(scheme, code, match):
    return {"scheme": scheme, "code": code, "match": match}


CCS = {
    "enum": "10002950.10003624.10003625.10003632",
    "comb-alg": "10002950.10003624.10003625.10003628",
    "genfun": "10002950.10003624.10003625.10003629",
    "comb-prob": "10002950.10003624.10003625.10003626",
    "trees": "10002950.10003624.10003633.10003634",
    "graph-enum": "10002950.10003624.10003633.10003641",
    "graph-alg": "10002950.10003624.10003633.10010917",
    "paths": "10002950.10003624.10003633.10003640",
    "spectra": "10002950.10003624.10003633.10003645",
    "random-struct": "10003752.10010061.10010064",
    "ds": "10003752.10003809.10010031",
    "bool-learn": "10003752.10010070.10010071.10010073",
    "markov": "10002950.10003648.10003700.10003701",
}

RECORDS = [
    # ------------------------------------------------------------------ objects
    dict(
        id="nested-parentheses", label="Strings of nested parentheses and their encodings",
        aliases=["properly nested parentheses", "Dyck words", "balanced parentheses", "Catalan objects"],
        type="mathematical-object",
        summary="A string a1...a2n with n left and n right parentheses in which the kth '(' precedes the kth ')'; 7.2.1.6 uses it as the master encoding of forests and binary trees and gives five equivalent integer encodings (d, z, p, c and matchings) that all run through C_n values.",
        content=[
            c("definition", "a1...a2n is properly nested iff it has n of each parenthesis and the kth '(' precedes the kth ')' for 1 <= k <= n; with ')' < '(' the lexicographic listing is Algorithm P's order.", 2),
            c("construction", "Forest view: a worm crawling round the forest's periphery writes '(' on passing a node's left edge and ')' on its right edge, so the nodes are the matched pairs, preorder sorts pairs by their '(' and postorder by their ')'.", 1, "eqs. (1)-(3)"),
            c("formula", "Run-length code: the string is ( )^{d1} ( )^{d2} ... ( )^{dn}, each kth '(' followed by d_k right parentheses, with d1+...+dk >= k for 1 <= k < n and d1+...+dn = n; index code z1...zn (positions of the '('s) is an n-combination of {1..2n} with z_{k-1} < zk < 2k (z0 = 0), and dk = z_{k+1} - zk - 1.", 3, "eqs. (6)-(9)"),
            c("formula", "Permutation code p1...pn: the kth ')' matches the pk-th '(' (the kth node in postorder is the pk-th in preorder); its inversion table c1...cn has c1 = 0, 0 <= c_{k+1} <= ck + 1, and ck = 2k - 1 - zk is the depth (level) of the kth node in preorder.", 4, "eqs. (10)-(11); exercise 3 p.31"),
            c("example", "Table 1 lists all 14 strings for n = 4 with their forests, binary trees, d, z, p, c codes and noncrossing handshake matchings of 2n people round a table.", 2, "Table 1"),
            c("definition", "Exercise 60 extends to balanced strings (equal counts, not necessarily nested): each factors uniquely into atoms (a') and co-atoms (reversed atoms); the defect is half the total co-atom length and equals the number of k for which the kth ')' precedes the kth '('.", 38, "exercise 60 p.38"),
        ],
        relations=[
            r("counts", "catalan-number", "pf4a p.10 eq. (15): Algorithms P, B, N, L each output C_n objects"),
            r("requires", "combination", "pf4a p.3 eq. (8): z1...zn is a constrained n-combination of {1..2n}"),
            r("requires", "forest-binary-tree-correspondence", "pf4a pp.1-2 eqs. (2), (4)"),
        ],
        facets=[f("msc2020", "05A15", "relatedMatch"), f("msc2020", "68R05", "broadMatch"),
                f("acm-ccs-2012", CCS["enum"], "relatedMatch"), f("oeis", "A000108", "relatedMatch"),
                f("wikidata", "Q1268618", "closeMatch"), f("wikipedia", "en:Dyck language", "closeMatch")],
    ),
    dict(
        id="catalan-number", label="Catalan numbers C_n", aliases=["C_n", "Catalan sequence"], type="sequence",
        summary="C_n = binom(2n,n)/(n+1), the number of n-node forests, n-node binary trees and nested strings of n parenthesis pairs; 7.2.1.6 recalls its generating function and asymptotics and uses them to analyse every generator in the section.",
        content=[
            c("formula", "C_n = binom(2n,n)/(n+1) = binom(2n,n) - binom(2n,n-1); values 1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796, 58786, 208012, 742900 for n = 0..13 (proved earlier as Eq. 2.3.4.4-(14)).", 10, "eq. (15)"),
            c("formula", "C_n = 4^n/(sqrt(pi) n^{3/2}) (1 - 9/(8n) + 145/(128n^2) - 1155/(1024n^3) + 36939/(32768n^4) + O(n^-5)); hence C_{n-k}/C_n = 4^-k (1 + 3k/(2n) + O(k^2/n^2)) for |k| <= n/2, and C_{n-1}/C_n = (n+1)/(4n-2) exactly.", 10, "eqs. (16)-(17); R: remainder times n^5 stays near -1.13 for n = 50, 100, 1000"),
            c("formula", "C(z) = sum C_n z^n = (1 - sqrt(1-4z))/(2z), and [z^n] C(z)^r = r/(n+r) binom(2n+r-1,n) = binom(2n+r-1,n) - binom(2n+r-1,n-1).", 10, "eqs. (18)-(19)"),
            c("formula", "C_{n-1} + C_{n-2} + ... + C_1 = (C_n/3)(1 + 2/n + O(n^-2)); this partial-sum ratio is what makes the inner loops of Algorithms P and B constant on average.", 10, "eq. (20); R"),
            c("theorem", "Exercise 40: the ballot number C_pq is odd iff p & (q+1) = 0 (no common 1-bits), so C_n is odd iff n+1 is a power of 2.", 36, "exercise 40 p.36; answer 40"),
            c("construction", "Three bijective proofs (exercises 60-62) map 2n-bit strings n+1-to-1, 2n+1-letter strings 2n+1-to-1, and bit strings with n-1 ones n-to-1 onto nested strings, so C_n = binom(2n,n)/(n+1) = binom(2n+1,n)/(2n+1) = binom(2n,n-1)/n (n = 4: 14 = 70/5 = 126/9 = 56/4).", 16),
            c("history", "Named after Eugene Catalan's papers in Journal de math. 3 (1838) and 4 (1839).", 10),
        ],
        relations=[r("specialises", "ballot-number", "pf4a p.11: C_n = C_nn on the diagonal of (22)")],
        facets=[f("msc2020", "05A15", "broadMatch"), f("msc2020", "11B83", "broadMatch"), f("msc2020", "05A16", "relatedMatch"),
                f("acm-ccs-2012", CCS["enum"], "broadMatch"), f("oeis", "A000108", "exactMatch"),
                f("wikidata", "Q270513", "exactMatch"), f("wikipedia", "en:Catalan number", "exactMatch")],
    ),
    dict(
        id="ballot-number", label="Ballot numbers C_pq (Catalan triangle)", aliases=["Catalan triangle", "C_pq"], type="sequence",
        summary="C_pq counts parenthesis strings with p '(' and q ')' that complete to nested strings, i.e. lattice paths from (p,q) to (0,0) staying in p <= q; it organises Algorithm P's recursion, unranking, random generation and the Christmas tree pattern's row counts.",
        content=[
            c("formula", "C_pq = C_p(q-1) + C_(p-1)q for 0 <= p <= q != 0, C_00 = 1, and C_pq = 0 if p < 0 or p > q; closed form C_pq = (q-p+1)/(q+1) binom(p+q,p) = binom(p+q,p) - binom(p+q,p-1) = [z^p] C(z)^{q-p+1}.", 11, "eqs. (21), (23), (24)"),
            c("data", "Rows of the triangle (22): 1; 1 1; 1 2 2; 1 3 5 5; 1 4 9 14 14; 1 5 14 28 42 42; 1 6 20 48 90 132 132; each entry is the sum of its neighbours above and to the left and the diagonal is C_n.", 11, "eq. (22)"),
            c("definition", "Ballot interpretation (de Moivre, 1711): sequences of p+q ballots whose running tally never favours the candidate with p votes over the one with q votes; equivalently C_pq is the number of paths from node pq to node 00 in the infinite digraph (28), '(' a step left and ')' a step up.", 11, "eq. (28) p.12"),
            c("formula", "Recursion-tree identity: node pq of Algorithm P's recursion tree has C_pq leaves and occurs C_(n-q)(n-1-p) times on level n-1-p, so sum_q C_(n-q)(n-1-p) C_pq = C_n for 0 <= p < n.", 11, "eqs. (25)-(27)"),
            c("formula", "Generalized Catalan polynomials (exercise 46): C_pq(x) = C_p(q-1)(x) + x^{q-p} C_(p-1)q(x); at x = -1 they measure the imbalance of a bipartite transposition graph, which forbids a perfect Gray code for nested strings when n >= 5 is odd (exercise 48, Ruskey-Proskurowski).", 36, "exercises 46, 48 p.36-37; answer 48"),
        ],
        relations=[r("counts", "nested-parentheses", "pf4a p.11: C_pq = |A_pq|, the strings of (5)")],
        facets=[f("msc2020", "05A15", "broadMatch"), f("msc2020", "05A10", "relatedMatch"),
                f("acm-ccs-2012", CCS["enum"], "broadMatch"), f("oeis", "A009766", "exactMatch"),
                f("wikidata", "Q5051208", "exactMatch"), f("wikipedia", "en:Catalan's triangle", "exactMatch"),
                f("wikidata", "Q2253746", "relatedMatch"), f("wikipedia", "en:Bertrand's ballot theorem", "relatedMatch")],
    ),
    dict(
        id="forest-binary-tree-correspondence", label="Natural correspondence between forests and binary trees",
        aliases=["left-child/right-sibling representation", "rotation correspondence"], type="technique",
        summary="The bijection of Section 2.3.2 between n-node ordered forests and n-node binary trees (left link = leftmost child, right link = right sibling) on which 7.2.1.6 builds; the section adds conjugate, transpose and dual operations and alternative link conventions that make different generators natural.",
        content=[
            c("definition", "Binary tree of a forest: node x's left subtree is its leftmost child (or an external node if childless), its right subtree its right sibling (external if rightmost); the forest's roots are siblings and the leftmost root is the binary tree's root. Forest preorder = binary-tree preorder, forest postorder = binary-tree symmetric order (inorder).", 1, "eq. (4)"),
            c("definition", "Exercises 11-12: the conjugate F^R mirrors the forest left-to-right; the transpose F^T swaps left and right links of its binary tree; repeated conjugation/transposition partitions forests into cognate classes (exercise 18).", 31, "exercises 11, 12, 18 p.31-32"),
            c("construction", "Alternative linking by left sibling and rightmost child (exercise 2.3.2-5) turns forest preorder into binary-tree inorder; in that view the scope coordinates s_j are right-subtree sizes and the colex forest of Algorithm P corresponds to Algorithm B's preorder links, which explains B's validity (Table 2 last column; exercise 19).", 5, "Table 2; exercise 19 p.32"),
            c("formula", "Per-node encodings used with preorder labelling: e_k = number of children, s_k = number of descendants (size of k's left binary subtree); s_k + 1 is the SCOPE link length of 2.3.3-(5); c_k = depth. Exercise 9: c_k = [s1 >= k-1] + [s2 >= k-2] + ... + [s_{k-1} >= 1].", 4, "Table 2; exercise 9 p.31"),
            c("construction", "Exercise 33: a single permutation sigma of {1..n} encodes both link fields of a binary tree in symmetric order (left link = sigma k when sigma k < k, right link = sigma k when sigma k > k); for left-sibling/right-child form its cycles are the families of the forest.", 36, "exercise 33 p.36; answer 33"),
        ],
        relations=[r("requires", "nested-parentheses", "pf4a pp.0-2: (1) -> (2) -> (4)")],
        facets=[f("msc2020", "05C05", "broadMatch"), f("msc2020", "68P05", "relatedMatch"),
                f("acm-ccs-2012", CCS["trees"], "broadMatch"),
                f("wikidata", "Q10854318", "closeMatch"), f("wikipedia", "en:Left-child right-sibling binary tree", "closeMatch"),
                f("wikidata", "Q380172", "relatedMatch"), f("wikipedia", "en:Binary tree", "relatedMatch")],
    ),
    dict(
        id="worm-walk", label="Worm walk (depth sequence) of a forest", aliases=["outline of a forest", "Dyck path"], type="mathematical-object",
        summary="The sequence w0...w2n of a worm's depth while it crawls round a forest (+1 at each '(', -1 at each ')'); its plot is the forest's outline, a lattice path that tends to a Brownian excursion, and its statistics give the shape of a random forest.",
        content=[
            c("definition", "w0 = 0, w_m = w_{m-1} + 1 if a_m = '(' and w_{m-1} - 1 if a_m = ')'; nested iff all w_m >= 0 and w_2n = 0. Example (1)-(2) has w = 0121012321234345432321232343210. The outline is the path through (m, w_m).", 13, "exercise 10 p.31"),
            c("formula", "Pr(w_2m = 2k) = C_(m-k)(m+k) C_(n-m-k)(n-m+k) / C_n ~ (2k+1)^2/(sqrt(pi) (theta(1-theta)n)^{3/2}) e^{-k^2/(theta(1-theta)n)} (1 + O((k+1)/n) + O(k^3/n^2)) for m = theta n, 0 < theta < 1.", 14, "eq. (29)"),
            c("formula", "E w_2m = (4m(n-m)+n) binom(2m,m) binom(2n-2m,n-m) / (n binom(2n,n)) - 1 = 4 sqrt(theta(1-theta)n/pi) - 1 + O(n^-1/2); plotted for n = 50 in Fig. 36 (a random 50-node forest is a half-ellipse-like hump).", 14, "eq. (30); exercise 57 p.37"),
            c("theorem", "As n grows, the normalised worm walk approaches the Brownian excursion (references Levy 1948, Louchard 1984/1986, Aldous 1998, Warren 1999, Marckert 2004).", 14),
            c("construction", "Algorithm W samples it directly: at state (p,q) in digraph (28) with p remaining '(' and q remaining ')', step up with probability (q+1)(q-p)/((q+p)(q-p+1)); there q+p = 2n+1-m and q-p = w_{m-1}.", 13),
        ],
        relations=[r("requires", "nested-parentheses", "pf4a p.13"), r("requires", "ballot-number", "pf4a p.13-14: probabilities from C_pq")],
        facets=[f("msc2020", "60C05", "broadMatch"), f("msc2020", "05A16", "relatedMatch"), f("msc2020", "60J65", "relatedMatch"),
                f("acm-ccs-2012", CCS["comb-prob"], "relatedMatch"),
                f("wikidata", "Q4976524", "relatedMatch"), f("wikipedia", "en:Brownian excursion", "relatedMatch"),
                f("wikidata", "Q18888837", "broadMatch"), f("wikipedia", "en:Lattice path", "broadMatch")],
    ),
    dict(
        id="tree-rotation", label="Rotation of binary trees", aliases=["left rotation", "right rotation"], type="technique",
        summary="The local restructuring (A(alpha,beta),gamma) <-> (alpha,B(beta,gamma)) of a binary tree, which changes three links, preserves symmetric order (forest postorder), corresponds to one application of the associative law, and is the step of Algorithm L's Gray code and the covering relation of the Tamari lattice.",
        content=[
            c("definition", "Left rotation at A, whose right child is B: B takes A's place, A becomes B's left child and B's former left subtree beta becomes A's right subtree; in the forest, node A becomes the leftmost child of its right sibling. Right rotation is the inverse: the leftmost child of B becomes its left sibling.", 7, "eqs. (12)-(13)"),
            c("invariant", "Only three links change (A's right link, B's left link, and the pointer from above); symmetric order of the binary tree and postorder of the forest are preserved; the move is the associative law (alpha beta) gamma = alpha (beta gamma) inside a formula.", 7, "eq. (14)"),
            c("theorem", "Exercise 27(b): F' covers F in the Tamari lattice iff F arises from F' by one rotation (in the left-sibling/right-child representation a left rotation lowers exactly one scope coordinate by the least possible amount).", 52, "answer 27 p.52"),
            c("history", "The balanced-search-tree rotations of Section 6.2.3; the Gray code by rotations is due to J. M. Lucas, D. Roelants van Baronaigien and F. Ruskey, J. Algorithms 15 (1993).", 7),
        ],
        relations=[r("applied-to", "tamari-lattice", "pf4a answer 27(b) p.52: covering = rotation")],
        facets=[f("msc2020", "68P05", "broadMatch"), f("msc2020", "05C05", "relatedMatch"),
                f("acm-ccs-2012", CCS["ds"], "relatedMatch"),
                f("wikidata", "Q541347", "exactMatch"), f("wikipedia", "en:Tree rotation", "exactMatch")],
    ),
    dict(
        id="tamari-lattice", label="Tamari lattice of forests (and the associahedron)", aliases=["associahedron", "rotation lattice"], type="mathematical-object",
        summary="Order n-node forests by F <= F' iff every node (in preorder) has at least as many descendants in F' as in F; this is a lattice whose meet is the componentwise minimum of scope coordinates and whose covering moves are rotations; its covering graph is the associahedron.",
        content=[
            c("definition", "F <= F' iff s_j <= s'_j for 1 <= j <= n, where s_j counts the descendants of the jth node in preorder (scope coordinates, Table 2). Fig. 40 draws order 4 with depth codes and scope codes.", 34, "exercise 27 p.34; Fig. 40"),
            c("theorem", "Meet: the componentwise minimum of two valid scope sequences is again valid and is the greatest lower bound F meet F'; the join is (F^D meet F'^D)^D through the dual forests, because dualization preserves covering and exchanges left with right; exercise 32 derives the semidistributive laws.", 34, "exercises 27, 32 pp.34-36"),
            c("theorem", "Covering is exactly one rotation (exercise 27(b)); the covering graph is called the associahedron, and the order-4 picture looks like three squares and six regular pentagons but cannot be realised that way (exercise 29: the 4-edged faces are not planar squares).", 35, "exercise 29 p.35; answer 29"),
            c("data", "The number of maximal chains in Tamari lattices has no known formula; the answer to exercise 34 lists 1, 1, 2, 9, 98, 2981, 340549, ...", 55, "answer 34 p.55"),
        ],
        relations=[r("requires", "forest-binary-tree-correspondence", "pf4a exercise 27 p.34"), r("requires", "tree-rotation", "pf4a answer 27 p.52")],
        facets=[f("msc2020", "06B05", "broadMatch"), f("msc2020", "05C05", "relatedMatch"), f("msc2020", "52B05", "relatedMatch"),
                f("wikidata", "Q7680890", "exactMatch"), f("wikipedia", "en:Tamari lattice", "exactMatch"),
                f("wikidata", "Q4809117", "relatedMatch"), f("wikipedia", "en:Associahedron", "relatedMatch")],
    ),
    dict(
        id="kreweras-lattice", label="Kreweras lattice of forests (noncrossing partitions)", aliases=["coalescence order"], type="mathematical-object",
        summary="Order n-node forests by 'F coalesces F'' (nodes that are siblings in F' are siblings in F); sibling classes are exactly the noncrossing partitions of {1..n}, so this is the noncrossing-partition lattice, whose maximal chains count factorizations of an n-cycle.",
        content=[
            c("definition", "With nodes numbered in preorder, F < F' iff j and k are siblings in F whenever they are siblings in F'. In depth code c1...cn, j < k are siblings iff c_j = c_k <= c_{j+1}, ..., c_{k-1}.", 33, "exercise 26 p.33; Fig. 39"),
            c("theorem", "A partition of {1..n} is the sibling partition of some preorder-labelled forest iff it is noncrossing; the forest is unique, and its depth code follows from the partition's restricted growth string (answer 26(a)). The greatest common refinement of two noncrossing partitions is noncrossing, giving the lattice meet.", 51, "answer 26 p.51"),
            c("theorem", "Exercise 33(d,e): F' covers F iff sigma(F') = (j k) sigma(F) for siblings j, k of F (sigma the permutation representation), so maximal chains correspond to factorizations of an n-cycle into n-1 transpositions ; answer 33(e) solves the recurrence q_n = sum_l (n-l) binom(n-2,l-1) q_l q_{n-l} to q_n = n^{n-2}.", 36, "exercise 33 p.36; answer 33"),
        ],
        relations=[r("requires", "restricted-growth-string", "pf4a answer 26(a) p.52"), r("requires", "set-partition", "pf4a exercise 26 p.34")],
        facets=[f("msc2020", "06A07", "broadMatch"), f("msc2020", "05A18", "relatedMatch"),
                f("wikidata", "Q7049245", "closeMatch"), f("wikipedia", "en:Noncrossing partition", "closeMatch")],
    ),
    dict(
        id="stanley-lattice", label="Stanley lattice of forests", aliases=["depth-coordinate order"], type="mathematical-object",
        summary="Order n-node forests by componentwise comparison of depth codes c1...cn; meet and join are componentwise min and max, the lattice is distributive, and its maximal chains are counted by standard Young tableaux of staircase shape.",
        content=[
            c("definition", "F <= F' iff c_j <= c'_j for all j (c the preorder depth code); valid codes are exactly c1 = 0 and c_j <= c_{j-1} + 1.", 34, "exercise 28 p.34; answer 28; Fig. 41"),
            c("theorem", "Meet and join are min(c_j, c'_j) and max(c_j, c'_j) componentwise, so the order is a distributive lattice; its elements are the order ideals of a triangular grid poset with sides n-2 (answer 28).", 34, "exercise 28 p.34; answer 28"),
            c("theorem", "Exercise 34 (R. P. Stanley): the number of maximal chains is (n(n-1)/2)! / (1^{n-1} 3^{n-2} ... (2n-5)^2 (2n-3)^1), because each bottom-to-top covering path is a Young tableau of staircase shape (n-1, n-2, ..., 1) and the hook formula applies.", 36, "exercise 34 p.36; answer 34"),
        ],
        relations=[r("requires", "nested-parentheses", "pf4a eq. (10)-(11): depth codes c")],
        facets=[f("msc2020", "06D05", "broadMatch"), f("msc2020", "06A07", "relatedMatch")],
    ),
    dict(
        id="random-binary-tree", label="Uniformly random binary trees and forests: shape", aliases=["random Catalan tree", "shape of a random binary tree"], type="mathematical-object",
        summary="Uniform distribution on the C_n n-node binary trees (or forests); 7.2.1.6 measures the average depth of each node by position and concludes that a random binary tree is on average the lower half of an ellipse n wide and 4 sqrt(n/pi) deep.",
        content=[
            c("data", "Figs. 37 and 38 superimpose all 50-node binary trees drawn with internal node m (symmetric order) at x = m and external node m at x = m + 0.5; the root is most likely to be node 1 or n and least likely to be floor((n+1)/2) or ceil((n+1)/2).", 15, "Figs. 37-38 (pp.14-15)"),
            c("formula", "Average depth of external node m = theta n is 8 sqrt(theta(1-theta)n/pi) - 1 + O(1/sqrt n); for internal node m the same with -1 replaced by -3 (exact formulas in exercises 58-59).", 15, "eq. (31); exercises 58-59 p.37-38"),
            c("theorem", "Hence the average shape is approximately the lower half of an ellipse n units wide and 4 sqrt(n/pi) levels deep (Ruskey, SIAM J. Algebraic and Discrete Methods 1 (1980)).", 15),
            c("method", "Ways to sample: rank a random N with Algorithm U (poor once C_n is large, n > 32 or so); Algorithm W's worm walk; Remy's growth (Algorithm R) in linked form; or the cycle-lemma conversions of exercises 60-62.", 12, "pp.12-16"),
        ],
        relations=[r("requires", "catalan-number", "pf4a pp.12-15")],
        facets=[f("msc2020", "60C05", "broadMatch"), f("msc2020", "05C05", "relatedMatch"), f("msc2020", "05C80", "relatedMatch"),
                f("acm-ccs-2012", CCS["random-struct"], "relatedMatch"),
                f("wikidata", "Q751292", "closeMatch"), f("wikipedia", "en:Random binary tree", "closeMatch")],
    ),
    dict(
        id="decorated-binary-tree", label="Decorated binary trees (Remy's construction)", aliases=["leaf-labelled extended binary tree"], type="mathematical-object",
        summary="An extended binary tree whose n+1 external nodes carry the labels 0..n; there are (2n)!/n! of them, each obtained in exactly one way by Remy's insertion step, which is why Algorithm R yields uniform random binary trees.",
        content=[
            c("formula", "D_n = (n+1)! C_n = (2n)!/n! = (4n-2) D_{n-1}.", 16, "eq. (32); R: n <= 4"),
            c("construction", "Remy's step: pick any of the 2n-1 nodes x of a decorated tree of order n-1 and replace it by a new internal node whose children are x and a new leaf labelled n, in either order; 4n-2 choices.", 16, "eq. (33)"),
            c("proof", "Each decorated tree of order n has a unique predecessor (strike out leaf n and splice), so the process is a bijection from choice sequences to decorated trees and is uniform; forgetting labels gives uniform plain binary trees.", 16, "eq. (34)"),
            c("history", "J. L. Remy, RAIRO Informatique Theorique 19 (1985), building on Olinde Rodrigues, J. de Math. 3 (1838).", 16),
        ],
        relations=[r("counts", "catalan-number", "pf4a p.16 eq. (32)")],
        facets=[f("msc2020", "05C05", "broadMatch"), f("msc2020", "68W20", "relatedMatch"),
                f("acm-ccs-2012", CCS["random-struct"], "relatedMatch"), f("oeis", "A001813", "exactMatch")],
    ),
    dict(
        id="raney-cycle-lemma", label="Raney's cycle lemma", aliases=["cycle lemma"], type="theorem",
        summary="If b1...bN are nonnegative integers with f = N - (b1+...+bN) > 0, exactly f cyclic shifts are valid preorder degree sequences of forests; this gives combinatorial proofs of Catalan formulas and a way to generate random forests with a prescribed degree distribution.",
        content=[
            c("theorem", "For nonnegative b1...bN with f = N - b1 - ... - bN > 0, exactly f of the cyclic shifts b_{j+1}...b_N b_1...b_j are preorder degree sequences of forests (the property of exercise 20).", 38, "exercise 61 p.38"),
            c("proof", "With c_j = 1 - b_j <= 1 extended periodically and partial sums sigma_j, each level x is first reached at a well-defined index j(x), increasing in x with j(x+f) = j(x)+N; the valid shifts are those by j(x) mod N for x = 1..f.", 62, "answer 61 p.62"),
            c("method", "Random forest with n_j nodes of degree j: shuffle a string with those multiplicities, find the f valid shifts in one left-to-right pass, and choose one uniformly; t-ary trees are the case n0 = (t-1)n+1, n_t = n.", 62, "answer 61(b,c) p.62"),
            c("history", "Alonso, Remy and Schott, Algorithmica 17 (1997), give a more general algorithm; the lemma's history is in answer 2.3.4.4-32.", 62, "answer 61 p.62"),
        ],
        relations=[r("applied-to", "random-binary-tree", "pf4a exercises 60-62 p.15-16, 38")],
        facets=[f("msc2020", "05A19", "broadMatch"), f("msc2020", "05C05", "relatedMatch")],
    ),
    dict(
        id="christmas-tree-pattern", label="Christmas tree pattern", aliases=["symmetric chain decomposition of the Boolean lattice (de Bruijn, van Ebbenhorst Tengbergen, Kruyswijk)"], type="mathematical-object",
        summary="An arrangement of all 2^n bit strings into binom(n,floor(n/2)) centred rows (saturated chains) and n+1 columns (by weight), built by a two-rows-from-one growth rule; it proves Sperner's theorem, underlies Hansel's monotone-function learner, and is described exactly by free parentheses.",
        content=[
            c("construction", "Order 1 is the single row 0 1. Each row s1 s2 ... ss of order n yields two rows of order n+1: s2 0 ... ss 0 (omitted when s = 1) and s1 0, s1 1, s2 1, ..., ss 1.", 17, "eqs. (35)-(36); R: n <= 10"),
            c("theorem", "Every n-bit string occurs once; strings of weight k share column k; consecutive strings in a row differ by turning one 0 into 1 (each row is a saturated chain). Hence there are M_n = binom(n,floor(n/2)) rows, and exactly binom(n,k) - binom(n,k-1) = C_k(n-k) rows of length n+1-2k for 0 <= k <= n/2 (order 8: 1, 7, 20, 28, 14 rows of lengths 9, 7, 5, 3, 1).", 17, "properties (i)-(iii) p.17; p.19; R"),
            c("theorem", "Parenthesis description (Greene-Kleitman 1976): read 1 as '(' and 0 as ')'; any string factors uniquely as alpha0 ) ... alpha_{p-1} ) alpha_p ( alpha_{p+1} ... ( alpha_q with nested alpha's; its row is the chain obtained by turning the q free parentheses from all ')' to all '(' one at a time.", 19, "eqs. (37)-(39)"),
            c("theorem", "The rightmost elements of the rows are in lexicographic order (bottom to top in Table 4) and are exactly the strings with a1 + ... + ak >= k/2 for all k (exercise 77, whose Algorithm X generates them like Algorithm P); for n = 8 the fourteen rows of length 1 correspond to the fourteen nested strings of Table 1.", 19, "exercise 77 p.39; answer 77"),
            c("data", "Table 4 prints the pattern of order 8 (70 rows).", 18, "Table 4"),
            c("theorem", "Further uses in the exercises: strings are concordant under 010 <-> 100 and 101 <-> 110 iff they share a column and lie in rows of equal length (exercise 80); Kleitman's bound that at most M_n 0-1 combinations Ax of unit-length columns lie within 1/2 of any b (exercise 84); Golle's bound of M_n 0-1 vectors in a subspace avoiding the unit vectors (exercise 85).", 40, "exercises 80, 84, 85 p.40"),
            c("history", "de Bruijn, van Ebbenhorst Tengbergen and Kruyswijk, Nieuw Archief voor Wiskunde (2) 23 (1951); the name is from Knuth's ninth Christmas Tree Lecture, December 2002.", 17),
        ],
        relations=[r("requires", "nested-parentheses", "pf4a p.19 eqs. (37)-(39)"), r("counts", "ballot-number", "pf4a p.19: row-length counts are C_k(n-k)")],
        facets=[f("msc2020", "06A07", "broadMatch"), f("msc2020", "05D05", "relatedMatch"),
                f("acm-ccs-2012", CCS["comb-alg"], "relatedMatch"), f("oeis", "A001405", "relatedMatch")],
    ),
    dict(
        id="sperners-theorem", label="Sperner's theorem", aliases=["Sperner's lemma on antichains of subsets"], type="theorem",
        summary="No clutter (antichain of subsets) of {1..n} has more than binom(n,floor(n/2)) members; the Christmas tree pattern proves it at once because a clutter meets each of its M_n chains at most once.",
        content=[
            c("definition", "A clutter (antichain of subsets) is a set C of bit strings with no alpha contained in beta for distinct alpha, beta in C.", 19),
            c("theorem", "|C| <= M_n = binom(n,floor(n/2)) for every clutter on {1..n} (E. Sperner, Math. Zeitschrift 27 (1928)).", 19),
            c("proof", "Each row of the Christmas tree pattern is a chain, so a clutter contains at most one element per row, and there are M_n rows.", 19),
            c("theorem", "Exercise 71 generalises to sets in which comparable members differ in weight by less than t (M_tn), and exercise 81 to biclutters.", 40, "exercises 71, 81 pp.40-41"),
        ],
        relations=[r("requires", "christmas-tree-pattern", "pf4a p.19")],
        facets=[f("msc2020", "05D05", "broadMatch"), f("msc2020", "06A07", "relatedMatch"),
                f("wikidata", "Q2226786", "exactMatch"), f("wikipedia", "en:Sperner's theorem", "exactMatch"),
                f("wikidata", "Q431937", "relatedMatch"), f("wikipedia", "en:Antichain", "relatedMatch")],
    ),
    dict(
        id="monotone-boolean-function", label="Monotone Boolean functions", aliases=["nondecreasing Boolean functions"], type="mathematical-object",
        summary="Boolean functions nondecreasing in every variable; along each Christmas-tree row such a function is a step function, so it is determined by one threshold per row, which Hansel's algorithm finds with at most two evaluations per row and which bounds their number by 3^{M_n}.",
        content=[
            c("theorem", "On any chain sigma1 <= ... <= sigma_s of the Christmas tree pattern, 0 <= f(sigma1) <= ... <= f(sigma_s) <= 1, so each row m has a threshold t(m) with f(sigma) = 1 iff nu(sigma) >= t(r(sigma)), r(sigma) the row of sigma.", 20, "eqs. (40), (43)"),
            c("theorem", "Exercise 83 (G. Hansel): there are at most 3^{M_n} monotone Boolean functions of n variables, since step H4 has at most three outcomes per row (two for rows of size 1); the exact counts are the Dedekind numbers (answer 83 cites exercise 5.3.4-31).", 40, "exercise 83 p.40; answer 83"),
            c("limitation", "Learning lower bound: for the majority-type threshold f(sigma) = [nu(sigma) > n/2] any algorithm must evaluate f in column floor(n/2) of every row and column floor(n/2)+1 of every row longer than 1 (V. K. Korobkov 1965), which makes Algorithm H worst-case optimal.", 21, "eq. (45)"),
        ],
        relations=[r("requires", "christmas-tree-pattern", "pf4a p.20"), r("requires", "sideways-addition", "pf4a p.20 eq. (43): nu(sigma)")],
        facets=[f("msc2020", "06E30", "broadMatch"), f("msc2020", "68Q32", "relatedMatch"),
                f("acm-ccs-2012", CCS["bool-learn"], "relatedMatch"), f("oeis", "A000372", "relatedMatch"),
                f("wikidata", "Q5249753", "relatedMatch"), f("wikipedia", "en:Dedekind number", "relatedMatch")],
    ),
    dict(
        id="oriented-forest", label="Oriented forests and trees (unordered rooted)", aliases=["rooted unordered trees", "parent-pointer forests"], type="mathematical-object",
        summary="Forests in which only the parent relation matters (children unordered), given by parent pointers p1...pn; each has a unique canonical ordered representative (Scoins order: subtree level codes nonincreasing), which Algorithm O enumerates in decreasing lexicographic order.",
        content=[
            c("definition", "An n-node oriented forest is a parent sequence p1...pn (p_j = 0 for roots) whose arcs j -> p_j have no oriented cycles; an oriented tree has one root; n-node oriented forests correspond to (n+1)-node oriented trees by adding a common root 0.", 21),
            c("data", "A_n (oriented trees on n nodes) = 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842, 4766, 12486, 32973 for n = 1..14, with A_n = c alpha^n n^{-3/2} + O(alpha^n n^{-5/2}), alpha ~ 2.9558, c ~ 0.4399; only 9 of the 14 ordered 4-node forests are distinct as oriented forests.", 21, "eq. (46); R: Algorithm O counts n <= 9"),
            c("definition", "Canonical ordered forest (H. I. Scoins 1968): in every family the subtrees' level codes are in nonincreasing lexicographic order; the canonical code is the lexicographically largest over all reorderings (n = 4: 0000, 0100, 0101, 0110, 0111, 0120, 0121, 0122, 0123).", 21),
            c("construction", "Exercise 90: with p1...pn canonical, the edges k - p_k form a free tree; slight changes to Algorithm O restrict to centroid-rooted codes and so list free trees (bicentroidal ones by pairing two canonical forests of size n/2).", 40, "exercise 90 p.40; answer 90"),
        ],
        relations=[r("counts", "catalan-number", "pf4a p.21: ordered forests counted by C_n map onto oriented forests")],
        facets=[f("msc2020", "05C05", "broadMatch"), f("msc2020", "05C30", "relatedMatch"),
                f("acm-ccs-2012", CCS["trees"], "broadMatch"), f("oeis", "A000081", "exactMatch"), f("oeis", "A000055", "relatedMatch"),
                f("wikidata", "Q272735", "broadMatch"), f("wikipedia", "en:Tree (graph theory)", "broadMatch")],
    ),
    dict(
        id="spanning-tree", label="Spanning trees of a graph", aliases=["spanning tree enumeration"], type="mathematical-object",
        summary="Sets of n-1 acyclic edges connecting all n vertices of a (multi)graph; their set obeys the contraction/deletion recursion S(G) = e S(G/e) U S(G\\e), which Feussner (1902) and Smith's revolving-door Algorithm S turn into generators, and their number is given by Laplacian eigenvalues.",
        content=[
            c("definition", "For connected G on n vertices (parallel edges allowed, self-loops excluded), a spanning tree is a set of n-1 edges containing no cycle, equivalently a free tree touching every vertex; a near tree is a cycle-free set of n-2 edges.", 22, "p.23"),
            c("formula", "S(G) = e S(G/e) U S(G\\e): trees through edge e are e plus trees of the contraction G/e; trees avoiding e are trees of the deletion G\\e (W. Feussner, Annalen der Physik (4) 9 (1902)).", 23, "eq. (47)"),
            c("example", "The 4-vertex, 5-edge graph (48) has 8 spanning trees; Smith's order starting from near tree {p,q} lists pqs, pqt, pts, ptr, prs and then rsq, rqt, qts.", 23, "eqs. (48)-(50)"),
            c("formula", "The n-cube has 2^{2^n-n-1} prod_{k=1}^{n} k^{binom(n,k)} spanning trees (D. M. Cvetkovic 1971), e.g. 42,467,328 for n = 4.", 28, "eq. (57); Table 5; R"),
            c("data", "Table 5 counts: K10 10^8; K5,5 390,625; 4x4 grid 100,352; 5x5 grid 557,568,000; 4x4 cylinder 2,558,976; 5x5 cylinder 38,720,000,000; 4x4 torus and 4-cube 42,467,328; a random 16-vertex multigraph 59,933,756; 16 cities 179,678,881.", 29, "Table 5"),
            c("theorem", "Exercise 110: a connected loopless multigraph has more than sqrt((d1-1)...(dn-1)) spanning trees (d_j the degrees).", 43, "exercise 110 p.43"),
        ],
        relations=[r("requires", "matrix-tree-theorem", "pf4a exercises 104-109 pp.42-43")],
        facets=[f("msc2020", "05C05", "broadMatch"), f("msc2020", "05C30", "broadMatch"), f("msc2020", "05C85", "relatedMatch"),
                f("acm-ccs-2012", CCS["trees"], "broadMatch"), f("acm-ccs-2012", CCS["graph-enum"], "relatedMatch"),
                f("oeis", "A006237", "relatedMatch"), f("oeis", "A007341", "relatedMatch"), f("oeis", "A000272", "relatedMatch"),
                f("wikidata", "Q831672", "exactMatch"), f("wikipedia", "en:Spanning tree", "exactMatch"),
                f("wikidata", "Q65067058", "relatedMatch"), f("wikipedia", "en:Deletion–contraction formula", "relatedMatch")],
    ),
    dict(
        id="series-parallel-graph", label="Series-parallel graphs and their decomposition trees", aliases=["two-terminal series-parallel graph"], type="mathematical-object",
        summary="Two-terminal graphs built from single edges by serial and parallel superedges; represented by an alternating serial/parallel tree, their spanning trees and near trees obey simple product rules, so all of them can be listed without contraction or bridge tests (exercise 99 does it as a revolving-door Gray code).",
        content=[
            c("definition", "Between s and t: a single edge, or k >= 2 series-parallel graphs joined in series (t_j = s_{j+1}) or in parallel; requiring serial parts not to be serial and parallel parts not to be parallel makes the decomposition essentially unique, so the graph is a tree with no degree-1 nodes whose leaves are edges and whose levels alternate serial and parallel.", 25, "eqs. (53)-(54) p.26"),
            c("theorem", "Spanning tree of a serial superedge = spanning trees of all parts; its near tree = near tree of one part, spanning trees of the rest. Near tree of a parallel superedge = near trees of all parts; its spanning tree = spanning tree of one part, near trees of the rest. (A near tree here has n-2 cycle-free edges not connecting s to t.)", 26),
            c("formula", "Propagation: with t_p = [p serial], v_p = [config of p is a spanning tree] and designated child d_p, each child q of p has v_q = v_p if q = d_p, else t_p; a leaf is in the config iff v = 1. Example (56) yields spanning tree aceg.", 26, "eqs. (55)-(56)"),
            c("theorem", "Node p is easy when v_p = t_p: its configs are the Cartesian product of its children's; an uneasy node's configs are the union of such products over choices of d_p. At most one child of an uneasy node is easy, and children of an easy node are uneasy or leaves.", 27),
            c("construction", "Exercise 66: Schroder trees (binary trees with coloured right links) correspond to series-parallel graphs, apart from an order on the edges.", 63, "answer 66 p.63"),
        ],
        relations=[r("requires", "spanning-tree", "pf4a pp.25-27")],
        facets=[f("msc2020", "05C75", "broadMatch"), f("msc2020", "94C15", "relatedMatch"),
                f("acm-ccs-2012", CCS["graph-alg"], "relatedMatch"),
                f("wikidata", "Q7454787", "exactMatch"), f("wikipedia", "en:Series–parallel graph", "exactMatch")],
    ),
    dict(
        id="matrix-tree-theorem", label="Matrix tree theorem and graph aspects (Laplacian eigenvalues)", aliases=["Kirchhoff's theorem", "aspects of a graph"], type="theorem",
        summary="With C(G) the degree-minus-adjacency matrix, its eigenvalues ('aspects') 0 = alpha0 <= ... <= alpha_{n-1} give the number of spanning trees as alpha1...alpha_{n-1}/n; product graphs have sum aspects, which explains the 'round' spanning-tree counts of grids, cylinders, tori and cubes.",
        content=[
            c("definition", "Exercise 104: C(G) has entries c_ij = delta_ij d_i - e_ij (e_ij edges between V_i and V_j); its real eigenvalues alpha0 <= ... <= alpha_{n-1} are called the aspects of G.", 42, "exercise 104 p.42"),
            c("theorem", "alpha0 = 0 (C is diagonally dominant, hence positive semidefinite, and C(1,...,1)^T = 0), and c(G) = alpha1 ... alpha_{n-1}/n via the matrix tree theorem; K_n has aspects 0 and n (n-1 times), giving n^{n-2}.", 70, "answer 104 p.70"),
            c("formula", "Exercise 106: the path P_n has aspects 4 sin^2(j pi/(2n)) and the cycle C_n has 4 sin^2(j pi/n) for 0 <= j < n; Cartesian products add aspects, so c(Pm x Pn) = prod_{j=1}^{m-1} prod_{k=1}^{n-1} (4 sin^2(j pi/(2m)) + 4 sin^2(k pi/(2n))), and similarly for cylinders and tori.", 71, "answer 106 p.71; R: reproduces Table 5's grid, cylinder and torus counts"),
            c("theorem", "Exercise 103(d): in the abelian sandpile on a digraph rooted at V0, the number of congruence classes of states equals the number of oriented spanning trees rooted at V0 (directed matrix tree theorem, exercise 2.3.4.2-19).", 42, "exercise 103 p.42"),
        ],
        relations=[r("counts", "spanning-tree", "pf4a exercise 104(b) p.42")],
        facets=[f("msc2020", "05C50", "broadMatch"), f("msc2020", "05C30", "relatedMatch"),
                f("acm-ccs-2012", CCS["spectra"], "relatedMatch"),
                f("wikidata", "Q2226691", "exactMatch"), f("wikipedia", "en:Kirchhoff's theorem", "exactMatch"),
                f("wikidata", "Q772067", "relatedMatch"), f("wikipedia", "en:Laplacian matrix", "relatedMatch")],
    ),
    dict(
        id="abelian-sandpile", label="Abelian sandpile on a digraph", aliases=["sandpile model", "chip firing"], type="mathematical-object",
        summary="Grains on the vertices of a digraph with a sink V0; any vertex holding at least its out-degree topples, sending one grain along each out-arc; avalanches terminate in a stable state independent of toppling order, and the recurrent states are counted by oriented spanning trees.",
        content=[
            c("definition", "Exercise 103: vertices V0..Vn, e_ij arcs, out-degree d_i; if x_i >= d_i for some i >= 1, subtract d_i and add e_ij to each x_j; V0 never topples. A state with all x_i < d_i is stable; a stable state is recurrent if it is the result of stabilising some x with all x_i >= d_i.", 42, "exercise 103 p.42"),
            c("theorem", "Every avalanche terminates, and the final state depends only on the initial state (toppling increases the vector lexicographically while preserving the total; topplings commute).", 69, "answer 103(a) p.69"),
            c("theorem", "x is recurrent iff x is the stabilisation of x + t with t = d - sigma(d); states congruent modulo the toppling vectors a_i form exactly as many classes as there are oriented spanning trees rooted at V0.", 42, "exercise 103(c,d) p.42; answer 103"),
        ],
        relations=[r("requires", "matrix-tree-theorem", "pf4a exercise 103(d) p.42")],
        facets=[f("msc2020", "05C57", "broadMatch"), f("msc2020", "82C27", "relatedMatch"),
                f("wikidata", "Q4666685", "exactMatch"), f("wikipedia", "en:Abelian sandpile model", "exactMatch")],
    ),
    dict(
        id="prepostorder", label="Prepostorder and postpreorder traversal", aliases=["prepostorder", "postpreorder"], type="technique",
        summary="Hybrid forest traversals that visit roots first on even levels and last on odd levels (or vice versa); consecutive nodes are always within distance 3, which gives Theorem S, a loopless successor routine (Algorithm Q) and the lucky/unlucky node theory.",
        content=[
            c("definition", "Prepostorder: visit the first tree's root, traverse its subtrees in postpreorder, then the remaining trees in prepostorder; postpreorder: traverse the first tree's subtrees in prepostorder, visit its root, then the remaining trees in postpreorder. Roots come first on even-numbered levels and last on odd-numbered ones.", 29, "eq. (58)"),
            c("theorem", "At most two nodes intervene between consecutive nodes (distance <= 3, counting an invisible super-parent), because postpreorder(F) begins with the first root or its leftmost child and prepostorder(F) ends with the last root or its rightmost child.", 30),
            c("theorem", "Exercise 116: label nodes 1..n in prepostorder and call k lucky if adjacent to k+1, unlucky if three steps away (n+1 the super-root); lucky nodes lie on even levels, unlucky ones on odd levels, non-ordinary nodes alternate starting and ending lucky, so lucky = unlucky + 1 for n > 0.", 43, "exercise 116 p.43; answer 116"),
            c("method", "A complete traversal is a worm walk around the forest that reports even-level nodes when passing them on the left and odd-level nodes when passing on the right.", 31),
        ],
        relations=[r("requires", "worm-walk", "pf4a p.31"), r("applied-to", "loopless-generation", "pf4a p.30 Algorithm Q")],
        facets=[f("msc2020", "05C05", "relatedMatch"), f("msc2020", "68P05", "relatedMatch"),
                f("acm-ccs-2012", CCS["trees"], "relatedMatch"),
                f("wikidata", "Q1210082", "broadMatch"), f("wikipedia", "en:Tree traversal", "broadMatch")],
    ),
    dict(
        id="schroder-tree", label="Schroder trees and Schroder numbers", aliases=["little Schroder numbers", "super-Catalan numbers"], type="mathematical-object",
        summary="Binary trees whose nonnull right links are coloured white or black; S_n = 1, 1, 3, 11, 45, 197, ...; shrinking white links gives ordinary trees with n+1 leaves and no unary nodes, and a Gray code mixes rotations with Gray binary recolouring.",
        content=[
            c("definition", "A Schroder tree is a binary tree in which every nonnull right link is white or black; S_n for n = 0..12 is 1, 1, 3, 11, 45, 197, 903, 4279, 20793, 103049, 518859, 2646723, 13648869.", 39, "exercise 66 p.39"),
            c("construction", "Shrinking the white links (merging their endpoints) gives a bijection with ordered trees having n+1 leaves and no node of degree one: a left link means 'a child', a white right link 'more children follow', a black right link 'last child'.", 63, "answer 66(a) p.63"),
            c("method", "Gray code (answer 66(b)): run Algorithm L's rotations and, between rotations, run a Gray binary code through the colours of the right links present.", 63, "answer 66(b) p.63"),
        ],
        relations=[r("specialises", "forest-binary-tree-correspondence", "pf4a exercise 66 p.39"), r("implements", "gray-binary-code", "pf4a answer 66(b) p.63")],
        facets=[f("msc2020", "05A15", "broadMatch"), f("msc2020", "05C05", "relatedMatch"), f("oeis", "A001003", "exactMatch"),
                f("wikidata", "Q15264444", "closeMatch"), f("wikipedia", "en:Schröder–Hipparchus number", "closeMatch")],
    ),
    # ------------------------------------------------------------------ theorem
    dict(
        id="theorem-7-2-1-6s", label="Theorem 7.2.1.6S (Sekanina: the cube of a connected graph is Hamiltonian)", aliases=["Theorem S (7.2.1.6)", "Sekanina's theorem"], type="theorem",
        summary="Every connected graph's vertices can be listed cyclically with consecutive vertices at distance at most 3; for n > 2 this says G^3 is Hamiltonian. Proof: traverse a spanning tree in prepostorder. It guarantees a 'quasi-Gray code' for any family of patterns connected by short moves.",
        content=[
            c("theorem", "The vertices of any connected graph can be listed in a cyclic order v0...v_{n-1} such that dist(v_k, v_{(k+1) mod n}) <= 3 for all k; equivalently, for n > 2 the cube G^3 (u - v iff a path of length <= 3) is Hamiltonian.", 30),
            c("proof", "Take a spanning tree and list it in prepostorder; consecutive nodes are at most three steps apart, including the wrap-around.", 30),
            c("assumption", "Use as a general quasi-Gray code: form the graph of all patterns with edges between 'close' patterns; if it is connected, all patterns can be listed with each step a composition of at most three close moves.", 30),
            c("limitation", "Squares are not enough: exercise 120 asks whether bridgeless connectivity suffices for G^2 Hamiltonian, and exercise 121 (F. Neuman 1964) characterises trees whose square has a Hamiltonian path; T^2 has a Hamiltonian cycle iff T is a caterpillar.", 44, "exercises 120-121 p.44; answer 121"),
            c("history", "Milan Sekanina, Spisy Prirodovedecke Fakulty University v Brne, No. 412 (1960).", 30),
        ],
        relations=[r("requires", "prepostorder", "pf4a p.30 proof"), r("requires", "spanning-tree", "pf4a p.30 proof"),
                   r("generalises", "hamiltonian-cycle-problem", "pf4a p.30: Hamiltonicity of G^3")],
        facets=[f("msc2020", "05C45", "broadMatch"), f("msc2020", "05C76", "relatedMatch"),
                f("acm-ccs-2012", CCS["paths"], "relatedMatch"),
                f("wikidata", "Q5597091", "relatedMatch"), f("wikipedia", "en:Graph power", "relatedMatch"),
                f("wikidata", "Q5458529", "relatedMatch"), f("wikipedia", "en:Fleischner's theorem", "relatedMatch")],
    ),
]

# ---------------------------------------------------------------------- algorithms
ALG = [
    dict(
        id="algorithm-7-2-1-6p", label="Algorithm 7.2.1.6P (Nested parentheses in lexicographic order)", aliases=["Algorithm P (7.2.1.6)"],
        summary="Lists all C_n nested strings of n parenthesis pairs in lexicographic order (')' < '('), changing on average only about a third of a pair per step beyond a trivial swap; refinements by I. Semba (1981).",
        content=[
            c("contract", "Input n >= 2; visits every properly nested a1...a2n exactly once, in lexicographic order with ')' treated as smaller than '('.", 3),
            c("invariant", "At each visit a_m = '(' and a_k = ')' for m < k <= 2n, i.e. m marks the rightmost '('.", 3, "step P2"),
            c("method", "Recursive picture A_pq = ) A_p(q-1), ( A_(p-1)q: the successor scans from the right for a tail of the form ) (^{p+1} )^q and replaces it by ( )^{q+1-p} ( ) ... ( ); the easy case (p = 0) is a single swap of a_m with a_{m-1}, otherwise a short loop restores trailing '()' pairs.", 3, "eq. (5); R: n <= 8"),
            c("cost", "The easy case occurs with probability (C_n - C_{n-1})/C_n ~ 3/4; the inner loop of step P4 runs C_{n-1} + ... + C_1 = (C_n/3)(1 + 2/n + O(n^-2)) times in all, about 1/3 per visit.", 10, "eqs. (17), (20)"),
            c("construction", "Its recursion tree (25) has C_pq leaves below node pq; the inversion-table column of Table 1 numbers the leaves in Dewey-decimal fashion, and a worm crawling between leaves changes h coordinates when h pairs are reset.", 11, "eqs. (25)-(27)"),
            c("method", "Variants: exercise 2 (Algorithm Z, after S. Zaks 1980) generates the index codes z1...zn directly; exercise 20(b) (Algorithm T) generates ternary trees the same way.", 31, "exercises 2, 20 p.31-32"),
        ],
        relations=[r("solves", "nested-parentheses", "pf4a p.3"), r("analyses", "catalan-number", "pf4a p.10 eq. (20)")],
        facets=[f("msc2020", "05A15", "relatedMatch"), f("msc2020", "68R05", "broadMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6b", label="Algorithm 7.2.1.6B (Binary trees)", aliases=["Algorithm B (7.2.1.6)", "Skarbek's algorithm"],
        summary="Generates all n-node binary trees directly as preorder link tables l1..ln, r1..rn (root always node 1), with fewer than 9 memory references per tree on average (W. Skarbek 1988; step B3 from J. Korsh).",
        content=[
            c("contract", "Input n >= 1; visits all C_n binary trees with nodes labelled in preorder, as left links l_k (either k+1 or 0) and right links r_k.", 4, "R: n <= 8"),
            c("method", "Find the smallest j with l_j != 0 (resetting the nodes before it to a left-going chain); follow right links from y = l_j to the end of its right spine; detach that last node y from its parent (or clear l_j) and splice it in as j's new right child, keeping j's old right subtree as y's right subtree ('promote y').", 4, "steps B3-B5"),
            c("cost", "Mems between visits are 3j-2 in B3, h+1 in B4 and 4 in B5; summing with ballot numbers gives 8 2/3 + O(1/n) memory references per tree (exercise 44).", 4, "exercise 44 p.36; answer 44"),
            c("history", "W. Skarbek, Theoretical Computer Science 57 (1988); Table 2 shows its 14 outputs for n = 4 with the child counts e_k and scope s_k.", 4, "Table 2 p.5"),
        ],
        relations=[r("requires", "forest-binary-tree-correspondence", "pf4a p.4-5"), r("analyses", "catalan-number", "pf4a answer 44")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("msc2020", "05C05", "relatedMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6n", label="Algorithm 7.2.1.6N (Near-perfect nested parentheses)", aliases=["Algorithm N (7.2.1.6)"],
        summary="A near-perfect Gray code for nested parentheses: each step changes one index z_j of a left parenthesis by 1 or 2, i.e. swaps () <-> )( or ()) <-> ))( locally, controlled by goal bits g_j.",
        content=[
            c("contract", "Visits all n-combinations z1...zn of {1..2n} satisfying z_{k-1} < z_k < 2k, changing exactly one z_j by 1 or 2 per step.", 6, "R: n <= 8"),
            c("method", "Extend an (n-1)-solution by letting z_n run through its legal values in endo-order or reverse (down from 2n-2 then up to 2n-1, skipping values <= z_{n-1}), as in 7.2.1.3-(45); the auxiliary goals g_j record the turning value, and toggling g_j's low bit reverses direction.", 6),
            c("example", "n = 4 order: 1357, 1356, 1346, 1345, 1347, 1247, 1245, 1246, 1236, 1234, 1235, 1237, 1257, 1256.", 6),
            c("limitation", "Perfect schemes (every step changes some z_j by exactly 1) exist for even n >= 4 (Ruskey-Proskurowski 1990) but are complex; none exists for odd n >= 5 (exercise 48). For linked trees even perfect z-changes are not good enough, since swaps need not be simple link moves.", 6, "exercise 48 p.37"),
            c("history", "Related to D. Roelants van Baronaigien, J. Algorithms 35 (2000), and Xiang, Ushijima and Tang, Inf. Proc. Letters 76 (2000).", 6),
        ],
        relations=[r("solves", "nested-parentheses", "pf4a p.6"), r("implements", "near-perfect-combination-scheme", "pf4a p.6 (sense of Section 7.2.1.3)")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("msc2020", "94B25", "relatedMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch"),
                f("wikidata", "Q332772", "broadMatch"), f("wikipedia", "en:Gray code", "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6l", label="Algorithm 7.2.1.6L (Linked binary trees by rotations)", aliases=["Algorithm L (7.2.1.6)", "Lucas-Roelants van Baronaigien-Ruskey rotation Gray code"],
        summary="Generates all n-node binary trees (equivalently forests) so that each is obtained from its predecessor by one rotation, changing three links, at about 9 memory references per tree; node n roams back and forth over each (n-1)-node listing.",
        content=[
            c("contract", "Visits all link tables l0 l1...ln, r1...rn of n-node binary trees in symmetric-order labelling (l0 = root), equivalently left-child/right-sibling links of forests in postorder; consecutive outputs differ by one rotation.", 8, "R: n <= 8, at most three links change"),
            c("method", "Plain-changes style recursion: given a forest on n-1 nodes with k roots, the k+1 forests with node n last in postorder arise by successively rotating the roots left under n; at the extremes (n rightmost or on top) any rotation of the other nodes is possible, so node n sweeps back and forth. Backpointers k_j and directions o_j drive the sweep.", 7),
            c("cost", "Total mems: 4n+2 for initialisation, 2C_n + 3(C_{n-1} + ... + C_0) in step L3, and 6C_n - 6 in the rotations, i.e. 9 + O(n^{-1/2}) per tree (exercise 38); two per step could be saved by keeping o_n, l_n, k_n in registers.", 8, "exercise 38 p.36; answer 38"),
            c("data", "Table 3 shows the 14 trees for n = 4 with k_j, the preorder permutation q (inverse of Table 1's p), the coforest, its scope coordinates u and the dual forest.", 9, "Table 3"),
            c("limitation", "Its links are not comparable with Algorithm B's: L preserves inorder/postorder labelling, B preorder; exercise 25's Algorithm M achieves two link changes per step in preorder convention.", 8),
        ],
        relations=[r("implements", "tree-rotation", "pf4a p.7-8"), r("implements", "plain-changes", "pf4a p.7: analogous to Algorithm 7.2.1.2P"),
                   r("solves", "nested-parentheses", "pf4a p.8: all n-node forests")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("msc2020", "05C05", "relatedMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6u", label="Algorithm 7.2.1.6U (Unrank a string of nested parentheses)", aliases=["Algorithm U (7.2.1.6)"],
        summary="Computes the Nth output of Algorithm P by walking from node nn to 00 in the ballot digraph, choosing ')' when N fits under C_p(q-1), with ballot numbers updated on the fly instead of a precomputed triangle (F. Ruskey 1978).",
        content=[
            c("contract", "Given n and 1 <= N <= C_n, outputs the string a1...a2n that Algorithm P visits Nth.", 12, "R: all N for n <= 8"),
            c("method", "At node pq with 1 <= N <= c = C_pq: compute c' = C_p(q-1) = (q+1)(q-p)c/((q+p)(q-p+1)); if N <= c' emit ')' and move up (q-1); otherwise subtract c' from N, emit '(' and move left (p-1), with c updated to c - c'. The start value C_n is built by c <- (4p-2)c/(p+1).", 12),
            c("limitation", "Not good for random generation once n exceeds about 32, because C_n then needs multiprecision arithmetic.", 13),
            c("method", "Exercise 50 asks for the inverse (ranking) map.", 37, "exercise 50 p.37"),
        ],
        relations=[r("solves", "nested-parentheses", "pf4a p.12"), r("requires", "ballot-number", "pf4a p.12 digraph (28)")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("msc2020", "05A15", "relatedMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6w", label="Algorithm 7.2.1.6W (Uniformly random strings of nested parentheses)", aliases=["Algorithm W (7.2.1.6)", "Arnold-Sleep algorithm"],
        summary="Generates a uniformly random nested string by a random worm walk from nn to 00 in the ballot digraph, going up with probability C_p(q-1)/C_pq, using only integers below n^2+n+1 (Arnold and Sleep 1980).",
        content=[
            c("contract", "Output: a uniformly random properly nested string a1...a2n.", 13),
            c("method", "Same walk as Algorithm U, but the branch is chosen by a random integer X in [0, (q+p)(q-p+1)): emit ')' and move up when X < (q+1)(q-p), else emit '(' and move left; the ratio is exactly C_p(q-1)/C_pq.", 13),
            c("cost", "2n random choices, each with integers less than n^2+n+1, no big numbers.", 13),
            c("history", "D. B. Arnold and M. R. Sleep, ACM Trans. Prog. Languages and Systems 2 (1980).", 13),
        ],
        relations=[r("solves", "random-binary-tree", "pf4a p.13"), r("implements", "worm-walk", "pf4a p.13")],
        facets=[f("msc2020", "68W20", "broadMatch"), f("msc2020", "60C05", "relatedMatch"), f("acm-ccs-2012", CCS["random-struct"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6r", label="Algorithm 7.2.1.6R (Growing a random binary tree)", aliases=["Algorithm R (7.2.1.6)", "Remy's algorithm"],
        summary="Builds a uniformly random N-node binary tree in linked form by N applications of Remy's insertion step, each one random integer in [0, 4n+1] and three link updates in a table where leaves are even and branch nodes odd.",
        content=[
            c("contract", "Output: links L0 L1 ... L2N of a uniformly random binary tree with N internal nodes; L0 is the root, branch node 2k-1 has children L_{2k-1}, L_{2k}; even numbers are leaves.", 17, "R: every choice sequence for N <= 4 gives a distinct decorated tree"),
            c("method", "For n = 0..N-1: X uniform in 0..4n+1, b = X mod 2, k = floor(X/2) picks one of the 2n+1 nodes; the new branch node 2n+1 takes node L_k's place, with the old subtree on one side and new leaf 2n+2 on the other according to b.", 17, "step R3"),
            c("invariant", "After each round the table is a uniformly random decorated tree of the current order (labels 0..n on the leaves).", 17, "step R2"),
            c("history", "J. L. Remy (1985); exercise 65 asks for a t-ary generalisation; exercise 64 replays (34).", 16, "exercises 63-65 p.38"),
        ],
        relations=[r("implements", "decorated-binary-tree", "pf4a p.16-17"), r("solves", "random-binary-tree", "pf4a p.17")],
        facets=[f("msc2020", "68W20", "broadMatch"), f("msc2020", "05C05", "relatedMatch"), f("acm-ccs-2012", CCS["random-struct"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6h", label="Algorithm 7.2.1.6H (Learning a monotone Boolean function)", aliases=["Algorithm H (7.2.1.6)", "Hansel's algorithm"],
        summary="Determines an unknown monotone Boolean function from at most two evaluations per Christmas-tree row, by binary search on each row's threshold using the relative complements (Hansel 1966), which lie in earlier rows; worst-case optimal.",
        content=[
            c("contract", "Given oracle access to a monotone f, computes the row thresholds t(1)...t(M_n) with f(sigma) = 1 iff nu(sigma) >= t(r(sigma)), evaluating f at most twice per row.", 20, "eq. (43)"),
            c("theorem", "Hansel's observation: for three consecutive entries of a row, sigma'_j = sigma_{j-1} XOR sigma_j XOR sigma_{j+1} (the relative complement of sigma_j in the interval) lies in an earlier row, in sigma_j's column, with sigma_{j-1} <= sigma'_j <= sigma_{j+1}; so the known value f(sigma'_j) settles f(sigma_{j-1}) or f(sigma_{j+1}).", 20, "eqs. (41)-(42); R: n <= 10"),
            c("method", "Rows in order m = 1..M_n: binary-search the row's column interval [a, z] using known thresholds of earlier rows at the relative complements (44), then evaluate f at chi(m,a) and if needed chi(m,z).", 20, "steps H2-H4"),
            c("cost", "Exercise 82: M_n <= E(f) <= M_{n+1} evaluations, equality for constant f.", 40, "exercise 82 p.40"),
            c("theorem", "Optimal in the worst case: for f = [nu(sigma) > n/2] any learner must evaluate f at every row's middle column(s) (Korobkov 1965, Theorem 5).", 21, "eq. (45)"),
        ],
        relations=[r("solves", "monotone-boolean-function", "pf4a p.20"), r("requires", "christmas-tree-pattern", "pf4a p.20")],
        facets=[f("msc2020", "68Q32", "broadMatch"), f("msc2020", "06E30", "relatedMatch"), f("acm-ccs-2012", CCS["bool-learn"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6o", label="Algorithm 7.2.1.6O (Oriented forests)", aliases=["Algorithm O (7.2.1.6)", "Beyer-Hedetniemi algorithm"],
        summary="Generates all n-node oriented forests (all (n+1)-node rooted trees) as canonical parent-pointer sequences in decreasing lexicographic order of level codes, by decrementing the last nonzero level and cloning the subtree above it (Beyer and Hedetniemi 1980).",
        content=[
            c("contract", "Visits every n-node oriented forest exactly once as the parent pointers p1...pn of its canonical ordered representative in preorder; node 0 as a common root gives all (n+1)-node oriented trees.", 22, "R: counts A000081(n+1) for n <= 9"),
            c("method", "Level-code view: with c_k the last positive level and j = p_k, the successor lowers c_k and refills c_k...c_n with the first n+1-k terms of the periodic sequence (c_j...c_{k-1})^infinity, i.e. moves k out of j's family and clones j's subtree as new right siblings as often as fits (any prefix of a canonical sequence is canonical). Example tail 3000000000 after 2344343 becomes 2344343234.", 21, "pp.21-22"),
            c("method", "Pointer view: easy case p_n > 0 sets p_n to its grandparent; otherwise take the largest k < n with p_k != 0, d = k - p_k, and copy pointers forward with offset d (p_k <- p_{k-d} + d, or p_j when p_{k-d} = p_j).", 22, "steps O3-O5"),
            c("cost", "The loops of O4 and O5 are short on average (exercise 88); how often O5 sets p_k <- p_j is open (exercise 89, rated M46).", 22, "exercises 88-89 p.40"),
        ],
        relations=[r("solves", "oriented-forest", "pf4a p.22")],
        facets=[f("msc2020", "05C05", "broadMatch"), f("msc2020", "68R05", "broadMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6s", label="Algorithm 7.2.1.6S (All spanning trees)", aliases=["Algorithm S (7.2.1.6)", "Smith's algorithm"],
        summary="Visits all spanning trees of a connected multigraph in revolving-door order (each differs from its predecessor by one edge out, one in), implementing Feussner's contract/delete recursion on doubly linked arc lists with dancing-links deletion and a bridge test (M. J. Smith 1999).",
        content=[
            c("contract", "Input: a connected loopless multigraph as doubly linked arc lists (each edge two mated arcs a, a XOR 1 with tip, name, next, prev and an undelete link; header node v-1 per vertex; degrees d_v). Output: every spanning tree a1...a_{n-1} once, each obtained from the previous by deleting one edge x and inserting e.", 24, "pp.23-25"),
            c("method", "Smith's recursion: to list S(G) starting with a tree containing a given near tree {e1,...,e_{n-2}}, list e1 + S(G/e1) starting from {e2,...,e_{n-2}}, then S(G\\e1) starting from the near tree formed by the last tree's other edges; the base n = 2 lists the parallel edges.", 23),
            c("method", "Level l contracts edge a_l by merging the smaller-degree endpoint's arc list into the other's (deleting parallel copies that would become loops, keeping them on a list for restoration), descends, and on return uncontracts and, unless the edge is a bridge, deletes it (stacked per level) and tries again; deletions use the dancing-links pair n_{p_a} <- n_a, p_{n_a} <- p_a and are undone in reverse.", 25, "steps S3, S7-S9; eqs. (51)-(52)"),
            c("assumption", "Must keep the current graph connected, so a bridge is never deleted; the initial spanning tree (exercise 94) and the bridge test (exercise 95) are supplied separately.", 24, "exercises 94-95 p.41"),
            c("cost", "Table 5: from 794 mems for the path P10 to 3,759.58 M mems (37.6 per tree) for K10; poor on sparse graphs (cycle C100: 3556 mems per tree).", 29, "Table 5"),
            c("history", "Malcolm J. Smith, Master's thesis, University of Victoria (1999); Feussner's recursion dates from 1902.", 23),
        ],
        relations=[r("solves", "spanning-tree", "pf4a p.24"), r("implements", "dancing-links", "pf4a p.24 eqs. (51)-(52)"),
                   r("implements", "revolving-door-gray-code", "pf4a p.23: revolving-door order")],
        facets=[f("msc2020", "05C85", "broadMatch"), f("msc2020", "05C05", "relatedMatch"), f("acm-ccs-2012", CCS["graph-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6q", label="Algorithm 7.2.1.6Q (Prepostorder successor in a triply linked forest)", aliases=["Algorithm Q (7.2.1.6)"],
        summary="Computes the prepostorder successor of a node and its level in a forest with PARENT, CHILD and SIB links in a bounded number of steps, so a full traversal is loopless.",
        content=[
            c("contract", "Given node P at known level L, returns its prepostorder successor Q and updates L; at the last node returns null and L = -1.", 30),
            c("method", "If L is even (prepostorder part): go to the leftmost child and then to its leftmost child if any; else move right or up. If L is odd (postpreorder part): take the right sibling and descend to its leftmost child if possible, else move up to the parent. PARENT is consulted only when SIB is null.", 30, "steps Q1-Q7 pp.30-31"),
            c("cost", "Constant number of steps per call (at most two link moves), hence loopless traversal; exercise 115 counts step frequencies.", 30, "exercise 115 p.43"),
        ],
        relations=[r("implements", "prepostorder", "pf4a p.30"), r("implements", "loopless-generation", "pf4a p.30: bounded steps between stops")],
        facets=[f("msc2020", "68P05", "broadMatch"), f("acm-ccs-2012", CCS["trees"], "relatedMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6z", label="Algorithm 7.2.1.6Z (Index codes of nested parentheses, answer 2)", aliases=["Algorithm Z (7.2.1.6, answer 2)"],
        summary="Answer to exercise 2 (after S. Zaks 1980): Algorithm P rewritten to produce the left-parenthesis indices z1...zn directly in the same order, with an easy case decrementing z_n.",
        content=[
            c("contract", "Visits all z1...zn with z_{k-1} < z_k < 2k (n >= 2) in the order corresponding to Algorithm P.", 46, "answer 2 p.46"),
            c("method", "Start from z_k = 2k-1; easy case: decrement z_n when it exceeds z_{n-1}+1; otherwise reset a run of consecutive indices to their maximal values 2k-1 and decrement the first z_j that can move, stopping at j = 1.", 46, "answer 2 p.46"),
        ],
        relations=[r("variant-of", "algorithm-7-2-1-6p", "pf4a exercise 2 p.31; answer 2 p.46"), r("solves", "nested-parentheses", "pf4a answer 2")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6t", label="Algorithm 7.2.1.6T (Ternary tree preorder codes, answer 20)", aliases=["Algorithm T (7.2.1.6, answer 20)"],
        summary="Answer to exercise 20(b): Algorithm P adapted to list the preorder degree sequences b1...b_{3n+1} of all ternary trees with n internal nodes; Zaks notes index codes z with z_{k-1} < z_k <= 3k-2 are simpler still.",
        content=[
            c("theorem", "Exercise 20(a), generalising Lemma 2.3.1P: a sequence is the preorder degree sequence of an extended tree iff its running count of 'slots' stays positive until the end (proved by induction).", 49, "answer 20 p.49"),
            c("method", "Treat 3 as '(' and 0 as ')': the same right-to-left scan and spread as Algorithm P with stride 3, over N = 3n+1 positions.", 49, "answer 20(b) p.49"),
            c("formula", "Ternary trees with n internal nodes number binom(3n,n)/(2n+1) (exercise 36's hint).", 36, "exercise 36 p.36"),
            c("history", "S. Zaks, Theoretical Comp. Sci. 10 (1980).", 49),
        ],
        relations=[r("variant-of", "algorithm-7-2-1-6p", "pf4a answer 20 p.49")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("msc2020", "05C05", "relatedMatch"), f("oeis", "A001764", "relatedMatch"),
                f("wikidata", "Q7263850", "relatedMatch"), f("wikipedia", "en:Ternary tree", "relatedMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6k", label="Algorithm 7.2.1.6K (Korsh's colex binary trees, answer 22)", aliases=["Algorithm K (7.2.1.6, answer 22)"],
        summary="Answer to exercise 22 (J. Korsh 2004): binary trees generated directly in linked preorder form in colex order of their run-length codes, as an alternative to Algorithm B.",
        content=[
            c("method", "Uses that d1 can increase iff r1 = 0; otherwise the successor of d1...d_{n-1} zeroes the first positive d_j and increments d_{j+1}; in links this becomes two easy cases at the root and otherwise a shuffle of subtrees at j followed by shifting a block of right links.", 49, "answer 22 p.49"),
            c("cost", "Analysed in exercise 45 against Algorithm B.", 36, "exercise 45 p.36"),
            c("history", "Korsh, Comp. J. 48 (2005), extends it to t-ary trees and gives a t-ary Algorithm B.", 49, "answer 22 p.49"),
        ],
        relations=[r("variant-of", "algorithm-7-2-1-6b", "pf4a exercise 22 p.33")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6m", label="Algorithm 7.2.1.6M (Pruning and grafting, answer 25)", aliases=["Algorithm M (7.2.1.6, answer 25)", "prune-and-graft Gray code"],
        summary="Answer to exercise 25: the third 'very nice' Gray code for trees: all preorder link tables with exactly two links changing per step (one becomes zero, another nonzero), making node n a child of n-1 at both ends of each sublist; about 40% slower than Algorithm L in control overhead.",
        content=[
            c("contract", "Visits all n-node binary trees in Algorithm B's preorder representation, consecutive ones differing in exactly two links (one link set to zero, one set nonzero).", 9, "pp.8-9; exercise 25 p.33"),
            c("method", "Extend each (n-1)-node tree into a list of n-node trees beginning and ending with n as a child of n-1; parent links p_j, left-sibling-or-wraparound links s_j and directions o_j steer node j down through its left siblings and back up ('transfer down/up').", 50, "answer 25 p.50"),
            c("cost", "About 40% more time than Algorithm L once the cost of deciding which links to change is included.", 9),
        ],
        relations=[r("variant-of", "algorithm-7-2-1-6l", "pf4a p.8-9"), r("solves", "nested-parentheses", "pf4a p.9: all n-node forests")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("acm-ccs-2012", CCS["comb-alg"], "broadMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6x", label="Algorithm 7.2.1.6X (Christmas tree row ends, answer 77)", aliases=["Algorithm X (7.2.1.6, answer 77)"],
        summary="Answer to exercise 77: generates the rightmost elements of the Christmas tree pattern's rows in lexicographic order, i.e. the bit strings whose prefixes have at least half ones, with a P-like easy case.",
        content=[
            c("contract", "Given n, visits the rightmost elements a1...an of all M_n rows; these are the strings with a1 + ... + ak >= k/2 for 0 <= k <= n.", 39, "exercise 77 p.39"),
            c("method", "Maintain x = 1 + 2(a1 + ... + an); fill forced 1s at positions x, x+2, ... up to n, visit, then advance like Algorithm P: an easy last-bit flip, else clear a run of trailing ones and set the next 0 to 1.", 65, "answer 77 pp.64-65"),
        ],
        relations=[r("solves", "christmas-tree-pattern", "pf4a exercise 77 p.40"), r("variant-of", "algorithm-7-2-1-6p", "pf4a p.19: 'a method analogous to Algorithm P'")],
        facets=[f("msc2020", "68R05", "broadMatch"), f("msc2020", "06A07", "relatedMatch")],
    ),
    dict(
        id="algorithm-7-2-1-6f", label="Algorithm 7.2.1.6F (Spanning and near trees of series-parallel graphs, answer 99)", aliases=["Algorithm F (7.2.1.6, answer 99)"],
        summary="Answer to exercise 99: a revolving-door Gray code for all spanning trees (or near trees) of a series-parallel graph, using focus pointers over the uneasy branch nodes and changing designated children cyclically.",
        content=[
            c("method", "Branch nodes numbered 1..m in preorder; leaves are passive; each step selects an active uneasy node p through focus pointers f, advances its designated child to the right sibling cyclically, then propagates new v values down the old and new designated paths, so exactly one leaf leaves and one enters the config.", 68, "answer 99 p.68"),
            c("invariant", "Focus pointers follow the rule f_p = p except for a passive uneasy node whose nearest uneasy node to the right is active, which points to the nearest active uneasy node on its left (as in Section 7.2.1.1's loopless Gray codes).", 68, "answer 99 p.68"),
            c("construction", "Combined with Algorithm S's reductions (parallel edges and degree-2 vertices become superedges, degree-1 vertices forced) it yields Algorithm S', visiting all N spanning trees in O(m + n + N) steps and about 18-19 mems per tree on dense examples (exercise 100 asks for the implementation).", 27, "pp.27-29; exercise 100 p.41"),
        ],
        relations=[r("solves", "spanning-tree", "pf4a exercise 99 p.42"), r("requires", "series-parallel-graph", "pf4a exercise 99"),
                   r("implements", "focus-pointers", "pf4a p.27 and answer 99")],
        facets=[f("msc2020", "05C85", "broadMatch"), f("acm-ccs-2012", CCS["graph-alg"], "broadMatch")],
    ),
]

for a in ALG:
    a["type"] = "algorithm"
RECORDS.extend(ALG)
