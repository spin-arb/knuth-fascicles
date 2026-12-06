#!/usr/bin/env python3
"""Write data/annotations.tsv: the located/interpreted fields of each err4f4 entry (ordinals 5-76).

Hand-made from reading each entry against the vendored TeX and, where a draft counterpart exists,
the free pre-fascicle pf4a (draft page + 3 = printed page in the text, + 2 around equation 54 and
exercise 26, + 30/31 in the answers). Fields: ord, unit, item, nature, concepts, incorporated,
standing, summary, unrecorded_targets. Usage: make_annotations.py
"""
U6, U7, UP = "v4f4:7.2.1.6", "v4f4:7.2.1.7", "v4f4:preface"
V = "v4a 1st printing (file note)"
FO = "not applicable (fascicle-only)"
O, P = "observed", "provisional"
R = [
 (5, UP, "v4f4:piv:l27", "wording", "none", FO, O, "Rewords the offer of a fixed $2.56 finder's fee into a looser 'finder's fee' offer.", ""),
 (6, UP, "v4f4:piv:l31", "wording", "none", FO, O, "Rewords the promise of reward (lines 31-32) to readers who find errors (glory rather than money).", ""),
 (7, UP, "v4f4:pv:l1", "new-text", "none", FO, O, "Replaces lines 1-18 of the page-v note on notation with definitions of two additive and five multiplicative graph operations (direct sum, join, Cartesian, direct, strong, odd and lexicographic products) and their edge rules.", "graph-operations-notation"),
 (8, U6, "v4f4:p1:l4", "wording", "none", V, P, "Changes a pair of italicised years on line 4 of page 1 from 2006 and 2007 to 2008 and 2009; what the years qualify is not established (no draft counterpart read for this line).", ""),
 (9, U6, "v4f4:7.2.1.6:alg-P", "algorithm", "algorithm-7-2-1-6p,nested-parentheses", V, O, "Adds a parenthetical note that a_0 serves as a sentinel in step P4 (draft page 2 sets a_0 in step P1).", ""),
 (10, U6, "v4f4:p6:l4", "wording", "none", V, O, "Changes 'a descendant' to 'a proper descendant' (draft page 3 has the unqualified wording).", ""),
 (11, U6, "v4f4:p12:l8", "bibliography", "catalan-number", V, O, "Corrects the end page of Catalan's 1838 Journal de math. article (draft page 9 gives 508-515).", ""),
 (12, U6, "v4f4:7.2.1.6:fig-36", "figure", "none", V, O, "Renumbers figures throughout 7.2.1.6: Fig. 36 becomes Fig. 57, every figure number rising by 21 (the draft's figures are 36-42).", ""),
 (13, U6, "v4f4:p19:l-9", "cross-ref", "none", V, O, "Refines a reference to Section 7.1 into Section 7.1.3 (draft page 16, chains of subsets).", ""),
 (14, U6, "v4f4:p21:l-2", "cross-ref", "none", V, O, "Corrects a table reference from Table 8 to Table 4 (draft page 18 has the Table 8 reference).", ""),
 (15, U6, "v4f4:p25:l8", "bibliography", "algorithm-7-2-1-6s,spanning-tree", V, O, "Corrects the year of Smith's master's thesis from 1999 to 1997 (draft page 22 gives 1999).", ""),
 (16, U6, "v4f4:p25:l-9", "notation", "spanning-tree", V, O, "Writes a one-edge set as {q} instead of the bare q in the spanning-tree discussion (draft page 22 has the bare q).", ""),
 (17, U6, "v4f4:7.2.1.6:eq-54", "figure", "series-parallel-graph", V, O, "Replaces displayed equation (54), which defines four labelled graphs by picture, with corrected pictures (draft page 26).", ""),
 (18, U6, "v4f4:7.2.1.6:table-5", "notation", "algorithm-7-2-1-6s,spanning-tree", V, O, "Table 5 row labels switch from the times sign to the Cartesian-product symbol (P_4 x P_4 and so on), in line with the new graph notation of the preface note.", "graph-operations-notation"),
 (19, U6, "v4f4:7.2.1.6:table-5", "table", "algorithm-7-2-1-6s", V, O, "Corrects one cell of Table 5's Algorithm S column (draft page 28 shows the old value on the 4-cube row).", ""),
 (20, U6, "v4f4:7.2.1.6:table-5", "table", "algorithm-7-2-1-6s", V, O, "Corrects the unit prefix on one time in the S' column of Table 5 (draft page 28 prints 49.09 K).", ""),
 (21, U6, "v4f4:p32:l16", "bibliography", "theorem-7-2-1-6s", V, O, "Corrects the end page of Sekanina's 1960 Brno citation (draft page 29 gives 137-142).", ""),
 (22, U6, "v4f4:7.2.1.6:thm-S", "typo", "theorem-7-2-1-6s", V, O, "States that the text of Theorem S should be set in slanted type.", ""),
 (23, U6, "v4f4:p32", "index", "none", V, P, "Knuth's note, flagged 'not an error', about an index entry for a pun he resisted on this page; no text change.", ""),
 (24, U6, "v4f4:7.2.1.6:ex-26", "cross-ref", "none", V, O, "Exercise 26: a reference to equations (9) and (10) becomes (10) and (11).", ""),
 (25, U6, "v4f4:7.2.1.6:ex-105", "notation", "none", V, O, "Exercises 105-106 change the graph-product symbols to the new Cartesian, direct and strong product notation; the answers to 105-108 change correspondingly.", "graph-operations-notation"),
 (26, U6, "v4f4:7.2.1.6:ex-105", "new-exercise", "none", V, O, "Adds parts (h) and (i) to exercise 105 (odd and lexicographic products of regular graphs) and raises its rating from HM37 to HM38.", "graph-operations-notation"),
 (27, U6, "v4f4:7.2.1.6:ex-121", "exercise", "none", V, O, "Changes the rating of exercise 121 from M32 to M34 (draft rating M32).", ""),
 (28, U7, "v4f4:p50:l-5", "typo", "none", V, P, "Hyphenated 'code-names' becomes the two words 'code names'.", ""),
 (29, U7, "v4f4:7.2.1.7:eq-10", "math", "none", V, P, "Fixes sign-term details on two lines of a displayed permutation expression, equation (10): a permutation in one term and a subscript pairing in another.", ""),
 (30, U7, "v4f4:p54", "typo", "none", V, P, "Changes the typography of the name Bhaskara on the bottom line (sans-serif capitals instead of sans-serif italic).", ""),
 (31, U7, "v4f4:7.2.1.7:eq-11", "math", "none", V, P, "Changes one Arabic letter form in each of the last two lines of equation (11).", ""),
 (32, U7, "v4f4:7.2.1.7:fig-44", "figure", "none", V, P, "Renumbers figures throughout 7.2.1.7: Fig. 44 becomes Fig. 64, every figure number rising by 20.", ""),
 (33, U7, "v4f4:p61:l7", "wording", "none", V, P, "Replaces 'radix-2 arithmetic' by 'radix-2 numbers'.", ""),
 (34, U7, "v4f4:p67:l-14", "history", "none", V, P, "Prefixes 'We saw above that' to a statement about Bishop Wibold.", ""),
 (35, U7, "v4f4:p67:l-11", "history", "none", V, P, "Adds a sentence that Thomas Harriot, in unpublished work a few years earlier, had considered up to six dice, citing Stedall in Historia Math. 34 (2007).", "thomas-harriot-dice"),
 (36, U7, "v4f4:p70:l13", "bibliography", "none", V, P, "Corrects the name Burkhardt to Burckhardt, with J. C. becoming J. K.", ""),
 (37, U7, "v4f4:p70:l18", "bibliography", "none", V, P, "Replaces an abbreviated Archiv citation (lines 18-19) with the full journal title, volume, year and pages.", ""),
 (38, U7, "v4f4:p71:l-6", "typo", "none", V, P, "Respells Erdos from the Hungarian umlaut to the English spelling used in the cited paper.", ""),
 (39, U7, "v4f4:7.2.1.7:ex-15", "exercise", "combination", V, P, "Gives a new wording for exercise 15, which counts multicombinations (with repetition) in lexicographic order that begin with a given number j.", ""),
 (40, U7, "v4f4:7.2.1.7:ex-17", "cross-ref", "none", V, P, "Exercise 17 refers to the algorithm of exercise 16 rather than 15.", ""),
 (41, U7, "v4f4:7.2.1.7:ex-28", "math", "none", V, P, "Exercise 28: swaps the first two letters of a sample string (bcaaa.b becomes cbaaa.b).", ""),
 (42, U6, "v4f4:7.2.1.6:ans-9", "math", "none", V, O, "Answer 9: 'an ancestor' becomes 'a (proper) ancestor' of node k, with the condition j<k and s_j+j>=k added.", ""),
 (43, U6, "v4f4:7.2.1.6:ans-19", "math", "none", V, O, "Answer 19: preorder becomes postorder, and the loop range runs downward from x-1 to 1 instead of upward from x+1 to n.", ""),
 (44, U6, "v4f4:p78:l-6", "math", "none", V, O, "Answer text: a step now makes j and its right siblings (not all siblings) into the stated structure (draft page 47).", ""),
 (45, U6, "v4f4:p79:l4", "wording", "none", V, O, "Deletes the sentence calling F^{RTR} the dual of F with a pointer to exercise 26(f); only the next sentence stays (draft page 48).", ""),
 (46, U6, "v4f4:p80:l5", "bibliography", "none", V, O, "Extends a journal citation with the later volume 49 (2006), pages 351-357 (draft page 49 cites 488-497).", ""),
 (47, U6, "v4f4:7.2.1.6:ans-25", "cross-ref", "algorithm-7-2-1-6n,algorithm-7-2-1-6l", V, O, "Answer 25 says Algorithms N and L, not N and R (draft page 49).", ""),
 (48, U6, "v4f4:7.2.1.6:ans-33", "math", "none", V, O, "Answer 33(c): corrects a formula in the first line, inserting the argument F of a function.", ""),
 (49, U6, "v4f4:p86:l4", "cross-ref", "none", V, O, "Changes a reference from answer 26 to answer 36.", ""),
 (50, U6, "v4f4:7.2.1.6:ans-40", "cross-ref", "none", V, O, "Answer 40: the forward reference 7.1-(00) becomes the resolved 7.1.3-(36) (draft page 56).", ""),
 (51, U6, "v4f4:7.2.1.6:ans-45", "new-text", "algorithm-7-2-1-6b", V, O, "Appends a pointer from answer 45 to the addendum on page 105 (Skarbek's improvement, entry 66).", ""),
 (52, U6, "v4f4:p90", "answer", "none", V, P, "Corrects three phrases near the top of the page: path length becomes the level of a leaf, and 'a leaf' becomes the leftmost leaf, in two places.", ""),
 (53, U6, "v4f4:7.2.1.6:alg-I", "algorithm", "none", V, P, "Rewrites the termination test of an answer's step so it reads: stop if k=0, branch on whether a_k is a close or open parenthesis.", ""),
 (54, U6, "v4f4:7.2.1.6:alg-F", "algorithm", "algorithm-7-2-1-6f,series-parallel-graph", V, O, "Answer 99, step F4: the assignment to v_q uses k, dropping the xor with 1; the line is 3, not 2.", ""),
 (55, U6, "v4f4:7.2.1.6:ans-103", "cross-ref", "none", V, O, "Answer 103: the unresolved forward reference 7--00 becomes 7--137.", ""),
 (56, U6, "v4f4:7.2.1.6:ans-103", "notation", "none", V, O, "Replaces the name Kronecker product by direct product, in line with the new notation (draft page 69).", "graph-operations-notation"),
 (57, U6, "v4f4:7.2.1.6:ans-105", "notation", "none", V, O, "Answer 105(e): renames symbols (d' to d, twice; e_ij to a_ij).", ""),
 (58, U6, "v4f4:7.2.1.6:ans-105", "answer", "none", V, O, "Adds new paragraphs for parts (h) and (i) of answer 105: eigenvalue ('aspect') sets for the odd and lexicographic products of regular graphs.", "graph-operations-notation"),
 (59, U6, "v4f4:7.2.1.6:ans-108", "notation", "none", V, O, "Answer 108: changes five graph symbols (T_n, T_3, Q_n, O_n) to arrowed oriented-graph symbols.", "graph-operations-notation"),
 (60, U6, "v4f4:p103:l4", "notation", "none", V, P, "Replaces a product of graphs O_m x O_n by its oriented-cycle Cartesian-product notation.", "graph-operations-notation"),
 (61, U6, "v4f4:7.2.1.6:ans-119", "cross-ref", "none", V, O, "Answer 119: reference 7.2.1.1-5 becomes 7.2.1.1-(5), an equation number (draft page 73).", ""),
 (62, U6, "v4f4:7.2.1.6:ans-122", "math", "none", V, O, "Answer 122: three numbers on lines 7, 11 and 16 are corrected (draft page 73).", ""),
 (63, U6, "v4f4:7.2.1.6:ans-122", "math", "none", V, O, "Answer 122: the three counts (a)-(c) near the end are corrected (draft page 74).", ""),
 (64, U6, "v4f4:7.2.1.6:ans-123", "math", "none", V, O, "Answer 123: three counts on line 4 are corrected (draft page 74).", ""),
 (65, U6, "v4f4:7.2.1.6:ans-123", "cross-ref", "none", V, O, "Answer 123 refers to exercise 122(a) rather than 120(a) (draft page 74).", ""),
 (66, U6, "v4f4:7.2.1.6:ans-45", "new-text", "algorithm-7-2-1-6b", V, O, "Adds Skarbek's improved Algorithm B* (generates binary trees in reverse order with an auxiliary table) with its mem count and citation to Fundamenta Informaticae 75 (2007).", ""),
 (67, U7, "v4f4:7.2.1.7:ans-4", "history", "none", V, P, "Answer 4: adds that another entry on Donnolo's list is miswritten and six cases appear twice while others are missing; Knuth judges these probably typographical or scribal errors, not Donnolo's.", "donnolo-permutation-list"),
 (68, U7, "v4f4:7.2.1.7:ans-6", "history", "none", V, P, "Answer 6: replaces a year, 1975 with 1963.", ""),
 (69, U7, "v4f4:7.2.1.7:ans-8", "math", "none", V, P, "Answer 8: corrects the second term of a signed permutation list (a_{n-1} becomes a_4).", ""),
 (70, U7, "v4f4:7.2.1.7:ans-8", "math", "none", V, P, "Answer 8: rewrites the last line to say a signed permutation of {1..n-1} yields n others by alternating signs.", ""),
 (71, U7, "v4f4:7.2.1.7:ans-9", "typo", "none", V, P, "Answer 9: changes one Arabic letter used as an example.", ""),
 (72, U7, "v4f4:7.2.1.7:ans-12", "math", "none", V, P, "Answer 12: adds 'and add 2' after multiplying by 5.", ""),
 (73, U7, "v4f4:7.2.1.7:ans-22", "cross-ref", "none", V, P, "Answer 22: two references to exercise parts shift by one (20(c) to 21(c); 18 to 19).", ""),
 (74, U7, "v4f4:7.2.1.7:ans-26", "new-text", "none", V, P, "Answer 26: remarks that the generating function has no closed form but satisfies a functional relation, 1+zB(z)=B(z/(1+z)).", ""),
 (75, U7, "v4f4:p111", "new-text", "none", V, P, "Adds two new epigraph quotations (Harpo Marx; Marcel Marceau) at the bottom of the page.", ""),
 (76, "v4f4:index", "v4f4:p112", "index", "none", FO, P, "Collects miscellaneous changes to the old index and new index entries (graph products, historical figures, poetic meters and so on) for pages 112 onward.", ""),
]
HEAD = "ord unit item nature concepts incorporated standing summary unrecorded_targets".split()
with open("research/errata/err4f4-resolution/data/annotations.tsv", "w") as fh:
    fh.write("\t".join(HEAD) + "\n")
    for r in R:
        assert len(r) == 9 and r[0] >= 5, r
        assert not any("\t" in str(c) or "\n" in str(c) for c in r), r
        fh.write("\t".join(str(c) for c in r) + "\n")
print(len(R), "annotations")
