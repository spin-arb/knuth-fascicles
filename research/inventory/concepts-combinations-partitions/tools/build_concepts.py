#!/usr/bin/env python3
"""Write the concept records of Sections 7.2.1.3-7.2.1.5 (inventory/concepts/<id>.toml).

Every summary is our own wording; page locators are those of Knuth's free 2005 drafts
(pf3a = fasc3a.ps.gz, pf3b = fasc3b.ps.gz, pinned in sources/registry.tsv), never the printed
fascicle's. Facet evidence points at research/inventory/concepts-combinations-partitions/data/
authority-pins.tsv (authority pages fetched 2026-12-04). Run from the repository root:
    python3 research/inventory/concepts-combinations-partitions/tools/build_concepts.py
"""
import pathlib

PINS = "research/inventory/concepts-combinations-partitions/data/authority-pins.tsv"
MSC = f"MSC_2020.csv ({PINS})"


def msc(code, match, standing, why):
    return dict(scheme="msc2020", code=code, match=match, standing=standing,
                evidence=f"{MSC}: code exists with this label; {why}")


def oeis(a, match, standing, why):
    return dict(scheme="oeis", code=a, match=match, standing=standing,
                evidence=f"oeis.org {a} JSON ({PINS}); {why}")


def wd(q, match, standing, why):
    return dict(scheme="wikidata", code=q, match=match, standing=standing,
                evidence=f"Wikidata SPARQL ({PINS}); {why}")


def wp(title, match, standing, why):
    return dict(scheme="wikipedia", code=f"en:{title}", match=match, standing=standing,
                evidence=f"enwiki sitelink of the Wikidata item (Wikidata SPARQL, {PINS}); {why}")


def rel(r, to, standing, evidence):
    return dict(rel=r, to=to, standing=standing, evidence=evidence)


A, B = "pf3a:7.2.1.3", "pf3b:7.2.1.4"
C = "pf3b:7.2.1.5"
JUDGE = "classification judgement"

CONCEPTS = [
    # ---------------------------------------------------------------- 7.2.1.3 objects
    dict(id="combination", label="Combination ((s,t)-combination)",
         aliases=["t-combination of n things", "(s,t)-combination", "k-subset"],
         type="mathematical-object",
         summary="A choice of t of n things, written (s,t)-combination with s = n - t to stress the symmetry (pf3a p.1); the text treats it in at least eight equivalent guises: bit strings with s 0s and t 1s, index lists c_t...c_1, dual lists, multicombinations, two kinds of compositions and lattice paths, all tabulated for s = t = 3 in Table 1 (pp.2-3).",
         defined_in=[A], occurs_in=[B],
         relations=[
             rel("specialises", "multiset-permutation", "observed", "pf3a p.4: (s,t)-combinations as bit strings are the permutations of the multiset {s*0, t*1}"),
             rel("specialises", "multiset-combination", "observed", "pf3a p.16: combinations of a multiset generalise those of a set"),
         ],
         facets=[
             wd("Q202805", "exactMatch", "observed", "label 'combination', described as a selection where order does not matter"),
             wp("Combination", "exactMatch", "observed", "article on the same notion"),
             oeis("A007318", "relatedMatch", "observed", "Pascal's triangle; pf3a p.1 counts the t-combinations of n by the binomial coefficient"),
             msc("05A10", "broadMatch", "provisional", JUDGE + " (binomial coefficients and combinatorial functions)"),
             msc("68R05", "broadMatch", "provisional", JUDGE + " (generation of combinations as combinatorics in computer science)"),
         ]),
    dict(id="combinatorial-number-system", label="Combinatorial number system",
         aliases=["combinatorial representation of degree t", "combinadic"],
         type="notation",
         summary="Every nonnegative N is written uniquely as a sum of binomial coefficients C(c_t,t)+...+C(c_1,1) with c_t > ... > c_1 >= 0; Theorem 7.2.1.3L shows this sum is the rank of c_t...c_1 in lexicographic order (pf3a p.6, eq. (20)), with a citation to Ernesto Pascal (1887). An 'alternating' variant ranks combinations in revolving-door order (p.9).",
         defined_in=[A],
         relations=[
             rel("requires", "combination", "observed", "pf3a p.6: the representation is read off a t-combination"),
         ],
         facets=[
             wd("Q5150829", "exactMatch", "observed", "item labelled 'Combinatorial number system'"),
             wp("Combinatorial_number_system", "exactMatch", "observed", "article on the same representation"),
             oeis("A194847", "relatedMatch", "observed", "gives the leading digit i of n = C(i,3)+C(j,2)+C(k,1) and cites Section 7.2.1.3 eq. (20); its data start 2,3,3,3, the degree-3 representation of 0,1,2,3"),
             msc("05A10", "broadMatch", "provisional", JUDGE),
             msc("11A63", "relatedMatch", "provisional", JUDGE + " (a radix-like representation of integers)"),
         ]),
    dict(id="binomial-tree", label="Binomial tree T_n",
         aliases=["binomial trees"],
         type="data-structure",
         summary="The trees T_n in which T_n is T_{n-1} with an extra copy of T_{n-1} attached (pf3a p.6, eq. (21)), so level t has C(n,t) nodes and root-to-node label paths list the t-combinations in lexicographic order; Algorithms 7.2.1.3L and T traverse one level, and Algorithm F explores the tree in preorder (pp.6-7).",
         defined_in=[A],
         relations=[
             rel("requires", "combination", "observed", "pf3a p.6: level-t paths of T_n are the t-combinations"),
         ],
         facets=[
             wd("Q3607994", "closeMatch", "observed", "item 'binomial tree' with the same recursive shape (B_k's root has children B_{k-1}, ..., B_0); our record also carries the combination labelling"),
             msc("05C05", "broadMatch", "provisional", JUDGE),
             msc("68P05", "relatedMatch", "provisional", JUDGE),
         ]),
    dict(id="revolving-door-gray-code", label="Revolving-door Gray code for combinations",
         aliases=["revolving door algorithm (Nijenhuis and Wilf)", "Gamma_st"],
         type="mathematical-object",
         summary="A listing of all (s,t)-combinations in which each step moves one element out and another in; the subsequence of Gray binary code with exactly t 1s is one (pf3a p.8, recurrence (25)), credited to Tang and Liu (1973), with a loopless implementation by Bitner, Ehrlich and Reingold; in index form it is the alternating lexicographic order generated by Algorithm 7.2.1.3R (p.9). It is genlex but not homogeneous (p.10).",
         defined_in=[A],
         relations=[
             rel("specialises", "gray-binary-code", "observed", "pf3a p.8: the (s,t) subsequence of Gray binary code"),
             rel("requires", "combination", "observed", "pf3a p.8"),
         ],
         facets=[
             oeis("A155971", "relatedMatch", "observed", "counts genlex listings of (s,t)-combination strings with the revolving-door property and cites Fascicle 3"),
             msc("68R05", "broadMatch", "provisional", JUDGE),
             msc("94B25", "relatedMatch", "provisional", JUDGE + " (Gray codes are combinatorial codes)"),
         ]),
    dict(id="near-perfect-combination-scheme", label="Near-perfect (and homogeneous, perfect) schemes for combinations",
         aliases=["near-perfect Gray code for combinations", "homogeneous scheme", "perfect scheme", "genlex order"],
         type="mathematical-object",
         summary="A hierarchy of Gray-code conditions on listings of (s,t)-combinations: genlex (common prefixes consecutive; name from Timothy Walsh, pf3a p.9), homogeneous (one index c_j changes per step, p.10), near-perfect (every step is 01<->10 or 001<->100, i.e. one c_j moves by at most 2, p.11) and perfect (every step 01<->10, p.15). Theorem 7.2.1.3N counts the near-perfect genlex listings; Theorem 7.2.1.3P says when perfect ones exist.",
         defined_in=[A],
         relations=[
             rel("requires", "combination", "observed", "pf3a pp.9-15"),
         ],
         facets=[
             msc("68R05", "broadMatch", "provisional", JUDGE),
             msc("94B25", "relatedMatch", "provisional", JUDGE),
         ]),
    dict(id="chases-sequence", label="Chase's sequence C_st",
         aliases=["Chase's near-perfect sequence", "A_st and B_st listings"],
         type="mathematical-object",
         summary="The near-perfect genlex listings A_st, B_st found by Phillip J. Chase in 1976 (pf3a p.11), combined into the sequence C_st that Algorithm 7.2.1.3C generates (pp.12-13); its index form expands into 'endo-order' (even numbers decreasing, then odd, Stanley's name, p.14), and it yields near-perfect permutations of any multiset (pp.14-15).",
         defined_in=[A],
         relations=[
             rel("specialises", "near-perfect-combination-scheme", "observed", "pf3a p.11: Chase's listings are near-perfect"),
         ],
         facets=[
             msc("68R05", "broadMatch", "provisional", JUDGE),
         ]),
    dict(id="multiset-combination", label="Combination of a multiset (multicombination)",
         aliases=["multicombination", "combination with repetitions", "bounded composition"],
         type="mathematical-object",
         summary="A t-element submultiset of a multiset (pf3a p.16, the 37 five-ball draws of (51)); counted by Bernoulli's generating-function argument (Ars Conjectandi, 1713) and equivalent to bounded compositions, which are special contingency tables (pp.16-18). Combinations with repetition of s+1 kinds (p.2, eqs. (6)-(7)) are the unbounded case.",
         defined_in=[A],
         relations=[
             rel("generalises", "combination", "observed", "pf3a p.16"),
         ],
         facets=[
             msc("05A15", "broadMatch", "provisional", JUDGE + " (enumeration by generating functions)"),
             msc("05A17", "relatedMatch", "provisional", JUDGE),
         ]),
    dict(id="shadow", label="Shadow (and upper shadow) of a set of combinations",
         aliases=["lower shadow", "upper shadow", "Kruskal's function kappa_t N"],
         type="mathematical-object",
         summary="The shadow of a t-combination is the set of its (t-1)-element subsets, and the shadow of a family A the union of its members' shadows; the upper shadow adds one element from a universe U; both apply to multicombinations too (pf3a p.18). Minimal shadow sizes are given by Kruskal's function kappa_t N (p.19) and approximated with Takagi's function (p.20, Fig. 27).",
         defined_in=[A],
         relations=[
             rel("requires", "combination", "observed", "pf3a p.18"),
             rel("requires", "combinatorial-number-system", "observed", "pf3a p.19: kappa_t N is defined from the degree-t representation of N"),
         ],
         facets=[
             msc("05D05", "broadMatch", "provisional", JUDGE + " (extremal set theory)"),
             oeis("A123572", "relatedMatch", "observed", "Kruskal-Macaulay function K_3(n), citing Section 7.2.1.3 Table 3; its data 0,3,5,6,6,8,9,9,10,10,10,12,... equal Table 3's kappa_3 row (pf3a p.21)"),
         ]),
    # ---------------------------------------------------------------- 7.2.1.3 algorithms
    dict(id="algorithm-7-2-1-3l", label="Algorithm 7.2.1.3L (Lexicographic combinations)",
         aliases=[], type="algorithm",
         summary="Visits all t-combinations c_t...c_1 of {0,...,n-1} in lexicographic order, using sentinels c_{t+1}, c_{t+2}; finds the rightmost index that can increase and resets the indices below it (pf3a p.4, steps L1-L5). Its inner loop runs fewer than once per visit when t <= s but can be slow when s is small (p.5).",
         defined_in=[A],
         relations=[
             rel("requires", "combination", "observed", "pf3a p.4"),
             rel("implements", "binomial-tree", "provisional", "pf3a p.6 says L and T can be regarded as traversing level t of T_n; a reading, not the stated mechanism"),
         ],
         facets=[msc("68R05", "broadMatch", "provisional", JUDGE)]),
    dict(id="algorithm-7-2-1-3t", label="Algorithm 7.2.1.3T (Lexicographic combinations, tuned)",
         aliases=[], type="algorithm",
         summary="A faster form of Algorithm 7.2.1.3L that predicts the index to change from the previous step, so its resets are never redundant; assumes t < n (pf3a p.5, steps T1-T6; exercise 6 analyses it).",
         defined_in=[A],
         relations=[
             rel("variant-of", "algorithm-7-2-1-3l", "observed", "pf3a p.5: 'like Algorithm L, but faster'"),
         ],
         facets=[msc("68R05", "broadMatch", "provisional", JUDGE)]),
    dict(id="algorithm-7-2-1-3f", label="Algorithm 7.2.1.3F (Filling a rucksack)",
         aliases=[], type="algorithm",
         summary="Visits every subset of n weighted items whose total weight fits a capacity N, exploring the binomial tree in preorder and pruning infeasible subtrees, in time proportional to the number of feasible subsets (pf3a p.7, steps F1-F4 and following). Knuth contrasts it with the classical knapsack optimisation problem, for which it is not a good method.",
         defined_in=[A],
         relations=[
             rel("implements", "binomial-tree", "observed", "pf3a p.7: the algorithm implicitly visits nodes of T_n in preorder"),
         ],
         facets=[
             wd("Q864457", "relatedMatch", "observed", "knapsack problem; pf3a p.7 distinguishes it from Algorithm F's all-feasible-subsets task"),
             msc("90C27", "relatedMatch", "provisional", JUDGE),
             msc("68R05", "broadMatch", "provisional", JUDGE),
         ]),
    dict(id="algorithm-7-2-1-3r", label="Algorithm 7.2.1.3R (Revolving-door combinations)",
         aliases=["Payne's algorithm"], type="algorithm",
         summary="Generates all t-combinations in the alternating lexicographic order of the revolving-door Gray code, with separate step variants for odd and even t; due to W. H. Payne (1979) (pf3a p.9, steps R1-R5).",
         defined_in=[A],
         relations=[
             rel("requires", "revolving-door-gray-code", "observed", "pf3a p.9: visits combinations in the order (28) of the revolving-door code"),
         ],
         facets=[msc("68R05", "broadMatch", "provisional", JUDGE)]),
    dict(id="algorithm-7-2-1-3c", label="Algorithm 7.2.1.3C (Chase's sequence)",
         aliases=[], type="algorithm",
         summary="Visits all (s,t)-combinations as bit strings in the near-perfect order of Chase's sequence C_st, using an auxiliary table w of 'active' bits and a pointer r, with a four-way branch on the parity of j and bit a_j (pf3a p.13, steps C1-C7); the generic loop it rests on does less than one increment per step on average (p.12, exercise 36).",
         defined_in=[A],
         relations=[
             rel("requires", "chases-sequence", "observed", "pf3a p.13"),
         ],
         facets=[msc("68R05", "broadMatch", "provisional", JUDGE)]),
    # ---------------------------------------------------------------- 7.2.1.3 theorems
    dict(id="theorem-7-2-1-3l", label="Theorem 7.2.1.3L (rank of a combination in lexicographic order)",
         aliases=["Lehmer's rank formula"], type="theorem",
         summary="The combination c_t...c_2c_1 is visited after exactly C(c_t,t)+...+C(c_2,2)+C(c_1,1) others by Algorithms 7.2.1.3L and T, a property noticed by Derrick Lehmer (1964) (pf3a pp.5-6); it underlies the combinatorial number system.",
         defined_in=[A],
         relations=[
             rel("proves", "combinatorial-number-system", "observed", "pf3a p.6"),
             rel("analyses", "algorithm-7-2-1-3l", "observed", "pf3a p.6: position of each combination in the algorithm's output"),
         ],
         facets=[msc("05A10", "broadMatch", "provisional", JUDGE)]),
    dict(id="theorem-7-2-1-3n", label="Theorem 7.2.1.3N (near-perfect genlex listings)",
         aliases=["Jenkyns-McCarthy theorem"], type="theorem",
         summary="For st > 0 there are exactly 2s near-perfect genlex listings of the (s,t)-combinations, one per starting choice, as observed by T. A. Jenkyns and D. McCarthy (1995); the proof's recursions give Chase's listings (pf3a p.11).",
         defined_in=[A],
         relations=[
             rel("proves", "near-perfect-combination-scheme", "observed", "pf3a p.11"),
         ],
         facets=[msc("05A15", "relatedMatch", "provisional", JUDGE)]),
    dict(id="theorem-7-2-1-3p", label="Theorem 7.2.1.3P (perfect schemes)",
         aliases=[], type="theorem",
         summary="All (s,t)-combinations can be generated by adjacent interchanges 01<->10 alone if and only if s <= 1 or t <= 1 or st is odd; necessity comes from counting inversions of multiset permutations (exercise 5.1.2-16), and constructions for odd s, t include that of Eades, Hickey and Read (1984) (pf3a pp.15-16).",
         defined_in=[A],
         relations=[
             rel("requires", "near-perfect-combination-scheme", "observed", "pf3a p.15: perfect schemes are the strictest level of the hierarchy"),
         ],
         facets=[msc("05C45", "relatedMatch", "provisional", JUDGE + " (Hamiltonian paths in the transposition graph, p.16)")]),
    dict(id="theorem-7-2-1-3k", label="Theorem 7.2.1.3K (Kruskal-Katona theorem)",
         aliases=["Kruskal-Katona theorem"], type="theorem",
         summary="Among families of N t-combinations, the first N in lexicographic order have the smallest shadow, of size kappa_t N, and the largest upper shadow (pf3a p.18); Knuth credits J. B. Kruskal (1963) and G. Katona (1968), with an earlier incomplete statement by M. P. Schutzenberger (1959) (p.19), and derives it from Theorem 7.2.1.3W.",
         defined_in=[A],
         relations=[
             rel("proves", "shadow", "observed", "pf3a pp.18-19"),
             rel("specialises", "theorem-7-2-1-3w", "observed", "pf3a p.20: K is a corollary of the Wang-Wang theorem"),
         ],
         facets=[
             wd("Q3527102", "exactMatch", "observed", "item labelled 'Kruskal-Katona theorem' (en dash), on face numbers of simplicial complexes"),
             wp("Kruskal–Katona_theorem", "exactMatch", "observed", "same theorem"),
             msc("05D05", "broadMatch", "provisional", JUDGE),
             oeis("A123572", "relatedMatch", "observed", "Kruskal-Macaulay function K_3, which the theorem shows is the minimum shadow size (data equal Table 3, pf3a p.21)"),
         ]),
    dict(id="theorem-7-2-1-3m", label="Theorem 7.2.1.3M (Macaulay's theorem for multicombinations)",
         aliases=["Macaulay's theorem"], type="theorem",
         summary="The multiset analogue of Theorem 7.2.1.3K: the N lexicographically smallest t-multicombinations have the smallest shadow (pf3a p.19), going back to F. S. Macaulay; Whipple's proof method (1928) is the one extended to Theorem 7.2.1.3W (p.22).",
         defined_in=[A],
         relations=[
             rel("proves", "shadow", "observed", "pf3a p.19"),
             rel("specialises", "theorem-7-2-1-3w", "observed", "pf3a p.20"),
             rel("generalises", "theorem-7-2-1-3k", "provisional", "pf3a p.19 presents M as K's counterpart for multicombinations; strict generalisation not stated in these words"),
         ],
         facets=[msc("05D05", "broadMatch", "provisional", JUDGE)]),
    dict(id="theorem-7-2-1-3w", label="Theorem 7.2.1.3W (Wang-Wang theorem on the discrete torus)",
         aliases=["Wang and Wang's theorem"], type="theorem",
         summary="In the discrete torus T(m_1,...,m_n) ordered by cross order, the standard sets (first N points) have the smallest spread and the largest core among all N-point sets; due to Da-Lun Wang and Ping Wang (1977), proved by compression following Whipple (pf3a pp.20-24, with Lemma S on p.23). Theorems 7.2.1.3K and M and Corollary C (the Clements-Lindstrom theorem, p.25) follow from it.",
         defined_in=[A],
         relations=[
             rel("generalises", "theorem-7-2-1-3k", "observed", "pf3a p.20"),
             rel("generalises", "theorem-7-2-1-3m", "observed", "pf3a p.20"),
         ],
         facets=[msc("05D05", "broadMatch", "provisional", JUDGE)]),
    # ---------------------------------------------------------------- 7.2.1.4
    dict(id="integer-partition", label="Partition of an integer",
         aliases=["partition", "integer partition"], type="mathematical-object",
         summary="A way to write n as a sum of positive integers without regard to order, formally a nonincreasing sequence a_1 >= a_2 >= ... summing to n; the number of nonzero terms is its number of parts (pf3b p.1). Other representations: part counts c_1...c_n (p.3), Ferrers diagrams, conjugates, and the rim as an (n,n)-combination with n inversions (pp.3-5). Five of Stanley's Twelvefold Way entries involve partitions (pp.0-1).",
         defined_in=[B], occurs_in=[C],
         relations=[
             rel("counts", "partition-function", "observed", "pf3b p.5: p(n) is the number of partitions of n"),
             rel("counts", "partition-into-m-parts", "observed", "pf3b p.9"),
         ],
         facets=[
             wd("Q1082910", "exactMatch", "observed", "item 'integer partition'"),
             wp("Integer_partition", "exactMatch", "observed", "same notion"),
             msc("05A17", "broadMatch", "observed", "label names combinatorial aspects of partitions of integers"),
             msc("11P81", "broadMatch", "observed", "label names the elementary theory of partitions"),
             oeis("A000041", "relatedMatch", "observed", "the partition numbers count this object; the entry cites Section 7.2.1.4"),
         ]),
    dict(id="partition-function", label="Partition numbers p(n)",
         aliases=["p(n)", "partition function (number theory)"], type="sequence",
         summary="The number of partitions of n, with Euler's generating function P(z) = prod 1/(1-z^k) (pf3b p.5), the pentagonal recurrence (20) (p.6), growth of order A^sqrt(n)/n, Dedekind's functional equation (Theorem 7.2.1.4D) and the Hardy-Ramanujan-Rademacher convergent series (p.8); p(100) = 190,569,292 (p.9).",
         defined_in=[B], occurs_in=[C],
         relations=[
             rel("requires", "pentagonal-number-theorem", "observed", "pf3b p.6: the recurrence (20) for p(n) follows from Euler's identity (18)"),
         ],
         facets=[
             oeis("A000041", "exactMatch", "observed", "data 1,1,2,3,5,7,11,... and citation of Section 7.2.1.4"),
             wd("Q15846551", "exactMatch", "observed", "item 'partition function', number of partitions of an integer, with OEIS ID (P829) A000041"),
             wp("Partition_function_(number_theory)", "exactMatch", "observed", "same function"),
             msc("11P82", "broadMatch", "observed", "label names the analytic theory of partitions"),
             msc("05A17", "relatedMatch", "provisional", JUDGE),
         ]),
    dict(id="partition-into-m-parts", label="Partitions of n into m parts",
         aliases=["{n over m} (Knuth's notation for partitions into exactly m parts)"], type="sequence",
         summary="The count of partitions of n with exactly m parts, Knuth's bracket notation introduced on pf3b p.9 with its recurrence and triangle (Table 2); by conjugation it equals the count with largest part m (p.4). Algorithm 7.2.1.4H generates these partitions; Theorem 7.2.1.4E describes the typical number of parts.",
         defined_in=[B],
         relations=[
             rel("specialises", "partition-function", "observed", "pf3b p.9: summing over m gives p(n)"),
         ],
         facets=[
             oeis("A008284", "closeMatch", "observed", "triangle of partitions of n with greatest part k (equal by conjugation, pf3b p.4); the entry cites Section 7.2.1.4"),
             msc("05A17", "broadMatch", "provisional", JUDGE),
         ]),
    dict(id="ferrers-diagram", label="Ferrers diagram",
         aliases=["Durfee square (largest square subarray)"], type="notation",
         summary="The array of n dots with a_j dots in row j that pictures a partition, named after N. M. Ferrers (1853); its largest square subarray is the Durfee square, after W. P. Durfee (1882) (pf3b p.3, Fig. 28). Replacing dots by boxes gives the tableau shape behind the rim representation (p.4).",
         defined_in=[B],
         relations=[
             rel("requires", "integer-partition", "observed", "pf3b p.3"),
         ],
         facets=[
             wd("Q20202373", "exactMatch", "observed", "item 'Ferrers diagram'"),
             wp("Ferrers_diagram", "exactMatch", "observed", "enwiki sitelink of that item"),
             wd("Q5316364", "relatedMatch", "observed", "Durfee square, defined on the same page"),
             msc("05A17", "broadMatch", "provisional", JUDGE),
         ]),
    dict(id="conjugate-partition", label="Conjugate of a partition",
         aliases=["transpose partition", "alpha^T"], type="mathematical-object",
         summary="The partition obtained by transposing the rows and columns of a Ferrers diagram, so conjugation swaps 'number of parts' with 'largest part' (pf3b p.4, Fig. 28(b)); it explains Algorithm 7.2.1.4H's behaviour and makes H a dual of Algorithm 7.2.1.4P.",
         defined_in=[B],
         relations=[
             rel("requires", "ferrers-diagram", "observed", "pf3b p.4"),
         ],
         facets=[msc("05A17", "broadMatch", "provisional", JUDGE)]),
    dict(id="pentagonal-number-theorem", label="Euler's pentagonal number theorem",
         aliases=["Euler's identity (18) of Section 7.2.1.4"], type="theorem",
         summary="Euler's identity that prod (1 - z^k) has only coefficients 0 and +-1, at the generalised pentagonal exponents (pf3b p.5, eq. (18)), with a Ferrers-diagram proof in exercise 5.1.1-14; it yields the recurrence (20) for p(n) (p.6).",
         defined_in=[B],
         relations=[],
         facets=[
             wd("Q282649", "exactMatch", "observed", "item 'pentagonal number theorem'"),
             wp("Pentagonal_number_theorem", "exactMatch", "observed", "same theorem"),
             oeis("A010815", "exactMatch", "observed", "coefficients of prod (1-q^m), named from Euler's pentagonal theorem"),
             oeis("A001318", "relatedMatch", "observed", "generalized pentagonal numbers; cites Section 7.2.1.4 equation (18)"),
             msc("11P84", "broadMatch", "provisional", JUDGE + " (partition identities)"),
         ]),
    dict(id="partition-gray-code", label="Gray codes for integer partitions",
         aliases=["Savage's Gray code for partitions", "L(m,n) and M(m,n) paths"], type="mathematical-object",
         summary="Listings of all partitions of n in which each step adds 1 to one part and subtracts 1 from another, i.e. moves one Ferrers dot (pf3b p.15); there are 52 for n = 7 and 2,291,100,484 for n = 10, and Carla D. Savage (1989) gave recursive paths L(m,n), M(m,n), patched around the anomaly L(4,6) (pp.15-17, Theorem 7.2.1.4S).",
         defined_in=[B],
         relations=[
             rel("requires", "integer-partition", "observed", "pf3b p.15"),
         ],
         facets=[
             oeis("A095988", "relatedMatch", "observed", "number of Gray codes for partitions of n; data 52, 652, 298896, 2291100484 for n = 7..10 agree with pf3b p.15"),
             msc("05A17", "broadMatch", "provisional", JUDGE),
         ]),
    dict(id="algorithm-7-2-1-4p", label="Algorithm 7.2.1.4P (Partitions in reverse lexicographic order)",
         aliases=["McKay's partition algorithm"], type="algorithm",
         summary="Visits all partitions of n from 'n' down to '11...1', tracking the last part q that exceeds 1; the common case just splits a trailing 2 into 1+1 (pf3b p.2, steps P1-P6, following J. K. S. McKay, 1970). Its step counts are expressed exactly through p(n) on pp.13-14.",
         defined_in=[B],
         relations=[
             rel("requires", "integer-partition", "observed", "pf3b p.2"),
         ],
         facets=[msc("68R05", "broadMatch", "provisional", JUDGE), msc("05A17", "relatedMatch", "provisional", JUDGE)]),
    dict(id="algorithm-7-2-1-4h", label="Algorithm 7.2.1.4H (Partitions into m parts)",
         aliases=["Hindenburg's method"], type="algorithm",
         summary="Visits all partitions of n into exactly m parts in colex order, as in C. F. Hindenburg's 1779 dissertation; usually only a_1 and a_2 change (pf3b p.2, steps H1-H6). It lists partitions in lexicographic order of their conjugates (p.4); Theorem 7.2.1.4H bounds its cost.",
         defined_in=[B],
         relations=[
             rel("requires", "partition-into-m-parts", "observed", "pf3b p.2"),
             rel("requires", "conjugate-partition", "observed", "pf3b p.4: its behaviour is explained by conjugation"),
         ],
         facets=[msc("68R05", "broadMatch", "provisional", JUDGE)]),
    dict(id="theorem-7-2-1-4d", label="Theorem 7.2.1.4D (Dedekind's functional equation for P(z))",
         aliases=["Dedekind's transformation for the partition generating function"], type="theorem",
         summary="The partition generating function satisfies a functional relation (31) expressing ln P(e^-t) through ln P(e^(-4 pi^2/t)) for Re t > 0, so its behaviour near z = 1 follows from its behaviour near 0; derived in the text by Poisson summation (pf3b p.7) and credited to Richard Dedekind (1877), who stated it for his eta function, z^(1/24)/P(z) (p.8). It is the starting point of the Hardy-Ramanujan asymptotics.",
         defined_in=[B],
         relations=[
             rel("requires", "partition-function", "observed", "pf3b p.8"),
         ],
         facets=[
             wd("Q1182161", "relatedMatch", "observed", "Dedekind eta function; pf3b p.8 says Dedekind wrote eta for z^(1/24)/P(z)"),
             msc("11F20", "relatedMatch", "provisional", JUDGE),
             msc("11P82", "broadMatch", "provisional", JUDGE),
         ]),
    dict(id="theorem-7-2-1-4e", label="Theorem 7.2.1.4E (Erdos-Lehner distribution of the number of parts)",
         aliases=["Erdos-Lehner theorem"], type="theorem",
         summary="With C = pi/sqrt(6), the fraction of partitions of n with at most m = sqrt(n) ln n/(2C) + x sqrt(n) parts tends to the double-exponential distribution F(x) = exp(-e^(-Cx)/C); so almost all partitions have about sqrt(n) ln n/(2C) parts (equivalently, largest part). Discovered by P. Erdos and J. Lehner (1941); proved by inclusion-exclusion with bracketing partial sums (pf3b pp.10-11, Fig. 29).",
         defined_in=[B],
         relations=[
             rel("requires", "partition-into-m-parts", "observed", "pf3b pp.9-10"),
         ],
         facets=[msc("05A16", "broadMatch", "provisional", JUDGE), msc("11P82", "relatedMatch", "provisional", JUDGE)]),
    dict(id="theorem-7-2-1-4c", label="Theorem 7.2.1.4C (Cauchy's formula for doubly bounded partitions)",
         aliases=["Cauchy's theorem on partitions in a box"], type="theorem",
         summary="The partitions of n with at most m parts, each at most l, are counted by a q-binomial (Gaussian) coefficient; credited to A. Cauchy (1843), and proved through the rim representation and inversions of multiset permutations (pf3b p.13).",
         defined_in=[B],
         relations=[
             rel("requires", "integer-partition", "observed", "pf3b p.13"),
         ],
         facets=[msc("05A17", "broadMatch", "provisional", JUDGE), msc("05A30", "relatedMatch", "provisional", JUDGE + " (q-binomial coefficients)")]),
    dict(id="theorem-7-2-1-4h", label="Theorem 7.2.1.4H (cost bound for Algorithm H)",
         aliases=[], type="theorem",
         summary="The accumulated cost measure c_m(n) of Algorithm 7.2.1.4H, the sum of j - 1 over its outputs, is at most 3 times the number of partitions it generates plus m, so H's time per partition is bounded although the ratio of cost to output can be m in degenerate cases (pf3b p.14).",
         defined_in=[B],
         relations=[
             rel("analyses", "algorithm-7-2-1-4h", "observed", "pf3b p.14"),
         ],
         facets=[msc("68W40", "broadMatch", "provisional", JUDGE)]),
    dict(id="theorem-7-2-1-4s", label="Theorem 7.2.1.4S (Savage's Gray paths for partitions)",
         aliases=[], type="theorem",
         summary="The recursively defined Gray paths L(m,n) and M(m,n) exist for all partitions with the stated bounds, except for the anomalous L(4,6), which is patched (pf3b p.17), following Carla D. Savage (1989).",
         defined_in=[B],
         relations=[
             rel("proves", "partition-gray-code", "observed", "pf3b p.17"),
         ],
         facets=[msc("05A17", "broadMatch", "provisional", JUDGE)]),
    # ---------------------------------------------------------------- 7.2.1.5
    dict(id="set-partition", label="Partition of a set",
         aliases=["set partition", "equivalence relation (as classes)"], type="mathematical-object",
         summary="A way to write a set as a union of nonempty disjoint blocks; equivalent to an equivalence relation (Section 2.3.3) and encoded canonically by a restricted growth string (pf3b pp.25-26). Appears as coalitions, cache-hit patterns and rhyme schemes (p.26).",
         defined_in=[C],
         relations=[
             rel("counts", "bell-number", "observed", "pf3b p.28"),
             rel("counts", "stirling-subset-number", "observed", "pf3b p.34: partitions with exactly m blocks"),
         ],
         facets=[
             wd("Q381060", "exactMatch", "observed", "item 'partition of a set'"),
             wp("Partition_of_a_set", "exactMatch", "observed", "same notion"),
             msc("05A18", "broadMatch", "observed", "label names partitions of sets"),
             oeis("A000110", "relatedMatch", "observed", "Bell numbers count set partitions; entry cites Section 7.2.1.5"),
         ]),
    dict(id="restricted-growth-string", label="Restricted growth string",
         aliases=["RGS"], type="notation",
         summary="A string a_1...a_n with a_1 = 0 and a_{j+1} <= 1 + max(a_1..a_j), which encodes a set partition by giving each element the number of its block in order of first appearance (pf3b p.26, condition (4)); Algorithm 7.2.1.5H generates them and the set-partition Gray codes change one digit at a time (p.27).",
         defined_in=[C],
         relations=[
             rel("requires", "set-partition", "observed", "pf3b p.26"),
         ],
         facets=[msc("05A18", "broadMatch", "provisional", JUDGE), msc("68R15", "relatedMatch", "provisional", JUDGE)]),
    dict(id="bell-number", label="Bell numbers",
         aliases=["varpi_n (Knuth's notation, after Comtet)", "exponential numbers", "Peirce's triangle"], type="sequence",
         summary="The number of partitions of an n-element set, written varpi_n (pf3b p.28); computed by C. S. Peirce's triangle (12) and its recurrence (13), satisfying Matsunaga's recurrence (14) and W. A. Whitworth's exponential generating function exp(e^z - 1) (15) (pp.28-29), Dobinski's series (16) (p.29), and estimated by the saddle point method (pp.29-33). Kramp's 1796 table erred at the coefficient 115975 (p.29).",
         defined_in=[C],
         relations=[],
         facets=[
             oeis("A000110", "exactMatch", "observed", "data 1,1,2,5,15,52,203,877,4140,21147,115975,...; the 15 partitions of a 4-set and Kramp's 115975 agree with pf3b pp.26-29"),
             wd("Q816063", "exactMatch", "observed", "item 'Bell number' with OEIS ID (P829) A000110"),
             wp("Bell_number", "exactMatch", "observed", "same sequence"),
             msc("11B73", "broadMatch", "observed", "label names Bell and Stirling numbers"),
             oeis("A011971", "relatedMatch", "observed", "Aitken's array (Peirce's or the Bell triangle), citing Section 7.2.1.5; Knuth's triangle (12) on pf3b p.28"),
             wd("Q3998567", "relatedMatch", "observed", "Bell triangle, the same array as Peirce's triangle (12)"),
         ]),
    dict(id="stirling-subset-number", label="Stirling numbers of the second kind (set partitions into m blocks)",
         aliases=["{n over m} for set partitions", "Stirling subset numbers"], type="sequence",
         summary="The number of partitions of an n-set into exactly m blocks; pf3b pp.34-36 estimates them uniformly in m by the saddle point method (an asymptotic expansion first obtained by Moser and Wyman, 1957), locates the block count of the largest one (eq. (47)) and compares it with the Bell number.",
         defined_in=[C],
         relations=[
             rel("specialises", "bell-number", "observed", "pf3b p.34: summing over m gives varpi_n"),
         ],
         facets=[
             oeis("A008277", "exactMatch", "observed", "triangle of Stirling numbers of the second kind, S2(n,k)"),
             wd("Q2601117", "exactMatch", "observed", "item 'Stirling number of the second kind' with OEIS ID (P829) A008277"),
             wp("Stirling_numbers_of_the_second_kind", "exactMatch", "observed", "same numbers"),
             msc("11B73", "broadMatch", "observed", "label names Bell and Stirling numbers"),
         ]),
    dict(id="set-partition-gray-code", label="Gray codes for set partitions",
         aliases=["Ehrlich's set-partition Gray code", "Ruskey's Gray code for m-block partitions"], type="mathematical-object",
         summary="Listings of restricted growth strings that change one digit per step: Gideon Ehrlich's (1973) scheme appends digits alternately upward and downward, and Frank Ruskey's (1993) recursions do the same for partitions with exactly m blocks; in both, a changed digit moves by 1 or jumps between its extreme values (pf3b pp.27-28).",
         defined_in=[C],
         relations=[
             rel("requires", "restricted-growth-string", "observed", "pf3b p.27"),
         ],
         facets=[msc("05A18", "broadMatch", "provisional", JUDGE), msc("68R05", "relatedMatch", "provisional", JUDGE)]),
    dict(id="random-set-partition", label="Random set partitions",
         aliases=["Stam's method"], type="mathematical-object",
         summary="The typical shape of a uniformly random partition of an n-set (pf3b pp.36-38, Fig. 35): the numbers of k-blocks behave roughly like independent counts with small variance, and the largest block and the block containing element 1 have simple limiting laws (Haigh, Sachkov, Yakubovich, Pittel); A. J. Stam's 1983 method samples one by drawing a number M of urns and n uniform digits below M (p.38).",
         defined_in=[C],
         relations=[
             rel("requires", "set-partition", "observed", "pf3b p.36"),
             rel("requires", "bell-number", "observed", "pf3b p.38: Stam's urn probabilities sum to 1 by Dobinski's formula"),
         ],
         facets=[msc("60C05", "broadMatch", "provisional", JUDGE), msc("05A18", "relatedMatch", "provisional", JUDGE)]),
    dict(id="multiset-partition", label="Partitions of a multiset (multipartitions)",
         aliases=["multipartition", "vector partition", "bipartition", "tripartition"], type="mathematical-object",
         summary="Ways to split a multiset into submultisets, equivalently to write a vector of nonnegative integers as a sum of such vectors; integer and set partitions are its two extreme cases, P. A. MacMahon began the subject, and p(n_1,...,n_m) counts them (pf3b pp.38-39, values (55)). Algorithm 7.2.1.5M generates them, and they connect with radix sorting (p.40).",
         defined_in=[C],
         relations=[
             rel("generalises", "integer-partition", "observed", "pf3b p.38: partitions of n are partitions of a multiset of n equal elements"),
             rel("generalises", "set-partition", "observed", "pf3b p.38: the other extreme case"),
         ],
         facets=[msc("05A17", "broadMatch", "provisional", JUDGE), msc("05A18", "broadMatch", "provisional", JUDGE)]),
    dict(id="algorithm-7-2-1-5h", label="Algorithm 7.2.1.5H (Restricted growth strings in lexicographic order)",
         aliases=["Hutchinson's algorithm"], type="algorithm",
         summary="Visits all partitions of {1,...,n} as restricted growth strings in lexicographic order, keeping b_j = 1 + max(a_1..a_{j-1}); the scheme is credited to George Hutchinson (1963) (pf3b p.26, steps H1-H6); exercise 47 shows its expensive steps are rare.",
         defined_in=[C],
         relations=[
             rel("requires", "restricted-growth-string", "observed", "pf3b p.26"),
         ],
         facets=[msc("68R05", "broadMatch", "provisional", JUDGE), msc("05A18", "relatedMatch", "provisional", JUDGE)]),
    dict(id="algorithm-7-2-1-5m", label="Algorithm 7.2.1.5M (Multipartitions in decreasing lexicographic order)",
         aliases=[], type="algorithm",
         summary="Visits all partitions of a multiset {n_1*1,...,n_m*m} with a stack of (component, unpartitioned amount, current part) triples and frame pointers, repeatedly subtracting the largest permissible part and backtracking (pf3b pp.39-40, steps M1-M6).",
         defined_in=[C],
         relations=[
             rel("requires", "multiset-partition", "observed", "pf3b p.39"),
         ],
         facets=[msc("68R05", "broadMatch", "provisional", JUDGE)]),
]


def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def entry(d):
    return "{ " + ", ".join(f"{k} = {q(v)}" for k, v in d.items()) + " }"


def render(c, known):
    lines = [f"id = {q(c['id'])}", f"label = {q(c['label'])}",
             "aliases = [" + ", ".join(q(a) for a in c.get("aliases", [])) + "]",
             f"type = {q(c['type'])}", f'summary = """{c["summary"]}"""',
             "defined_in = [" + ", ".join(q(u) for u in c["defined_in"]) + "]",
             "occurs_in = [" + ", ".join(q(u) for u in c.get("occurs_in", [])) + "]"]
    rs = c.get("relations", [])
    lines.append("relations = [" + ("\n  " + ",\n  ".join(entry(r) for r in rs) + "\n" if rs else "\n\n") + "]")
    fs = c.get("facets", [])
    lines.append("facets = [" + ("\n  " + ",\n  ".join(entry(f) for f in fs) + "\n" if fs else "\n\n") + "]")
    lines.append('merged_into = ""')
    missing = sorted({r["to"] for r in rs if r["to"] not in known})
    lines.append("# targets not (yet) recorded as concepts: " + (", ".join(missing) if missing else "none"))
    return "\n".join(lines) + "\n"


def main():
    root = pathlib.Path("inventory/concepts")
    known = {p.stem for p in root.glob("*.toml")} | {c["id"] for c in CONCEPTS}
    for c in CONCEPTS:
        (root / f"{c['id']}.toml").write_text(render(c, known))
    print(len(CONCEPTS), "concept records written")


if __name__ == "__main__":
    main()
