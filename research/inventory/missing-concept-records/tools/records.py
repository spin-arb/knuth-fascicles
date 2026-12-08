#!/usr/bin/env python3
"""Concept records for the targets other records already point to (claim missing-concept-records).

Each record below was read in this investigation on the pinned, digest-checked draft named in its
evidence (sources/registry.tsv), at the printed page given; words are our own, formulas and numbers
are facts. MSC2020 codes are looked up in the pinned MSC_2020.csv (path given as the first
argument; sha256 f7c889354c20...d3c78c) and the run fails if a code is missing; the label written
into the evidence is the authority's own `text` field. Placements are one reader's classification
judgement and stay `provisional`.

Usage: records.py MSC_2020.csv [--write]   (without --write: check only, print what would change)
"""
import csv
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CONCEPTS = ROOT / "inventory/concepts"
MSC_SHA = "f7c889354c202551fe01f89bad2ae95ccadec4c57ac1f6f9de38bbd658d3c78c"
INV = "research/inventory/missing-concept-records"

SRC = {
    "pf2b": ("fasc2b.ps.gz", "pf2b:7.2.1.2"),
    "pf3a": ("fasc3a.ps.gz", "pf3a:7.2.1.3"),
    "pf3b": ("fasc3b.ps.gz", "pf3b:7.2.1.4"),
    "pf3b5": ("fasc3b.ps.gz", "pf3b:7.2.1.5"),
    "pf4a": ("fasc4a.ps.gz", "pf4a:7.2.1.6"),
    "pf1a": ("fasc1a.ps.gz", "pf1a:7.1.3"),
    "pf5c": ("fasc5c.ps.gz", "pf5c:7.2.2.1"),
    "pf7a": ("fasc7a.ps.gz", "pf7a:7.2.2.3"),
    "pf9b": ("fasc9b.ps.gz", "pf9b:7.2.2.8"),
}


def C(kind, src, page, text):
    work = src.rstrip("5") if src == "pf3b5" else src
    return {"kind": kind, "text": text, "at": f"{work}:p{page}", "standing": "observed",
            "evidence": f"sources/registry.tsv:{SRC[src][0]} p.{page}"}


def R(rel, to, src, page, note):
    return {"rel": rel, "to": to, "standing": "observed",
            "evidence": f"{SRC[src][1]} p.{page} (sources/registry.tsv:{SRC[src][0]}): {note}"}


def Rp(rel, to, note):
    return {"rel": rel, "to": to, "standing": "provisional", "evidence": f"classification judgement: {note}"}


# (code, match, basis); basis says what in the located content the placement rests on
RECORDS = [
    # ---- the eight dangling relation targets -------------------------------------------------
    dict(id="doubly-linked-list", label="Doubly linked list", aliases=["two-way linked list"],
         type="data-structure",
         summary="A list whose nodes each carry links to both predecessor and successor (LLINK and RLINK), so a node can be removed or reinserted in constant time given only its address; Knuth's 'old standby' from Section 2.2.5, the substrate of dancing links.",
         defined_in=[], occurs_in=["pf3a:7.2.1.3", "pf4a:7.2.1.6", "pf5c:7.2.2.1", "pf7a:7.2.2.3"],
         content=[
             C("definition", "pf5c", 1, "Each node X has predecessor LLINK(X) and successor RLINK(X); deleting X sets RLINK(LLINK(X)) to RLINK(X) and LLINK(RLINK(X)) to LLINK(X), and the point of 7.2.2.1 is that X's own links can then restore it."),
             C("construction", "pf4a", 24, "Arc lists of a graph made doubly linked so that arcs can be deleted and restored; arc number v-1 is the header node of vertex v's list."),
             C("construction", "pf3a", 27, "Combinations represented indirectly in a doubly linked list with arrays l[0..n] and r[0..n] to speed up a generation step."),
             C("construction", "pf7a", 58, "For CSP domains it is one of three natural representations, with bit vectors and sparse sets; Knuth calls it 'our old standby from Section 2.2.5'."),
             C("limitation", "pf7a", 60, "A sequentially accessed DOM array is more cache-friendly than a doubly linked list."),
             C("limitation", "pf7a", 61, "Sparse-set arrays can do many of the jobs of doubly linked lists without more space, which motivates dancing cells."),
         ],
         relations=[],
         msc=[("68P05", "broadMatch", "a pointer data structure (pf5c p.1, pf7a p.58)")]),
    dict(id="heap", label="Heap (heap-ordered array)", aliases=["heap ordered array", "binary heap"],
         type="data-structure",
         summary="An array a[1..n] kept so that each entry is at least as large as its two children, a[floor(j/2)] >= a[j], giving an implicit binary tree with the maximum at the root; Knuth refers to Section 5.2.3 and Algorithm 5.2.3H for it and reuses it as a cost cutoff in Algorithm 7.2.2.1C$.",
         defined_in=[], occurs_in=["pf1a:7.1.3", "pf5c:7.2.2.1"],
         content=[
             C("definition", "pf5c", 53, "Heap order: BEST[floor(j/2)] >= BEST[j] for 1 <= floor(j/2) < j <= K (citing Eq. 5.2.3); BEST[1] is then the largest of the K least costs, and a new smaller cost is sifted in as in Algorithm 5.2.3H."),
             C("definition", "pf1a", 32, "An example of an implicit data structure: node j's parent is node floor(j/2), so no pointers are stored; the heap with n = 1 is rooted at node 1, in contrast with the sideways heap whose leaves are the odd numbers."),
         ],
         relations=[],
         msc=[("68P05", "broadMatch", "an implicit tree data structure (pf1a p.32)"), ("68P10", "relatedMatch", "the structure of heapsort and of priority selection (pf5c p.53 cites Algorithm 5.2.3H)")]),
    dict(id="branch-and-bound", label="Branch and bound", aliases=["branch-and-bound"],
         type="technique",
         summary="Backtrack search for a least-cost solution that discards a partial solution as soon as a lower bound on the cost of every completion reaches the current cutoff. The name is a classification: Knuth's text in 7.2.2.1 describes the cutoff and lower bounds of Algorithm C$ without using it.",
         defined_in=[], occurs_in=["pf5c:7.2.2.1"],
         content=[
             C("method", "pf5c", 54, "Algorithm C$ branches on an item as Algorithm C does, keeps a cutoff T (the K-th least cost so far), and abandons a branch when the cost so far plus a problem-specific lower bound on any completion is at least T (pp.53-54)."),
         ],
         relations=[R("requires", "backtracking", "pf5c", 54, "the cutoff is applied inside a backtrack search")],
         msc=[("90C57", "broadMatch", "the authority's label names branch-and-bound; basis pf5c pp.53-54")]),
    dict(id="involution", label="Involution", aliases=["permutation of order 2 (or the identity)", "self-inverse permutation"],
         type="mathematical-object",
         summary="A permutation equal to its own inverse, so it consists of fixed points and 2-cycles; a fixed-point-free one is Knuth's fullswap. Knuth refers to Sections 1.3.3 and 5.1.4 for it; in 7.2.2.8 Enigma's plugboard is one.",
         defined_in=[], occurs_in=["pf9b:7.2.2.8"],
         content=[
             C("definition", "pf9b", 1, "A permutation of order 2; with no fixed points as well (a derangement) it is a fullswap, and fullswaps correspond to perfect matchings."),
             C("example", "pf9b", 6, "Enigma's plugboard permutation interchanged up to 13 pairs of letters and fixed the rest, so x maps to y exactly when y maps to x and one variable can stand for both in the satisfiability encoding."),
         ],
         relations=[],
         msc=[("05A05", "broadMatch", "a class of permutations (pf9b p.1)"), ("20B30", "relatedMatch", "elements of order at most 2 in the symmetric group")]),
    dict(id="multiset-permutation", label="Permutation of a multiset", aliases=["multiset permutation", "permutations of {n1*x1,...,nt*xt}"],
         type="mathematical-object",
         summary="An arrangement in a row of all the elements of a multiset, equal elements being indistinguishable; Algorithm 7.2.1.2L visits them in lexicographic order. (s,t)-combinations as bit strings and partitions of n via the rim are both permutations of a two-letter multiset.",
         defined_in=["pf2b:7.2.1.2"], occurs_in=["pf3a:7.2.1.3", "pf3b:7.2.1.4"],
         content=[
             C("definition", "pf2b", 1, "Algorithm L takes a1 <= ... <= an and visits all permutations of the multiset {a1,...,an} in lexicographic order; for {1,2,2,3} there are 12 of them, beginning 1223, 1232, 1322."),
             C("construction", "pf3a", 4, "(s,t)-combinations in bit-string form are exactly the permutations of the multiset {s*0, t*1}, so Algorithm L generates them."),
             C("construction", "pf3b", 5, "Partitions of n correspond one-to-one to the permutations of {n*0, n*1} with exactly n inversions (the rim's bit string)."),
         ],
         relations=[],
         msc=[("05A05", "broadMatch", "permutations and words (pf2b p.1)")]),
    dict(id="perfect-matching-problem", label="Perfect matching problem", aliases=["perfect matching", "X2C problem"],
         type="problem",
         summary="Find a set of edges of a graph that contains every vertex exactly once; it is the exact cover problem whose options all have size 2 (X2C). Knuth defers efficient algorithms to Section 7.5.5.",
         defined_in=[], occurs_in=["pf5c:7.2.2.1", "pf9b:7.2.2.8"],
         content=[
             C("definition", "pf5c", 38, "X2C: every option has two items, viewed as the edge between them; a solution is a perfect matching, a set of edges containing each vertex exactly once."),
             C("data", "pf5c", 38, "The complete graph K_2q has (2q-1)(2q-3)...(3)(1) = (2q)!/(2^q q!) perfect matchings; K_8 has 105."),
             C("example", "pf9b", 1, "Fullswaps (fixed-point-free involutions) correspond to perfect matchings."),
         ],
         relations=[],
         msc=[("05C70", "broadMatch", "the authority's label names matching (pf5c p.38)")]),
    dict(id="set-cover-problem", label="Set cover problem", aliases=["cover problem", "covering problem"],
         type="problem",
         summary="Choose options so that every item is covered at least once (usually as few or as cheap options as possible). In 7.2.2.1 it is the special case of MCC with multiplicity interval [1..M] and no secondary items, the 'cover problem' Knuth assigns to Section 7.2.2.6.",
         defined_in=[], occurs_in=["pf5c:7.2.2.1"],
         content=[
             C("definition", "pf5c", 29, "MCC with u_j = 1 and v_j = M for every primary item and no secondary items is the classical cover problem: every item covered at least once."),
         ],
         relations=[],
         msc=[("05B40", "broadMatch", "packing and covering (pf5c p.29)"), ("90C27", "relatedMatch", "the optimisation version")]),
    # ---- terms of the pf3b exercise-semantics sidecar -------------------------------------------
    dict(id="generating-function", label="Generating function", aliases=["ordinary generating function", "power series generating function"],
         type="technique",
         summary="Encode a sequence a_0, a_1, ... as the power series sum a_n z^n and count by manipulating series; the chief tool of 7.2.1.4, from Euler's P(z) = prod 1/(1 - z^k) to the multivariate series of the exercises. Knuth treats the technique itself in Section 1.2.9.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("history", "pf3b", 5, "Euler counted partitions of various kinds through their generating functions in papers of 1741 and later."),
             C("formula", "pf3b", 5, "Partitions of n: sum p(n) z^n = 1/((1-z)(1-z^2)(1-z^3)...) = P(z), equation (17)."),
             C("example", "pf3b", 52, "Answer 12 proves Euler's distinct-parts/odd-parts theorem by cancelling factors in (1+z)(1+z^2)(1+z^3)... = 1/((1-z)(1-z^3)(1-z^5)...)."),
         ],
         relations=[],
         msc=[("05A15", "broadMatch", "the authority's label names generating functions")]),
    dict(id="z-nomial-theorem", label="z-nomial (q-binomial) theorem", aliases=["q-nomial theorem", "q-binomial theorem"],
         type="theorem",
         summary="The q-analogue of the binomial theorem, expanding a finite product prod (1 + x z^k) as a sum of z-nomial (Gaussian) coefficients; Knuth's form is answer 1.2.6-58, and in 7.2.1.4 it is reached through joint partitions and used for Cauchy's distinct-parts count.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 53, "Answer 17(c): counting joint partitions with t parts in two ways yields a form of the general z-nomial theorem of answer 1.2.6-58."),
             C("formula", "pf3b", 57, "Answer 40: partitions into m distinct parts all less than l have generating function z^(m(m+1)/2) times the z-nomial coefficient (l choose m)_z, 'essentially the z-nomial theorem'."),
         ],
         relations=[],
         msc=[("05A30", "broadMatch", "a q-identity"), ("11B65", "relatedMatch", "the authority's label names q-identities")]),
    dict(id="distinct-part-partition", label="Partition into distinct parts", aliases=["strict partition", "q(n)"],
         type="mathematical-object",
         summary="A partition of n whose parts are all different, a_1 > a_2 > ...; their number q(n) has generating function prod (1 + z^k), equal by Euler to the number of partitions into odd parts.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("formula", "pf3b", 19, "Exercise 21: q(n), the number of partitions of n into distinct parts, can be computed from p(0), ..., p(n)."),
             C("theorem", "pf3b", 18, "Exercise 12 (Euler 1750): partitions of n into distinct parts are equinumerous with partitions into odd parts; 5 = 4+1 = 3+2 against 5 = 3+1+1 = 1+1+1+1+1."),
             C("formula", "pf3b", 57, "Answer 40 (Cauchy): partitions into m distinct parts less than l are counted by z^(m(m+1)/2) (l choose m)_z."),
         ],
         relations=[Rp("specialises", "integer-partition", "a partition with the extra condition that parts differ")],
         msc=[("05A17", "broadMatch", "partitions of integers"), ("11P81", "relatedMatch", "elementary theory of partitions")]),
    dict(id="rim-representation", label="Rim representation of a partition", aliases=["rim", "(p1...pt; q1...qt) form"],
         type="notation",
         summary="Represent a partition by the boundary path of its Ferrers diagram drawn as boxes, a bit string with n 0s and n 1s and exactly n inversions; grouping the runs gives the compact form (p1...pt; q1...qt) when the partition has t distinct parts.",
         defined_in=["pf3b:7.2.1.4"], occurs_in=[],
         content=[
             C("definition", "pf3b", 4, "Replace the dots of the Ferrers diagram by boxes (a tableau shape as in 5.1.4) and walk the rim; down steps are 0s, right steps are 1s."),
             C("theorem", "pf3b", 5, "The rim's bit string has exactly n inversions, and every permutation of {n*0, n*1} with n inversions arises from one partition of n."),
             C("formula", "pf3b", 51, "Answer 8: conjugation reverses and complements the bit string, so it swaps and reverses the p's and q's."),
         ],
         relations=[R("requires", "ferrers-diagram", "pf3b", 4, "the rim is the boundary of the diagram")],
         msc=[("05A17", "broadMatch", "a representation of integer partitions")]),
    dict(id="hook", label="Hook (of a Ferrers diagram)", aliases=["hooks"],
         type="mathematical-object",
         summary="An L-shaped set of cells consisting of a diagonal cell with the cells to its right and below it; a self-conjugate diagram splits into disjoint hooks of distinct odd sizes, and Sylvester's correspondence centres the dots of odd parts into hooks.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("construction", "pf3b", 53, "Answer 15: a self-conjugate partition of trace k splits into k hooks, giving a partition of n into k distinct odd parts."),
             C("construction", "pf3b", 52, "Answer 14: Sylvester's correspondence centres the dots of a partition into odd parts and divides them into disjoint hooks to read off a partition into distinct parts."),
         ],
         relations=[R("requires", "ferrers-diagram", "pf3b", 53, "hooks are taken in the diagram")],
         msc=[("05A17", "broadMatch", "a part of a partition's diagram")]),
    dict(id="durfee-square", label="Durfee square", aliases=["trace of a partition (its side)"],
         type="mathematical-object",
         summary="The largest square of dots contained in a Ferrers diagram, named after W. P. Durfee (1882); its side k, the largest index with a_k >= k, is the partition's trace. Cutting it out leaves two partitions with parts at most k.",
         defined_in=["pf3b:7.2.1.4"], occurs_in=[],
         content=[
             C("definition", "pf3b", 3, "The largest square subarray of the Ferrers diagram; 8887211 has a 4 x 4 Durfee square (Fig. 28(a))."),
             C("definition", "pf3b", 4, "It has k^2 dots, where k is the largest subscript with a_k >= k; Knuth calls k the trace."),
             C("formula", "pf3b", 53, "Answer 16: removing the square leaves two independent partitions with largest part at most k, giving prod 1/(1 - w z^m) = sum_k w^k z^(k^2) / ((1-z)...(1-z^k)(1-wz)...(1-wz^k))."),
             C("history", "pf3b", 3, "Named after W. P. Durfee, Johns Hopkins University Circular 2 (December 1882)."),
         ],
         relations=[R("requires", "ferrers-diagram", "pf3b", 3, "a square inside the diagram")],
         msc=[("05A17", "broadMatch", "partitions of integers")]),
    dict(id="poisson-summation-formula", label="Poisson summation formula", aliases=["Poisson's formula"],
         type="theorem",
         summary="sum_n f(n) equals sum_m of the Fourier transform of f at m, under conditions on f; Knuth uses it to prove Dedekind's functional equation for P(z) (Theorem 7.2.1.4D) and in exercises 26-27.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 7, "Stated with two alternative sufficient conditions on f; the function (27) built from ln P(e^-t) satisfies both, which proves Theorem D."),
             C("limitation", "pf3b", 7, "Knuth notes it is not a panacea for every summation problem."),
             C("history", "pf3b", 7, "S. D. Poisson, Journal de l'Ecole Royale Polytechnique 12 (1823)."),
         ],
         relations=[],
         msc=[("42A38", "broadMatch", "a statement about Fourier transforms")]),
    dict(id="hardy-ramanujan-rademacher-formula", label="Hardy-Ramanujan-Rademacher formula", aliases=["Rademacher's series for p(n)"],
         type="theorem",
         summary="A convergent series for p(n) whose k-th term involves a modified Bessel function I_{3/2} and coefficients A_k(n); Hardy and Ramanujan found its asymptotic form (1918) and Rademacher made it convergent (1937). Equation (32) of 7.2.1.4.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("formula", "pf3b", 8, "p(n) = (2 pi / (24n - 1)^(3/4)) sum_{k>=1} (A_k(n)/k) I_{3/2}((pi/k) sqrt((2/3)(n - 1/24))), equation (32), with A_k(n) given by (34)."),
             C("cost", "pf3b", 9, "Odlyzko observed that for large n it is a near-optimal way to compute p(n) exactly."),
             C("history", "pf3b", 8, "G. H. Hardy and S. Ramanujan, Proc. London Math. Soc. (2) 17 (1918); H. Rademacher, 43 (1937)."),
         ],
         relations=[R("requires", "theorem-7-2-1-4d", "pf3b", 8, "the asymptotics rest on the behaviour of P(z) near z = 1")],
         msc=[("11P82", "broadMatch", "analytic theory of partitions")]),
    dict(id="gaussian-binomial-coefficient", label="z-nomial (Gaussian binomial) coefficient", aliases=["q-nomial coefficient", "Gaussian polynomial", "q-binomial coefficient"],
         type="mathematical-object",
         summary="The polynomial (n choose k)_z = (1-z^n)...(1-z^(n-k+1)) / ((1-z)...(1-z^k)), the generating function of partitions fitting in a k x (n-k) box; it reduces to the binomial coefficient at z = 1.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4", "pf3b:7.2.1.5"],
         content=[
             C("formula", "pf3b", 57, "Answer 38: partitions with exactly m parts and largest part l have generating function z^(l+m-1) times the z-nomial coefficient (l+m-2 choose m-1)_z."),
             C("formula", "pf3b5", 73, "In 7.2.1.5 (answer on rook placements) q-nomial coefficients in y count free cells, giving y^((m-r)(n-r)) m!_y n!_y / ((m-r)!_y (n-r)!_y r!_y)."),
         ],
         relations=[],
         msc=[("05A30", "broadMatch", "q-calculus"), ("11B65", "relatedMatch", "binomial coefficients and q-identities")]),
    dict(id="random-generation", label="Random generation of combinatorial objects", aliases=["uniform random sampling"],
         type="technique",
         summary="Produce one object of a class uniformly at random, typically by choosing parts with probabilities proportional to counts; for partitions Knuth gives Nijenhuis and Wilf's algorithm on the part-count representation, using a table of p(0..n).",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("method", "pf3b", 21, "Exercise 47 (Nijenhuis and Wilf 1975): with p(0..n) tabulated, the algorithm builds the part counts c1...cn of a random partition step by step; answer 47 shows a pair (j, k) is chosen with probability k p(m - jk)/(m p(m))."),
             C("theorem", "pf3b", 58, "Answer 47: by induction on n each partition arises with probability 1/p(n)."),
             C("cost", "pf3b", 58, "Answer 48: average running time of order n^(3/2); a more precise analysis is called desirable."),
         ],
         relations=[Rp("applied-to", "integer-partition", "exercise 47 samples partitions")],
         msc=[("68W20", "broadMatch", "a randomized algorithm"), ("05A17", "relatedMatch", "applied to integer partitions in 7.2.1.4")]),
    dict(id="ranking-and-unranking", label="Ranking and unranking", aliases=["unranking", "rank of an object in a generation order"],
         type="technique",
         summary="Map an object to its position in a generation order (ranking) or a position back to its object (unranking) by counting how many objects precede it, so the millionth item can be found without generating the first 999,999.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("example", "pf3b", 22, "Exercises 52-53: the millionth partition generated by Algorithm P for n = 64 and by Algorithm H for m = 32, n = 100, from hints that write p(64) - 1000000 and 999999 as sums of doubly bounded partition counts."),
             C("method", "pf3b", 59, "Answer 52: in lexicographic order count the partitions with a_1 below a candidate, then with a_2 below a candidate, and so on; the answer for n = 64 is 14 11 9 6 4 3 2 1^15."),
         ],
         relations=[Rp("applied-to", "integer-partition", "exercises 52-53 rank partitions")],
         msc=[("68R05", "broadMatch", "combinatorial algorithms"), ("05A17", "relatedMatch", "applied to partitions in 7.2.1.4")]),
    dict(id="bulgarian-solitaire", label="Bulgarian solitaire", aliases=[],
         type="puzzle",
         summary="A process on partitions: remove one card from each pile and form a new pile from them; every start ends in a cycle, and for triangular n = 1 + ... + m it reaches the fixed staircase m(m-1)...1 in at most m(m-1) steps.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 25, "Exercise 70: n cards in piles; each step takes one card from every pile to form a new pile, mapping partitions of n to partitions of n."),
             C("theorem", "pf3b", 64, "Answer 70: since the map is on a finite set the process reaches a cycle; many steps act as a cyclic shift of each northeast-southwest diagonal of the Ferrers diagram."),
             C("theorem", "pf3b", 65, "Answer 71: when n = 1 + ... + m the start (m-1)(m-1)(m-2)...211 is at distance m(m-1) from the cyclic state, the maximum (Igusa 1985, Etienne 1991); Griggs and Ho conjectured a general maximum, verified for n <= 100."),
         ],
         relations=[R("exemplifies", "integer-partition", "pf3b", 25, "a dynamical system on partitions of n")],
         msc=[("05A17", "broadMatch", "acts on integer partitions"), ("00A08", "relatedMatch", "a card game")]),
    dict(id="twelvefold-way", label="The Twelvefold Way", aliases=["12-fold way"],
         type="problem",
         summary="Stanley's 2 x 2 x 3 array of counting problems for placing n balls into m urns: balls labelled or not, urns labelled or not, and at most one, at least one or any number of balls per urn; Knuth opens 7.2.1.4 with it (Table 1) and notes that the five entries left after earlier sections all involve partitions.",
         defined_in=["pf3b:7.2.1.4"], occurs_in=[],
         content=[
             C("definition", "pf3b", 0, "Table 1: the twelve cases, with entries such as n-tuples of m things, n-combinations, n-multicombinations, compositions of n into m parts, set partitions and integer partitions."),
             C("history", "pf3b", 0, "From R. P. Stanley, Enumerative Combinatorics (1986)."),
             C("example", "pf3b", 17, "Exercise 1 asks for the total count in each of the twelve problems; n-tuples of m things number m^n."),
         ],
         relations=[R("requires", "integer-partition", "pf3b", 1, "the five remaining entries all involve partitions")],
         msc=[("05A15", "broadMatch", "exact enumeration"), ("05A10", "relatedMatch", "the closed forms are factorial and binomial expressions")]),
    dict(id="optimally-balanced-partition", label="Optimally balanced partition", aliases=["balanced partition"],
         type="mathematical-object",
         summary="The partition of n into m parts whose parts differ by at most 1, namely ceil(n/m) ... floor(n/m); it is unique, the smallest partition into m parts in the majorization order, and maximises the product of the parts.",
         defined_in=["pf3b:7.2.1.4"], occurs_in=[],
         content=[
             C("definition", "pf3b", 17, "Exercise 3: a_1 + ... + a_m is optimally balanced if |a_i - a_j| <= 1 for all i, j; there is exactly one such partition for each n and m."),
             C("theorem", "pf3b", 64, "Answer 68: the largest product of m parts summing to n is attained only by the optimally balanced partition."),
             C("example", "pf3b", 23, "Exercise 56 uses ceil(n/m)...floor(n/m) as the bottom of a majorization interval."),
         ],
         relations=[R("specialises", "partition-into-m-parts", "pf3b", 17, "one distinguished partition into m parts"), R("requires", "majorization", "pf3b", 23, "it is the minimum in the dominance order")],
         msc=[("05A17", "broadMatch", "partitions of integers")]),
    dict(id="binary-tree-traversal", label="Tree traversal order (preorder of a binary tree)", aliases=["preorder", "tree traversal"],
         type="technique",
         summary="Visiting the nodes of a binary tree in a fixed order (preorder, inorder, postorder) as in Section 2.3.1; in 7.2.1.4 two binary trees contain all partitions, and preorder of the second gives lexicographic order.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("construction", "pf3b", 18, "Exercise 10: (a) a binary tree containing every partition of every integer and (b) one containing all partitions of a given n."),
             C("theorem", "pf3b", 52, "Answer 10: in (b) the partitions into m parts sit on level n - m in lexicographic order, and preorder of the whole tree gives lexicographic order."),
         ],
         relations=[],
         msc=[("05C05", "broadMatch", "trees"), ("68P05", "relatedMatch", "tree structures")]),
    dict(id="restricted-partition", label="Partition with restricted parts", aliases=["partition into parts from a given set", "making change"],
         type="mathematical-object",
         summary="A partition whose parts come from a prescribed set, possibly with a bound on each multiplicity; its generating function is the product of the corresponding factors, as in counting the ways to make change.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("example", "pf3b", 52, "Answer 11: one euro can be paid with coins of 1, 2, 5, 10, 20, 50 and 100 cents in 4563 ways, the coefficient of z^100 in 1/((1-z)(1-z^2)(1-z^5)...(1-z^100)); with at most two of each coin, in 7 ways."),
             C("formula", "pf3b", 52, "In prod_k (1 + z^k + z^2k)(1 + z^2k + z^4k)(1 + z^5k + z^10k) the coefficient of z^(10n) is 2^(n+1) - 1 and that of z^(10n-1) is 2^n (citing Polya 1956)."),
         ],
         relations=[Rp("specialises", "integer-partition", "parts limited to a set")],
         msc=[("05A17", "broadMatch", "partitions of integers"), ("11P81", "relatedMatch", "elementary partition theory")]),
    dict(id="euler-distinct-odd-partition-theorem", label="Euler's theorem on distinct and odd parts", aliases=["distinct parts equals odd parts"],
         type="theorem",
         summary="The number of partitions of n into distinct parts equals the number into odd parts (Euler 1750); Franklin's and Sylvester's refinements, exercises 13-14, give bijections that refine it.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 18, "Exercise 12: the counts agree for every n; for n = 5 both are 3."),
             C("proof", "pf3b", 52, "Answer 12: write (1+z^k) = (1-z^2k)/(1-z^k) and cancel, or multiply instances of (1+z)(1+z^2)(1+z^4)... = 1/(1-z) with z replaced by odd powers."),
             C("history", "pf3b", 52, "Novi Commentarii Academiae Scientiarum Petropolitanae 3 (1750)."),
         ],
         relations=[R("requires", "distinct-part-partition", "pf3b", 18, "one side of the identity")],
         msc=[("11P84", "broadMatch", "a partition identity"), ("05A19", "relatedMatch", "it has bijective proofs (exercises 13-14)")]),
    dict(id="partition-bijection", label="Bijective proof of a partition identity", aliases=["partition bijection", "combinatorial proof of a partition identity"],
         type="technique",
         summary="Prove that two classes of partitions are equinumerous by an explicit one-to-one correspondence, usually drawn on Ferrers diagrams; exercises 13-18 give Franklin's, Sylvester's and Zeilberger's, and Knuth points to Pak's survey.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("example", "pf3b", 18, "Exercise 13 (Franklin 1882): partitions with exactly k parts repeated more than once correspond to partitions with exactly k even parts; k = 0 is Euler's theorem."),
             C("construction", "pf3b", 52, "Answer 13 maps c_1*1 + c_2*2 + ... using the binary digits of the multiplicities."),
             C("history", "pf3b", 53, "Igor Pak, 'Partition bijections, a survey' (cited as to appear in The Ramanujan Journal)."),
         ],
         relations=[Rp("applied-to", "integer-partition", "bijections between partition classes")],
         msc=[("05A19", "broadMatch", "bijective combinatorics"), ("05A17", "relatedMatch", "applied to partitions")]),
    dict(id="durfee-rectangle", label="Durfee rectangle", aliases=[],
         type="mathematical-object",
         summary="A rectangular analogue of the Durfee square that appears in the analysis of Sylvester's correspondence; its size t enters the formula pairing distinct-parts partitions with gaps against odd-parts partitions.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("construction", "pf3b", 52, "Answer 14: in Sylvester's correspondence the parameter t is essentially the size of a 'Durfee rectangle'."),
         ],
         relations=[R("requires", "durfee-square", "pf3b", 52, "named by analogy with the Durfee square")],
         msc=[("05A17", "broadMatch", "partitions of integers")]),
    dict(id="self-conjugate-partition", label="Self-conjugate partition", aliases=["symmetric partition"],
         type="mathematical-object",
         summary="A partition equal to its conjugate, alpha = alpha^T, so its Ferrers diagram is symmetric about the diagonal; those of trace k correspond to partitions into k distinct odd parts (hooks), giving the generating function (1+z)(1+z^3)(1+z^5)...",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 18, "Exercise 15 (Sylvester): partitions with alpha = alpha^T."),
             C("formula", "pf3b", 53, "Answer 15: generating function (1+z)(1+z^3)(1+z^5)... = 1 + z/(1-z^2) + z^4/((1-z^2)(1-z^4)) + z^9/((1-z^2)(1-z^4)(1-z^6)) + ..."),
         ],
         relations=[R("requires", "conjugate-partition", "pf3b", 18, "defined by conjugation"), R("requires", "hook", "pf3b", 53, "split into hooks")],
         msc=[("05A17", "broadMatch", "partitions of integers")]),
    dict(id="joint-partition", label="Joint partition", aliases=[],
         type="mathematical-object",
         summary="A pair (a_1 >= ... >= a_r; b_1 > ... > b_s) of an ordinary and a distinct-parts partition whose parts sum to n together; drawn as a merged Ferrers diagram with marked corners, conjugation maps joint partitions to joint partitions and yields the z-nomial theorem.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 19, "Exercise 17: sequences a_1 >= ... >= a_r and b_1 > ... > b_s of positive integers with total n; s = 0 gives an ordinary partition and r = 0 a partition into distinct parts."),
             C("formula", "pf3b", 53, "Answer 17(a): sum over joint partitions of u^(r+s) v^s z^n is prod (1 + uvz^k) / prod (1 - uz^k)."),
             C("construction", "pf3b", 53, "Answer 17(b): merge the parts in one diagram (a_i above b_j when a_i >= b_j) and mark the last dot of each b_j; marks fall only in corners, so the transpose is again a joint partition; (8,8,5; 9,7,5,2) transposes to (7,6,6,4,3; 7,6,4,1)."),
         ],
         relations=[R("requires", "distinct-part-partition", "pf3b", 19, "the b's form one")],
         msc=[("05A17", "broadMatch", "partitions of integers")]),
    dict(id="ramanujan-1psi1-summation", label="Ramanujan's 1psi1 summation", aliases=["Ramanujan's remarkable formula with many parameters"],
         type="theorem",
         summary="Ramanujan's bilateral identity expressing sum_n w^n prod_k (1 - b z^(k+n))/(1 - a z^(k+n)) as a ratio of infinite products; Knuth quotes it in his own words from Hardy's Ramanujan (12.12.2) as reachable by extending Zeilberger's bijection. The name 1psi1 is our classification.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 54, "Answer 18: extensions of the bijection give a combinatorial proof of the identity in the form Hardy gives as Eq. (12.12.2) of Ramanujan (1940)."),
             C("history", "pf3b", 54, "References: G. H. Hardy, Ramanujan (1940); D. Zeilberger, European J. Combinatorics 8 (1987); A. J. Yee."),
         ],
         relations=[],
         msc=[("33D15", "broadMatch", "a basic hypergeometric series identity"), ("05A30", "relatedMatch", "q-calculus")]),
    dict(id="basic-hypergeometric-series", label="Basic hypergeometric series (Heine's identity)", aliases=["q-hypergeometric series", "Heine's four-parameter identity"],
         type="mathematical-object",
         summary="Series whose term ratio is a rational function of z^k; in 7.2.1.4 Knuth meets one through Heine's four-parameter identity (1847), exercise 19, which contains the Durfee-square identity of answer 16 as the case x = y = 0. Knuth does not use the series' name; it is our classification.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("formula", "pf3b", 19, "Exercise 19 (Heine 1847): prod_m (1 - wxz^m)(1 - wyz^m)/((1 - wz^m)(1 - wxyz^m)) = sum_k w^k (x-1)(x-z)...(x-z^(k-1)) (y-1)(y-z)...(y-z^(k-1)) z^k / ((1-z)...(1-z^k)(1-wz)...(1-wz^k))."),
             C("proof", "pf3b", 54, "Answer 19: sum a two-index series once over k with exercise 17(c) and once over l, then specialise the parameters (Crelle 34, 1847)."),
         ],
         relations=[],
         msc=[("33D15", "broadMatch", "the authority's label names basic hypergeometric functions")]),
    dict(id="sum-of-divisors-function", label="Sum of divisors sigma(n)", aliases=["sigma(n)", "divisor sum"],
         type="sequence",
         summary="sigma(n), the sum of the positive divisors of n; despite its irregular growth it satisfies almost the same pentagonal recurrence as p(n) (Euler), with n itself taking the place of p(0) in the exceptional terms.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 19, "Exercise 22: sigma(n) = n + 1 when n is prime and can be much larger than n when n is highly composite."),
             C("formula", "pf3b", 54, "Answer 22: sum sigma(n) z^n = z d/dz ln P(z) = (z + 2z^2 - 5z^5 - 7z^7 + ...)/(1 - z - z^2 + z^5 + z^7 - ...), whence the recurrence sigma(n) = sigma(n-1) + sigma(n-2) - sigma(n-5) - sigma(n-7) + ..."),
             C("history", "pf3b", 54, "Euler, Bibliotheque Impartiale 3 (1751)."),
         ],
         relations=[R("requires", "pentagonal-number-theorem", "pf3b", 54, "the recurrence comes from Euler's product")],
         msc=[("11A25", "broadMatch", "an arithmetic function")]),
    dict(id="jacobi-triple-product", label="Jacobi's triple product identity", aliases=["triple product identity"],
         type="theorem",
         summary="prod_k (1 - u^k v^(k-1))(1 - u^(k-1) v^k)(1 - u^k v^k) = sum_n (-1)^n u^C(n,2) v^C(n+1,2) (equation (19)); setting u = z, v = z^2 gives Euler's pentagonal number theorem.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("formula", "pf3b", 6, "Equation (19), summed over all integers n; with u = z and v = z^2 the left side becomes prod (1 - z^(3k-2))(1 - z^(3k-1))(1 - z^(3k)), see exercise 5.1.1-20."),
             C("history", "pf3b", 54, "Jacobi's proof is in section 66 of Fundamenta Nova Theoriae Functionum Ellipticarum (1829)."),
         ],
         relations=[R("generalises", "pentagonal-number-theorem", "pf3b", 6, "Euler's identity is the case u = z, v = z^2")],
         msc=[("11P84", "broadMatch", "a partition identity"), ("11F27", "relatedMatch", "theta series"), ("05A30", "relatedMatch", "q-calculus")]),
    dict(id="jacobi-cube-identity", label="Jacobi's identity for prod (1 - z^k)^3", aliases=["Jacobi's cube identity"],
         type="theorem",
         summary="prod_{k>=1} (1 - z^k)^3 = 1 - 3z + 5z^3 - 7z^6 + 9z^10 - ... = sum_n (-1)^n (2n+1) z^(n(n+1)/2), another formula of Jacobi's, derived from the triple product identity.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("formula", "pf3b", 20, "Exercise 23: prod (1 - z^k)^3 = sum_{n>=0} (-1)^n (2n+1) z^(n(n+1)/2)."),
             C("proof", "pf3b", 54, "Answer 23: set u = w, v = z/w in (19), divide by 1 - w, and let w tend to 1 (legitimate for |z| < 1 and w near 1)."),
         ],
         relations=[R("requires", "jacobi-triple-product", "pf3b", 20, "derived from (19)")],
         msc=[("11P84", "broadMatch", "a partition identity"), ("11F20", "relatedMatch", "the product is the cube of the Dedekind eta function up to a power of z")]),
    dict(id="ramanujan-congruences", label="Ramanujan's congruences for p(n)", aliases=["p(5n+4) = 0 (mod 5)", "p(7n+5) = 0 (mod 7)"],
         type="theorem",
         summary="p(n) is a multiple of 5 when n mod 5 = 4 and of 7 when n mod 7 = 5 (Ramanujan 1919); the proof in exercise 24 uses Jacobi's cube identity and B(z)^p = B(z^p) mod p.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 20, "Exercise 24: with A(z) = prod (1 - z^k)^4, [z^n] A(z) and [z^n] A(z) B(z)^5 are multiples of 5 when n mod 5 = 4, hence so is p(n)."),
             C("formula", "pf3b", 55, "Answer 24: Ramanujan's formulas p(5n+4)/5 = [z^n] P(z)^6/P(z^5) and an analogous one for p(7n+5)/7."),
             C("history", "pf3b", 55, "Proc. Cambridge Philos. Soc. 19 (1919); Atkin and Swinnerton-Dyer (1953) proved Dyson's rank conjecture."),
         ],
         relations=[R("requires", "jacobi-cube-identity", "pf3b", 55, "used in part (a)")],
         msc=[("11P83", "broadMatch", "partition congruences")]),
    dict(id="dyson-rank", label="Dyson's rank of a partition", aliases=["rank of a partition"],
         type="mathematical-object",
         summary="The largest part minus the number of parts; Dyson conjectured that it splits the partitions of 5n+4 (and 7n+5) into five (seven) equal classes, explaining Ramanujan's congruences combinatorially, as Atkin and Swinnerton-Dyer proved.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 55, "Answer 24: Atkin and Swinnerton-Dyer (1953) showed that the partitions of 5n+4 (7n+5) fall into equal classes by (largest part - number of parts) mod 5 (mod 7), as conjectured by F. Dyson; a slightly more complicated statistic gives p(n) mod 11 = 0 when n mod 11 = 6 (Garvan 1988)."),
         ],
         relations=[R("requires", "ramanujan-congruences", "pf3b", 55, "it explains them")],
         msc=[("11P83", "broadMatch", "partition congruences"), ("05A17", "relatedMatch", "a statistic on partitions")]),
    dict(id="euler-summation-formula", label="Euler's summation formula", aliases=["Euler-Maclaurin summation formula"],
         type="theorem",
         summary="Approximates sum f(k) by the integral of f plus correction terms involving Bernoulli numbers and derivatives of f (Section 1.2.11.2); Knuth uses it, or Mellin transforms, to sharpen the estimate of ln P(e^-t).",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("formula", "pf3b", 6, "Better estimates of ln P(e^-t) follow from Euler's summation formula (Section 1.2.11.2) or Mellin transforms (Section 5.2.2), exercise 25."),
             C("formula", "pf3b", 55, "Answer 25(a): it gives Li2(e^-t)/t + (1/2) ln(1/(1 - e^-t)) + O(1) for the relevant sum."),
         ],
         relations=[],
         msc=[("65B15", "broadMatch", "the authority's label names it"), ("41A60", "relatedMatch", "used for asymptotics")]),
    dict(id="mellin-transform", label="Mellin transform", aliases=[],
         type="technique",
         summary="The integral transform f*(s) = integral_0^infinity f(t) t^(s-1) dt, which turns harmonic sums into products and, by residues, gives asymptotic expansions (Section 5.2.2); Knuth applies it to ln P(e^-t).",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("method", "pf3b", 20, "Exercise 25(b): estimate ln P(e^-t) by Mellin transforms, with the dilogarithm as hint."),
             C("method", "pf3b", 6, "Named with Euler's summation formula as the route to sharper estimates (Section 5.2.2)."),
         ],
         relations=[],
         msc=[("44A15", "broadMatch", "special integral transforms"), ("41A60", "relatedMatch", "used for asymptotic expansions")]),
    dict(id="dilogarithm", label="Dilogarithm Li2(x)", aliases=["Li2", "Euler's dilogarithm"],
         type="mathematical-object",
         summary="Li2(x) = x/1^2 + x^2/2^2 + x^3/3^2 + ...; it appears in the asymptotics of ln P(e^-t) and in Vershik's limit shapes, with the reflection identity Li2(x) + Li2(1-x) = zeta(2) - ln x ln(1-x).",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 20, "Exercise 25 hint: Li2(x) = sum x^k/k^2 satisfies Li2(x) + Li2(1-x) = zeta(2) - (ln x) ln(1-x)."),
             C("formula", "pf3b", 55, "Answer 25: Euler's summation formula leaves the sum as Li2(e^-t)/t plus lower-order terms."),
             C("formula", "pf3b", 58, "Answer 42: Vershik's limit-shape constant c involves sqrt(Li2(t))."),
         ],
         relations=[],
         msc=[("33B30", "broadMatch", "higher logarithm functions")]),
    dict(id="jacobi-symbol", label="Jacobi symbol", aliases=["(a/m)"],
         type="notation",
         summary="The generalisation (a/m) of the Legendre symbol to odd m, multiplicative in m (exercise 4.5.4-23); Lehmer used it to give explicit formulas for the Hardy-Ramanujan-Rademacher coefficients A_k(n) at prime powers k.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("formula", "pf3b", 56, "Answer 28: Lehmer's explicit formulas for A_{p^e}(n) (p = 2, 3 and p >= 5) are written with the Jacobi symbol of exercise 4.5.4-23 and a sine or cosine of 4 pi m / p^e."),
         ],
         relations=[],
         msc=[("11A15", "broadMatch", "power residues and reciprocity")]),
    dict(id="quasi-polynomial", label="Quasi-polynomial", aliases=["periodic polynomial"],
         type="mathematical-object",
         summary="A function of n that agrees with one polynomial on each residue class modulo some period; the number of partitions of n into k parts is one, with leading term n^(k-1)/(k!(k-1)!). Knuth describes the property without using the name, which is our classification.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 56, "Answer 31: for 0 <= r < k! there is a polynomial f_{k,r}(n) = n^(k-1)/(k!(k-1)!) + O(n^(k-2)) with the count of partitions of n into k parts equal to f_{k, n mod k!}(n) (Hall); equivalently a sum of roots of unity times polynomials in n."),
             C("formula", "pf3b", 20, "Exercise 31 (De Morgan 1843): the counts for 2 and 3 parts are floor(n/2) and floor((n^2+6)/12)."),
         ],
         relations=[],
         msc=[("05A15", "broadMatch", "the form of an enumeration formula"), ("11P81", "relatedMatch", "partitions into a fixed number of parts")]),
    dict(id="integer-composition", label="Composition of an integer", aliases=["composition", "ordered partition of n"],
         type="mathematical-object",
         summary="An ordered sum n = p_1 + ... + p_m of positive integers; there are C(n-1, m-1) compositions into m parts, each a reordering of a partition, and an (s,t)-combination is equivalent to a composition of n+1 into t+1 parts.",
         defined_in=["pf3a:7.2.1.3"], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3a", 2, "Equation (9): an (s,t)-combination is equivalent to a composition n+1 = p_t + ... + p_1 + p_0 with all p_j >= 1."),
             C("formula", "pf3b", 20, "Exercise 33: there are exactly C(n-1, m-1) compositions of n into m parts (citing Eq. 7.2.1.3-(9))."),
             C("theorem", "pf3b", 56, "Answer 33: a partition into m parts corresponds to at most m! compositions, giving C(n-1,m-1) <= m! times the number of partitions into m parts, and ln p(n) >= 2 sqrt(n) - ln n - 1/2 ln 2 roughly via Stirling."),
         ],
         relations=[R("requires", "combination", "pf3a", 2, "equivalent to an (s,t)-combination")],
         msc=[("05A17", "broadMatch", "compositions are classified with partitions of integers")]),
    dict(id="stirling-approximation", label="Stirling's approximation", aliases=["Stirling's formula"],
         type="theorem",
         summary="n! ~ sqrt(2 pi n) (n/e)^n (1 + 1/(12n) + 1/(288n^2) - ...), derived in Section 1.2.11.2; used in 7.2.1.4 to turn a composition bound into a lower bound on p(n) and in 7.2.1.5 in the asymptotics of Bell numbers.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4", "pf3b:7.2.1.5"],
         content=[
             C("example", "pf3b", 56, "Answer 33: with m = floor(sqrt(n)) Stirling's approximation turns the composition bound into ln p(n) >= 2 sqrt(n) - ln n - 1/2 ln 2 approximately."),
             C("example", "pf3b5", 31, "7.2.1.5 equation (21): an asymptotic series obtained by the saddle point method agrees with Stirling's approximation, derived differently in 1.2.11.2-(19)."),
         ],
         relations=[],
         msc=[("41A60", "broadMatch", "an asymptotic expansion"), ("33B15", "relatedMatch", "of the gamma function")]),
    dict(id="fisher-tippett-distribution", label="Fisher-Tippett (Gumbel) distribution", aliases=["Gumbel distribution", "double exponential distribution"],
         type="mathematical-object",
         summary="The extreme-value distribution F(x) = e^(-e^((a-x)/b)); the Erdos-Lehner limit law (43) for the number of parts of a random partition of n (Theorem 7.2.1.4E) has this form, with variance exactly 1 in Knuth's normalisation.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 57, "Answer 35: the Erdos-Lehner distribution (43) of Theorem E is of this type; with C = pi/sqrt(6) its mode is (1/C) ln(1/C), about -0.194, its median about 0.092, its mean (gamma - ln C)/C, about 0.256, and its variance zeta(2)/C^2 = 1 exactly; the distribution e^(-e^((a-x)/b)) is commonly called Fisher-Tippett."),
             C("history", "pf3b", 57, "R. A. Fisher and L. H. C. Tippett, Proc. Cambridge Phil. Soc. 24 (1928); Knuth's index lists Gumbel under 'see Fisher'."),
         ],
         relations=[],
         msc=[("60G70", "broadMatch", "extreme value theory"), ("60C05", "relatedMatch", "a limit law for random partitions")]),
    dict(id="bonferroni-inequalities", label="Bonferroni inequalities", aliases=["bracketing property of inclusion-exclusion"],
         type="theorem",
         summary="Partial sums of the inclusion-exclusion formula alternately overestimate and underestimate: stopping after an odd term gives at most the true count, after an even term at least it.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 57, "Answer 37: an object with q properties is counted sum_{j<=r} (-1)^j C(q,j) = (-1)^r C(q-1,r) times by the partial sum ending at term r, at most [q = 0] for odd r and at least for even r; the generalised principle of exercise 1.3.3-26 brackets likewise."),
             C("history", "pf3b", 57, "C. Bonferroni, Pubblicazioni del R. Istituto Superiore di Scienze Economiche e Commerciali di Firenze 8 (1936)."),
         ],
         relations=[],
         msc=[("60E15", "broadMatch", "probabilistic inequalities"), ("05A20", "relatedMatch", "combinatorial inequalities")]),
    dict(id="limit-shape", label="Limit shape of a random partition", aliases=["Temperley's curve", "limiting shape"],
         type="theorem",
         summary="Scaled by sqrt(n), the Ferrers diagram of a uniformly random partition of n concentrates near the curve e^(-Cx) + e^(-Cy) = 1, C = pi/sqrt(6) (Temperley's curve, (49)); other constraints give other shapes, such as (50) for m parts and Vershik's for doubly bounded partitions.",
         defined_in=["pf3b:7.2.1.4"], occurs_in=[],
         content=[
             C("theorem", "pf3b", 12, "Superimposing all partitions of n as boxes, the occupied cells approach a limiting curve; most parts of a large random partition satisfy e^(-Ck/sqrt n) + e^(-C a_k/sqrt n) = 1 approximately, equation (49) (Fig. 30), with a rigorous treatment by later authors."),
             C("theorem", "pf3b", 12, "For partitions with a fixed number m of parts the limiting shape is different, (50) (Fig. 31)."),
             C("formula", "pf3b", 58, "Answer 42: Vershik's formula for at most theta sqrt(n) parts each at most phi sqrt(n), with a constant c fixed by area n; c = 0 gives a straight line."),
         ],
         relations=[R("requires", "ferrers-diagram", "pf3b", 12, "a shape of diagrams")],
         msc=[("05A17", "broadMatch", "partitions of integers"), ("60C05", "relatedMatch", "combinatorial probability")]),
    dict(id="landau-tournament-theorem", label="Landau's theorem on tournament score vectors", aliases=["score sequences of tournaments"],
         type="theorem",
         summary="A partition of C(m,2) is the score vector of a round-robin tournament among m players exactly when it lies, in majorization, between the most balanced scores and (m-1)(m-2)...1 0; so all score vectors can be generated by exercise 56's interval algorithm.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 23, "Exercise 56 note: by H. G. Landau (Bull. Math. Biophysics 15, 1953) the possible score vectors of a round-robin tournament are the partitions of C(m,2) lying in a majorization interval whose top is (m-1)(m-2)...21."),
         ],
         relations=[R("requires", "majorization", "pf3b", 23, "stated as an interval in the majorization order")],
         msc=[("05C20", "broadMatch", "the authority's label names tournaments"), ("05A17", "relatedMatch", "a condition on partitions")]),
    dict(id="gale-ryser-theorem", label="Gale-Ryser theorem", aliases=[],
         type="theorem",
         summary="A 0-1 matrix with row sums r = r1 r2 ... and column sums c = c1 c2 ... exists if and only if r is majorized by the conjugate of c; exercise 57.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 24, "Exercise 57: row-sum partition rho and column-sum partition kappa of n are realisable by a 0-1 matrix iff rho is majorized by kappa^T."),
             C("proof", "pf3b", 61, "Answer 57: necessity by counting 1s in the first k rows; sufficiency by moving a 1 from a row to one with fewer 1s along covering steps."),
             C("history", "pf3b", 61, "D. Gale, Pacific J. Math. 7 (1957); H. J. Ryser, Canadian J. Math. 9 (1957)."),
         ],
         relations=[R("requires", "majorization", "pf3b", 24, "the condition"), R("requires", "conjugate-partition", "pf3b", 24, "kappa^T")],
         msc=[("05B20", "broadMatch", "combinatorial aspects of matrices"), ("05A17", "relatedMatch", "a condition on partitions")]),
    dict(id="muirhead-inequality", label="Muirhead's inequality", aliases=["symmetrical means inequality"],
         type="theorem",
         summary="For partitions alpha and beta of n with m parts, the symmetric mean of x^alpha is at least that of x^beta for all nonnegative x exactly when alpha majorizes beta; Muirhead's 1903 paper is the earliest known appearance of majorization.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 24, "Exercise 58 (symmetrical means): (1/m!) sum over permutations of x_p1^a1...x_pm^am >= the same with b's, for all x >= 0, iff alpha majorizes beta."),
             C("proof", "pf3b", 61, "Answer 58: necessity by setting x_1 = ... = x_k = x, the rest 1, and letting x grow; sufficiency by checking one covering step, where the difference is a nonnegative sum."),
             C("history", "pf3b", 61, "R. F. Muirhead, Proc. Edinburgh Math. Soc. 21 (1903); an equivalent definition by M. O. Lorenz (1905)."),
         ],
         relations=[R("requires", "majorization", "pf3b", 24, "the condition")],
         msc=[("26D15", "broadMatch", "inequalities for sums"), ("05A20", "relatedMatch", "combinatorial inequalities")]),
    dict(id="binary-partition", label="Binary partition", aliases=["partition into powers of 2"],
         type="mathematical-object",
         summary="A partition of n all of whose parts are powers of 2; exercise 64 asks for a loopless Gray path through them in which each step replaces 2^k + 2^k by 2^(k+1) or back, and answer 64 gives the recursive rule of Colthurst and Kleber.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 24, "Exercise 64: partitions of n into powers of 2."),
             C("construction", "pf3b", 62, "Answer 64: B(n) = B(n-1)^R 1, 2B(n/2) (2B the doubled parts, empty for odd n) is a Gray path from omega_(n-1) 1 to omega_n, where omega_n has q parts 2^k for n = 2^k q; B(8) runs 11111111, 2111111, ..., 44, 8."),
             C("history", "pf3b", 63, "Construction due to T. Colthurst and M. Kleber; Euler considered the number of such partitions."),
         ],
         relations=[],
         msc=[("05A17", "broadMatch", "partitions of integers"), ("11P81", "relatedMatch", "elementary partition theory")]),
    dict(id="finite-abelian-group", label="Finite abelian group", aliases=["commutative group"],
         type="mathematical-object",
         summary="Every commutative group of order m is a discrete torus T(m1,...,mn) with m = m1...mn and each m_j a multiple of m_(j+1); the groups of order m are therefore counted by p(e1)...p(er) for m = p1^e1...pr^er, and exercise 65 generates them with Gray codes for partitions.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("theorem", "pf3b", 24, "Exercise 65: representation as a discrete torus with the addition of 7.2.1.3-(66); for m = 360 there are six such groups."),
             C("formula", "pf3b", 63, "Answer 65: with m = p1^e1...pr^er the number of factorizations is p(e1)...p(er), and a reflected Gray code for r-tuples combined with partition Gray codes visits them."),
         ],
         relations=[R("requires", "integer-partition", "pf3b", 63, "classified by partitions of the exponents")],
         msc=[("20K01", "broadMatch", "finite abelian groups")]),
    dict(id="p-partition", label="P-partition", aliases=["partition satisfying a partial order"],
         type="mathematical-object",
         summary="A nonnegative composition a_1...a_m of n satisfying inequalities a_j >= a_k prescribed by a partial order P (MacMahon's 'up-down' example); by stable sorting each falls under exactly one topological permutation, so their generating function is sum z^(index of the permutation) / ((1-z)...(1-z^m)).",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 24, "Exercise 66: compositions of n obeying a given partial order; MacMahon split the solutions of an up-down system into five nonoverlapping types."),
             C("theorem", "pf3b", 63, "Answer 66: stably sorting a solution gives a unique topological permutation (an output of Algorithm 7.2.1.2V); strict inequalities fall at its descents, and the generating function is sum over those permutations of z^(index) / ((1-z)(1-z^2)...(1-z^m))."),
         ],
         relations=[R("requires", "algorithm-7-2-1-2v", "pf3b", 63, "enumerates the topological permutations"), R("requires", "major-index", "pf3b", 63, "the exponent")],
         msc=[("05A17", "broadMatch", "partitions of integers"), ("06A07", "relatedMatch", "combinatorics of partially ordered sets")]),
    dict(id="major-index", label="Index (major index) of a permutation", aliases=["major index", "ind"],
         type="mathematical-object",
         summary="The sum of the positions j at which a permutation has a descent x_j > x_(j+1); Knuth calls it the index (Section 5.1.1). It is the exponent in the generating function of P-partitions.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 63, "Answer 66: t is the index of x1...xm (Section 5.1.1), the sum of the positions of its descents; for 314592687, t = 1 + 5 + 8 = 14."),
         ],
         relations=[],
         msc=[("05A05", "broadMatch", "a permutation statistic")]),
    dict(id="perfect-partition", label="Perfect partition", aliases=[],
         type="mathematical-object",
         summary="A multiset of positive integers summing to n with exactly n+1 submultisets, which are then partitions of 0, 1, ..., n each exactly once (MacMahon 1886); they correspond to ordered factorizations of n+1, as in mixed-radix notation.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 25, "Exercise 67: {1,1,1,1,1}, {2,2,1} and {3,1,1} are perfect partitions of 5."),
             C("construction", "pf3b", 64, "Answer 67: for n+1 = q1 q2 ... qr with every q_j >= 2, the multiset {(q1-1)*1, (q2-1)*q1, ..., (qr-1)*q1...q(r-1)} is perfect, and all perfect partitions arise so; the order of the factors matters; "),
         ],
         relations=[R("requires", "mixed-radix-number-system", "pf3b", 64, "the correspondence is mixed-radix notation")],
         msc=[("05A17", "broadMatch", "partitions of integers"), ("11P81", "relatedMatch", "elementary partition theory")]),
    dict(id="mixed-radix-number-system", label="Mixed-radix notation", aliases=["mixed radix number system"],
         type="notation",
         summary="Writing a number with digits a_j in positions of radices m_j, worth a_1 m_2 m_3 ... + ...; the digits range over 0 <= a_j < m_j and every number below the product has one representation. It underlies perfect partitions and mixed-radix generation.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("construction", "pf3b", 64, "Answer 67: the perfect partition built from n+1 = q1...qr corresponds 'in an obvious way' to mixed-radix notation with radices q1, ..., qr."),
         ],
         relations=[],
         msc=[("11A63", "broadMatch", "radix representation")]),
    dict(id="sum-product-equation", label="Equal sum and product equation", aliases=["x1 + ... + xn = x1...xn"],
         type="problem",
         summary="Solve x1 + ... + xn = x1 x2 ... xn in positive integers x1 >= ... >= xn; (n, 2, 1, ..., 1) always works, and exercise 69 finds every n < 10^9 for which it is the only solution: 2, 3, 4, 6, 24, 114, 174 and 444.",
         defined_in=[], occurs_in=["pf3b:7.2.1.4"],
         content=[
             C("definition", "pf3b", 25, "Exercise 69: n = 5 has the three solutions 5,2,1,1,1; 3,3,1,1,1; 2,2,2,1,1."),
             C("data", "pf3b", 64, "Answer 69: a sieve with a bound N = 2^30 leaves exactly 2, 3, 4, 6, 24, 114, 174 and 444, after trying 32766, 1486539, 254887, 1511, 937, 478 and 4 candidate sequences in successive groups (citing E. Trost)."),
         ],
         relations=[],
         msc=[("11D72", "broadMatch", "a Diophantine equation in many variables")]),
]


def toml_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def render(d, msc):
    out = [f'id = {toml_str(d["id"])}', f'label = {toml_str(d["label"])}',
           "aliases = [" + ", ".join(toml_str(a) for a in d["aliases"]) + "]",
           f'type = {toml_str(d["type"])}', f'summary = """{d["summary"]}"""',
           "defined_in = [" + ", ".join(toml_str(u) for u in d["defined_in"]) + "]",
           "occurs_in = [" + ", ".join(toml_str(u) for u in d["occurs_in"]) + "]"]

    def items(name, rows, keys):
        if not rows:
            out.append(f"{name} = []")
            return
        out.append(f"{name} = [")
        lines = ["  { " + ", ".join(f"{k} = {toml_str(r[k])}" for k in keys) + " }" for r in rows]
        out.append(",\n".join(lines))
        out.append("]")
    items("content", d["content"], ["kind", "text", "at", "standing", "evidence"])
    items("relations", d["relations"], ["rel", "to", "standing", "evidence"])
    facets = []
    for code, match, basis in d["msc"]:
        facets.append({"scheme": "msc2020", "code": code, "match": match, "standing": "provisional",
                       "evidence": f"code and label '{msc[code]}' read in MSC_2020.csv (msc2020.org, sha256 {MSC_SHA[:12]}…); placement is a classification judgement, one reader ({INV}); basis: {basis}"})
    items("facets", facets, ["scheme", "code", "match", "standing", "evidence"])
    out.append('merged_into = ""')
    out.append(f"# created 2026-12-08 by {INV} (claim missing-concept-records); every content item read on the cited page of the pinned draft")
    return "\n".join(out) + "\n"


def main():
    path = Path(sys.argv[1])
    if hashlib.sha256(path.read_bytes()).hexdigest() != MSC_SHA:
        sys.exit("MSC_2020.csv digest mismatch")
    text = path.read_bytes().decode("latin-1").replace("\r", "")
    msc = {r[0]: r[1] for r in csv.reader(text.splitlines(), delimiter="\t") if len(r) > 1}
    write = "--write" in sys.argv
    ids = {d["id"] for d in RECORDS}
    assert len(ids) == len(RECORDS), "duplicate id"
    existing = {p.stem for p in CONCEPTS.glob("*.toml")}
    bad = 0
    for d in RECORDS:
        for code, _, _ in d["msc"]:
            if code not in msc:
                print(f"{d['id']}: MSC {code} not in the authority"); bad += 1
        for r in d["relations"]:
            if r["to"] not in existing | ids:
                print(f"{d['id']}: relation target {r['to']} has no record"); bad += 1
        for u in d["defined_in"] + d["occurs_in"]:
            w, s = u.split(":")
            if not (ROOT / f"inventory/units/{w}/{s}.toml").exists():
                print(f"{d['id']}: unit {u} has no record"); bad += 1
        f = CONCEPTS / f"{d['id']}.toml"
        if f.exists() and not f.read_text().endswith(render(d, msc).splitlines()[-1] + "\n"):
            print(f"{d['id']}: a record not written by this tool already exists"); bad += 1
    if bad:
        sys.exit(f"{bad} problem(s)")
    for d in RECORDS:
        f = CONCEPTS / f"{d['id']}.toml"
        if write:
            f.write_text(render(d, msc))
    print(f"{len(RECORDS)} records {'written' if write else 'checked'}")


if __name__ == "__main__":
    main()
