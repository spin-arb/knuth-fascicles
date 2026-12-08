#!/usr/bin/env python3
"""Write the fourteen pf4b 7.2.1.7 concept records from the data below (our own wording).

Usage: python3 -I write_concepts.py REPO_ROOT
"""
import json
import sys

EV = "sources/registry.tsv:fasc4b.ps.gz"
RC = "research/inventory/pf4b-history-concepts/data/recompute.txt"
MSC = "code and label '%s' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf4b (sources/registry.tsv:fasc4b.ps.gz, sha256 95204027…) %s; match strength is a classification judgement, not yet second-read"
OEIS = "OEIS %s name read 2026-12-08: '%s' (research/inventory/pf4b-history-concepts/data/oeis-20261208.json); %s"
U = "pf4b:7.2.1.7"


def c(kind, text, page, ev, extra=""):
    return {"kind": kind, "text": text, "at": "pf4b:p%s" % page, "standing": "observed",
            "evidence": "%s p.%s%s" % (EV, page, ("; " + extra) if extra else "") if not ev else ev}


def obs(kind, text, page, note="", recomputed=""):
    e = "%s p.%s" % (EV, page) + (" (%s)" % note if note else "")
    if recomputed:
        e += "; recomputed in %s: %s" % (RC, recomputed)
    return {"kind": kind, "text": text, "at": "pf4b:p%s" % page, "standing": "observed", "evidence": e}


def rel(r, to, page, why, standing="observed"):
    return {"rel": r, "to": to, "standing": standing, "evidence": "%s p.%s: %s (%s)" % (U, page, why, EV)}


def msc(code, label, match, basis):
    return {"scheme": "msc2020", "code": code, "match": match, "standing": "provisional", "evidence": MSC % (label, basis)}


H05 = ("05-03", "History of combinatorics")
CONCEPTS = []

CONCEPTS.append(dict(
    id="king-wen-ordering", label="King Wen ordering of the I Ching hexagrams",
    aliases=["King Wen sequence", "Wen Wang order of the 64 hexagrams", "I Ching (Yijing) hexagram order"],
    type="historical-note",
    summary="The traditional order of the 64 hexagrams (binary 6-tuples of yin and yang lines) in the I Ching, Knuth's opening example of an ancient list of binary n-tuples: arranged in reflection or complement pairs but otherwise unsystematic, in contrast to Shao Yung's lexicographic order of about A.D. 1060 and Yang Hsiung's ranked ternary tetragrams.",
    content=[
        obs("definition", "Each of the 2^6 = 64 chapters of the I Ching is symbolized by a hexagram of six lines, each yin (broken) or yang (solid); the traditional sequence (1) is named after King Wen (c. 1100 B.C.), though no evidence dates such a list before the third century B.C. Hexagram 1 is pure yang, 2 pure yin, 64 alternates with yang on top.", 0, "display (1)",
            "64 distinct 6-bit values and the stated forms of hexagrams 1, 2 and 64 checked against OEIS A102241's data"),
        obs("theorem", "Pairing: every odd-numbered hexagram is followed by its top-to-bottom reflection unless the reflection leaves it unchanged; the eight reflection-symmetric hexagrams are paired with their complements (1 = 2, 27 = 28, 29 = 30, 61 = 62). Apart from the pairing and the placement of the four elemental trigrams the order looks random.", 0, "",
            "28 reflection pairs and 4 complement pairs; the symmetric hexagrams are exactly numbers 1, 2, 27, 28, 29, 30, 61, 62"),
        obs("history", "Shao Yung (about A.D. 1060) ordered the hexagrams lexicographically reading each from bottom to top, so a pattern could be found quickly; Leibniz, learning of it in 1702, wrongly inferred that Chinese mathematicians had known binary arithmetic.", 1),
        obs("history", "Yang Hsiung's Canon of Supreme Mystery (c. 2 B.C.) used 3^4 = 81 ternary tetragrams in strict lexicographic order, a complete ternary hierarchy (3 regions x 3 provinces x 3 departments x 3 families x 9 appraisals = 729 appraisals), with a radix-3 rule for the rank of each tetragram: ranking, but not unranking.", 1, "", "3^4 = 81 and 3*3*3*3*9 = 729"),
        obs("example", "Exercise 2 maps codons to hexagrams (two lines per nucleotide, superimposed) so that hexagrams 34-54 of the King Wen order give 21 consecutive distinct outcomes (the 20 amino acids and the stopper); the answer shows the coincidence is unremarkable: about 31% of all orderings of the 64 hexagrams admit such a mapping.", 28, "exercise 2 p.25-26, answer 2 p.28"),
    ],
    relations=[
    ],
    facets=[
        msc("01A25", "History of Chinese mathematics", "broadMatch", "pp.0-1: the I Ching's hexagram list, Shao Yung and Yang Hsiung"),
        msc(*H05, "broadMatch", "p.0: an ancient list of all 64 binary 6-tuples"),
        {"scheme": "oeis", "code": "A102241", "match": "exactMatch", "standing": "observed",
         "evidence": OEIS % ("A102241", "Hexagrams of the Yi Jing [or I Ching] interpreted in base 10, with the top line = 2^5 (most significant bit) and the bottom line as 2^0 (least significant bit).",
                             "its terms are the hexagrams in the popular (King Wen) book order and it cites TAOCP Volume 4A Section 7.2.1.7; the pairing rule of pf4b p.0 holds on all 64 terms (research/inventory/pf4b-history-concepts/data/recompute.txt)")},
    ],
))

CONCEPTS.append(dict(
    id="morse-code-sequence", label="Morse code sequence (meters of m beats)",
    aliases=["m-beat rhythm", "Fibonacci meter", "Pingala-Hemachandra rhythms", "matra-vrtta"],
    type="mathematical-object",
    summary="A sequence of short (one-beat) and long (two-beat) symbols with a fixed total number m of beats; there are F(m+1) of them. Indian prosodists listed, ranked and unranked them, finding the Fibonacci numbers; Hindenburg's school later generated them as the terms of continuants.",
    content=[
        obs("definition", "Treating a short syllable as one beat and a long syllable as two, the patterns with exactly m beats are Morse code sequences of length m; there are F(m+1) of them (exercise 4.5.3-32), 21 for m = 7, listed as (2). Their study led Indian prosodists to the Fibonacci numbers.", 2, "display (2)",
            "count F(m+1) for m = 1..15"),
        obs("method", "Unranking (Prakrta Paingala, c. 1320): to find the kth pattern, start from m shorts, write d = F(m+1) - k as a greedy sum of Fibonacci numbers F(j1) + ... + F(jt), and for each j replace the two shorts at beats j-1, j by a long. Example: the 5th pattern of (2) uses 21 - 5 = 16 = F7 + F4.", 2, "",
            "the rule is a bijection k -> pattern for every m <= 12 and its inverse is ranking; for m = 7 it lists the 21 sequences in colex order with long before short"),
        obs("data", "Exercise 3: the millionth 30-beat meter in this colex ranking corresponds to F31 - 10^6 = F28 + F22 + F20 + F18 + F16 + F14 + F9, and the pattern whose longs sit at F5, F8, F10, F16, F18, F27, F30 has rank F31 - (sum) = 314159.", 28, "answer 3",
            "F31 = 1346269; both decompositions and the rank 314159 agree; unranking 10^6 and ranking the result return 10^6"),
        obs("history", "Narayana Pandita generalized to compositions of m with parts <= q, meeting the qth-order Fibonacci numbers later used in polyphase sorting, with ranking and unranking (exercise 16).", 2),
        obs("history", "Hindenburg's school: H. A. Rothe found how to step from a Morse code sequence to its lexicographic successor or predecessor, and J. C. Burkhardt generated them by number of dashes; their aim was listing the terms of the continuant K(x1, ..., xn), Eq. 4.5.3-(4).", 22, "",
            "K(x1..xn) has F(n+1) terms for n = 1..14"),
    ],
    relations=[
        rel("counts", "fibonacci-number", 2, "there are F(m+1) Morse code sequences of length m", standing="provisional"),
        rel("generalises", "algorithm-7-2-1-7n", 2, "Narayana's compositions with parts <= q generalise the q = 2 case", standing="provisional"),
    ],
    facets=[
        msc("11B39", "Fibonacci and Lucas numbers and polynomials and generalizations", "relatedMatch", "p.2: the m-beat sequences number F(m+1) and their ranking uses Fibonacci sums"),
        msc("05A15", "Exact enumeration problems, generating functions", "broadMatch", "p.2: exact count F(m+1) of the m-beat sequences"),
        msc("01A32", "History of Indian mathematics", "relatedMatch", "pp.1-2: Indian prosody as the source of the concept"),
    ],
))
# fibonacci-number may not exist as a record; fixed up by main() if absent

CONCEPTS.append(dict(
    id="indian-prosody-ranking", label="Ranking and unranking of poetic meters (Indian prosody)",
    aliases=["Pingala's prastara", "uddishta and nashta", "Chandahsastra enumeration", "Kedara's listing of meters"],
    type="historical-note",
    summary="Pingala's Chandahsastra (before A.D. 400) gave procedures to find the index of any n-syllable pattern of short and long syllables and the pattern of any index, the earliest known ranking and unranking of binary n-tuples; Kedara (8th century) gave a step-by-step listing procedure, possibly the first explicit algorithm for combinatorial generation.",
    content=[
        obs("history", "Sanskrit syllables are short or long; Vedic verses have n syllables per line (n <= 8 typically), so prosodists classified all 2^n patterns. Pingala's Chandahsastra (written before A.D. 400, date uncertain) explained how to rank a pattern and unrank an index, going beyond Yang Hsiung's ranking-only scheme; his methods were also related to exponentiation (Algorithm 4.6.3A).", 1, "pp.1-2"),
        obs("history", "Kedara's Vrttaratnakara (thought to be 8th century) gave a step-by-step listing of all n-tuples of shorts and longs, essentially Algorithm 7.2.1.1M for radix 2; perhaps the first explicit algorithm for combinatorial sequence generation.", 2),
        obs("history", "Pingala's code names for the eight three-syllable meters (3) are memorised through the nonsense word yamatarajabhanasalagam (see that record).", 2, "display (3)"),
        obs("history", "Of all pre-computer authors surveyed, only Kedara and Narayana explained a way of passing directly from one pattern to its successor without auxiliary tables.", 21),
    ],
    relations=[
        rel("variant-of", "algorithm-7-2-1-1m", 2, "Kedara's procedure is essentially Algorithm 7.2.1.1M with radix 2"),
        rel("applied-to", "morse-code-sequence", 2, "the m-beat ranking of Prakrta Paingala extends the n-syllable ranking", standing="provisional"),
        rel("attributed-to", "person:pingala", 1, "Chandahsastra"),
        rel("attributed-to", "person:kedara", 2, "Vrttaratnakara"),
    ],
    facets=[
        msc("01A32", "History of Indian mathematics", "broadMatch", "pp.1-2: Pingala, Kedara and Prakrta Paingala"),
        msc(*H05, "broadMatch", "p.1: ranking and unranking of binary n-tuples in antiquity"),
    ],
))

CONCEPTS.append(dict(
    id="yamatarajabhanasalagam", label="yamatarajabhanasalagam (mnemonic de Bruijn cycle)",
    aliases=["yamatarajabhanasalagam", "Pingala's ganas mnemonic"],
    type="historical-note",
    summary="A ten-syllable Sanskrit nonsense word whose syllable quantities, short and long, contain every three-syllable meter exactly once, each just after its code name; traced at least to C. P. Brown's Sanskrit Prosody (1869), it is the earliest known appearance of a binary de Bruijn sequence.",
    content=[
        obs("construction", "The quantities of ya ma ta ra ja bha na sa la gam are S L L L S L S S S L (S short, L long); its eight windows of three consecutive syllables are the eight 3-syllable meters, and the window starting at each of the first eight syllables is the meter that syllable names in (3).", 3, "display (4), page image read",
            "the quantity string is forced by the code names of (3) and its 8 windows are all distinct; read also on the page image of p.3"),
        obs("history", "Origin obscure; Subhash Kak traced it at least to C. P. Brown's Sanskrit Prosody (1869), p.28, so it is the earliest known appearance of a de Bruijn cycle encoding binary n-tuples.", 3),
    ],
    relations=[
        rel("exemplifies", "de-bruijn-cycle", 3, "a linear de Bruijn sequence of order 3 over {short, long}"),
        rel("requires", "indian-prosody-ranking", 2, "it encodes Pingala's code names (3)", standing="provisional"),
    ],
    facets=[
        msc("01A32", "History of Indian mathematics", "broadMatch", "p.3: a Sanskrit mnemonic"),
        msc("68R15", "Combinatorics on words", "relatedMatch", "p.3: a word containing every 3-letter binary word once"),
    ],
))

CONCEPTS.append(dict(
    id="algorithm-7-2-1-7n", label="Algorithm 7.2.1.7N (compositions with parts at most q)",
    aliases=["Algorithm N (answer 7.2.1.7-16)", "Narayana's composition generator"],
    type="algorithm",
    summary="Answer 16's five-step algorithm that visits all compositions of n with every part at most q, in decreasing lexicographic order; Narayana Pandita (1356) gave essentially this procedure with the strings reversed. It makes F^(q)(n+q-1) visits.",
    content=[
        obs("contract", "Input n >= 1 and q >= 1. Visits every composition a1 ... at of n with 1 <= aj <= q exactly once, in decreasing lexicographic order; for n = 7, q = 3 there are 44, from 331 to 1111111.", 30, "answer 16, steps N1-N5",
            "the 44 compositions for n = 7, q = 3 equal the printed list; for q <= 5, n <= 15 every composition is visited once, in decreasing lexicographic order"),
        obs("method", "Keep the composition in a1..at with a sentinel a0 = 0 and a remainder r. Fill: append as many parts q as fit, then the remainder if positive; visit. Then scan back from the end over trailing 1s; if the scan reaches the sentinel, stop; otherwise decrease that part by one, set r to the total of what follows it plus one, truncate after it, and fill again.", 30, "answer 16"),
        obs("cost", "Visits V(n) = F^(q)(n+q-1) = Theta(alpha_q^n) (qth-order Fibonacci, exercise 5.4.2-7). The tests in the backward scan number X(n) = X(n-1) + ... + X(n-q) + 1 = V(0) + ... + V(n) = (q V(n) + (q-1) V(n-1) + ... + V(n-q+1) - 1)/(q-1); the fill sets a part to q exactly Y(n) = X(n-q) times; the fill finds r = 0 exactly V(n-q) times.", 30, "answer 17, pp.30-31",
            "V, X, Y and the r = 0 count instrumented for q = 2..5, n <= 17: all four relations hold when the scan's final test of the sentinel a0 counts as a test"),
        obs("history", "Narayana's sutras 79-80 give essentially this procedure with the strings reversed (decreasing colex), calling it a famous method of old dramatic art; no earlier description is known except for q = 2.", 30, "answer 16"),
    ],
    relations=[
        rel("generalises", "morse-code-sequence", 2, "q = 2 gives the m-beat sequences", standing="provisional"),
        rel("attributed-to", "person:narayana-pandita", 26, "exercise 16 is credited to Narayana Pandita, 1356"),
    ],
    facets=[
        msc("68R05", "Combinatorics in computer science", "broadMatch", "p.30: an algorithm generating combinatorial patterns"),
        msc("05A17", "Combinatorial aspects of partitions of integers", "relatedMatch", "p.26: compositions (ordered partitions) of n with bounded parts"),
    ],
))

CONCEPTS.append(dict(
    id="seki-permutation-rule", label="Seki's rule for live and dead permutations",
    aliases=["Seki Takakazu's determinant expansion rule", "alive and dead permutations"],
    type="historical-note",
    summary="Seki's 1683 recursive scheme for listing the n! permutations split into 'alive' (even) and 'dead' (odd) ones, to write out determinants: basic permutations from the live ones of size n-1, then rotations and reflections. It works for n <= 4 and fails from n = 5; answer 8 gives a repair.",
    content=[
        obs("method", "Start with 12 alive, 21 dead. For n > 2: prefix 1 to every live permutation of n-1 with entries increased by 1, giving (n-1)!/2 basic permutations; from each form its n rotations (8) and the n rotations of its reversal (9). For odd n the rotations are alive and the reversals dead; for even n each row alternates alive, dead.", 6, "rules (8), (9)"),
        obs("example", "n = 3: basic 123 gives alive 123, 231, 312 and dead 321, 132, 213. n = 4: basic 1234, 1342, 1423; 1342 yields the eight signed terms of (10).", 6, "display (10)",
            "n = 3 and n = 4 give an exact even/odd split of all n! permutations"),
        obs("limitation", "The rule fails for n > 4: for n = 5 the twelve basic permutations lead to all 60 even permutations being both alive and dead, since (9) differs from (8) by an even permutation; the error went unrecognised for centuries.", 29, "answer 7; p.6",
            "same set of 12 basic permutations; alive and dead intersect in 60 permutations for n = 5 and 360 for n = 6"),
        obs("construction", "Repair (answer 8): replace (9) by the permutations of (8) with their two ends exchanged and the middle rotated by one place; all parities then come out right and both classes put a1 in every position (a dual Sims table for the alternating group). Bezout (1764) published a simpler signed generation.", 29, "answer 8, page image read",
            "with this replacement the rule splits all n! permutations exactly into even and odd for n = 3..8"),
    ],
    relations=[
        rel("attributed-to", "person:takakazu-seki", 6, "1683 booklet on elimination"),
        rel("applied-to", "determinant", 6, "listing the signed terms of an n x n determinant", standing="provisional"),
    ],
    facets=[
        msc("01A27", "History of Japanese mathematics", "broadMatch", "p.6: Seki's 1683 scheme"),
        msc("05A05", "Permutations, words, matrices", "relatedMatch", "p.6: generation of even and odd permutations"),
    ],
))

CONCEPTS.append(dict(
    id="ludus-clericalis", label="Ludus Clericalis (Wibold's game of virtues)",
    aliases=["Wibold's dice game", "game of 56 virtues"],
    type="puzzle",
    summary="Bishop Wibold of Cambrai's dice game (c. 965) assigning one of 56 virtues to each multiset of three dice; Knuth uses it for the early knowledge of the 56 = C(8,3) throws and asks for the expected number of throws until every virtue has appeared, a coupon-collector problem with unequal probabilities.",
    content=[
        obs("definition", "Each of the 56 unordered throws of three dice (combinations of 6 things 3 at a time with repetition, C(8,3)) names a virtue; players claim virtues as first thrown and the most virtuous wins; two virtues whose six dice total 21 combine. Balderic's chronicle about 150 years later records the table in lexicographic order.", 7, "pp.7-8",
            "56 throws: 6 triples, 30 with one pair, 20 all different; pairs totalling 21 are complementary triples"),
        obs("data", "Exercise 10: equal chances would give 56 H56 ~ 258.2 throws, but the three kinds occur with probabilities 1/216, 1/72 and 1/36, so the expected number of throws to see all 56 is the integral from 0 to infinity of 1 - (1 - e^(-t/216))^6 (1 - e^(-t/72))^30 (1 - e^(-t/36))^20 dt ~ 546.6, about 42% of the bound 216 H216.", 29, "answer 10",
            "56 H56 = 258.24, integral 546.56, ratio 0.425"),
        obs("history", "Another medieval manuscript ordered the 56 throws ad hoc (12); Lydgate's 'Chaunce of the Dyse' (early 1400s) indexes 56 verses in decreasing lexicographic order.", 8, "display (12)"),
    ],
    relations=[
        rel("exemplifies", "multiset-combination", 7, "the 56 throws are the 3-combinations of 6 with repetition"),
        rel("reduces-to", "coupon-collector-problem", 29, "exercise 10 is a coupon collector problem with unequal probabilities (exercise 3.3.2-8)", standing="provisional"),
    ],
    facets=[
        msc("60C05", "Combinatorial probability", "broadMatch", "p.29: expected waiting time to collect all 56 throws"),
        msc("01A35", "History of mathematics in Late Antiquity and medieval Europe", "relatedMatch", "p.7: a 10th-century game"),
    ],
))

CONCEPTS.append(dict(
    id="tot-tibi-problem", label="The tot-tibi problem (Proteus verse enumeration)",
    aliases=["Bauhuis's verse", "Proteus verses", "permutable poetry", "scannable permutations of 'Tot tibi sunt dotes'"],
    type="puzzle",
    summary="How many of the 8! orderings of the words of Bauhuis's Latin hexameter 'Tot tibi sunt dotes, Virgo, quot sidera caelo' still scan as a hexameter? Prestet, Wallis, Leibniz, Whitworth and Hartley gave 2196, 3276, 3096, 2580 and 2880; James Bernoulli's 3312, found by what is now the backtrack method, is correct.",
    content=[
        obs("definition", "Words and quantities (23): tot, sunt, quot long; dotes, caelo long-long; sidera long-short-short; tibi short-short or short-long; Virgo long-long or long-short. A hexameter (22) is four feet each dactyl (long-short-short) or spondee (long-long), a dactyl, then a spondee or trochee: 32 patterns.", 15, "displays (22)-(23)"),
        obs("data", "Exactly 3312 permutations scan (answer 21): 2304 with tibi short-short and Virgo long-long and 432 with tibi short-long and Virgo long-short, when the fifth foot does not start inside a word, plus 576 where it starts in the middle of caelo, dotes or Virgo.", 31, "answer 21",
            "brute force over all 40320 orders gives 3312, split 2736 = 2304 + 432 with no word broken at the fifth foot and 576 with one"),
        obs("history", "Puteanus (1617) printed 1022 permutations (one per star in Ptolemy's catalogue; actually 1020 distinct), 139 of them with tibi short-long (verses 329 and 1022 of display (20)); Prestet 2196 (1675) then 3276 (1689); Wallis 3096 (1685); an anonymous reviewer, almost certainly Leibniz, 2580 (1686); Whitworth and Hartley 2880 (1902); Bernoulli 3312 (1692 lecture, proof in Ars Conjectandi 1713).", 16, "pp.14-17; answers 19, 22",
            "all seven verses of (20) and the original (19) scan; only 329 and 1022 need tibi short-long"),
        obs("method", "Bernoulli succeeded by an exhaustive, carefully indented case analysis that is the backtrack method; the problem is a special case of exact cover (Section 7.2.2).", 17),
        obs("example", "Exercise 20: the 1617 Dresden verse 'Dant tria jam Dresdae ...' (Kleppis) has 24480 scannable permutations, against Leibniz's 45870.", 31, "answer 20",
            "24480 by brute force, under our own assignment of syllable quantities (Dant, jam, ceu, sol, dat long; tria short-short; Dresdae, lucem long-long; lumina long-short-short), which the draft does not print"),
    ],
    relations=[
        rel("exemplifies", "backtracking", 17, "Bernoulli's derivation adhered to the backtrack method"),
        rel("reduces-to", "exact-cover-problem", 17, "readily solved as a special case of exact cover"),
        rel("attributed-to", "person:james-bernoulli", 16, "first correct count, 3312"),
    ],
    facets=[
        msc("05A05", "Permutations, words, matrices", "broadMatch", "p.15: counting permutations of eight words subject to a metrical pattern"),
        msc("01A45", "History of mathematics in the 17th century", "relatedMatch", "pp.14-17: 1617-1713 attempts"),
    ],
))

CONCEPTS.append(dict(
    id="genji-ko", label="Genji-ko diagrams (set partitions of five)",
    aliases=["genji-ko", "Genji incense game", "genji-mon"],
    type="historical-note",
    summary="A Japanese incense game (from about 1500) whose 52 outcomes are the set partitions of five scents, each drawn as a diagram of five vertical bars joined by horizontals and named after a chapter of the Tale of Genji; the earliest known systematic use of set partitions. The 42 diagrams without crossings correspond to Catalan objects.",
    content=[
        obs("definition", "Five incense packets burned in turn; guests guess which are the same, i.e. which of the Bell(5) = 52 partitions of {1,...,5} was chosen. Each partition is a diagram of five vertical lines, blocks joined across the top (Fig. 47, read right to left: 12|345, 124|35, 1|24|35). Each of the 52 is named after a chapter of the Tale of Genji (25), in no logical order.", 17, "Fig. 47, display (25)",
            "Bell(5) = 52"),
        obs("theorem", "The 42 genji-ko diagrams of (25) with no intersecting lines correspond to the 5-node binary trees and forests (noncrossing partitions are Catalan-counted, C5 = 42), a fact learned only in the 20th century.", 23, "",
            "42 noncrossing partitions of {1..5}"),
        obs("history", "Japanese followers: Matsunaga found the Bell-number recurrence (26) and counts by block sizes; Arima's Shuki Sanpo (1769) solves Bell(n) = 678570 for n = 11; Saka (1782) found the recurrence (27) for Stirling subset numbers and tabulated n <= 11; Honda's recursive listing is exercise 24.", 18, "pp.18",
            "Bell(11) = 678570"),
        obs("example", "Exercise 27 asks how many partitions have a diagram with at most one crossing; the answer notes the diagrams must be made precise (all lines of a block of equal height) and that noncrossing ones number C_n.", 32, "answer 27"),
    ],
    relations=[
        rel("exemplifies", "set-partition", 17, "the 52 partitions of a 5-set"),
        rel("counts", "bell-number", 17, "52 = Bell(5) outcomes", standing="provisional"),
        rel("exemplifies", "catalan-number", 23, "the 42 noncrossing diagrams"),
    ],
    facets=[
        msc("01A27", "History of Japanese mathematics", "broadMatch", "pp.17-18: the game, its diagrams and the Japanese work it inspired"),
        msc("05A18", "Partitions of sets", "relatedMatch", "p.17: diagrams of all set partitions of {1..5}"),
        {"scheme": "oeis", "code": "A016098", "match": "relatedMatch", "standing": "observed",
         "evidence": OEIS % ("A016098", "Number of crossing set partitions of {1,2,...,n}.",
                             "its comments cite the genji-ko chapter heads for Bell(5) = 52 and their crossing cases; pf4b p.23 counts the 42 noncrossing ones, the complement (52 - 42 = 10 crossing)")},
    ],
))

CONCEPTS.append(dict(
    id="indecomposable-set-partition", label="Indecomposable set partition (complete rhyme scheme)",
    aliases=["atomic set partition", "rhyme scheme", "complete indecomposable partition"],
    type="mathematical-object",
    summary="A partition of {1,...,n} that is not the union of a partition of {1,...,k} and one of {k+1,...,n} for any 0 < k < n; with no singleton blocks it is a 'complete' rhyme scheme that does not split into two poems. Counts 1, 1, 2, 6, 22, 92, 426, ... with generating function 1 - 1/B(z) in terms of the Bell numbers.",
    content=[
        obs("definition", "Exercises 25-26: a rhyme scheme for n lines is a set partition (lines in a block rhyme); complete means no singleton (every line rhymes with another, exercise 7.2.1.5-35), indecomposable means no split into a k-line and an (n-k)-line poem (exercise 7.2.1.2-100), and the single-block scheme is excluded as trivial.", 27, "exercises 25-26"),
        obs("data", "Indecomposable partitions a_n = 1, 1, 2, 6, 22, 92, 426 (n = 1..7); also complete a'_n = 0, 1, 1, 3, 9, 33, 135; the count asked for in exercise 26 is a'_n - 1 for n >= 2. a_n also counts symmetric polynomials of degree n in noncommuting variables (Wolf 1936).", 32, "answer 26",
            "brute force for n <= 9: a = 1,1,2,6,22,92,426,2146,11624 and a' = 0,1,1,3,9,33,135,609,2985"),
        obs("formula", "With B(z) the ordinary generating function of the Bell numbers, A(z) B(z) = B(z) - 1, so A(z) = 1 - 1/B(z); and the sum of a'_n z^n is z(B(z) - 1)/(1 + z B(z)). B(z) has no especially nice closed form.", 32, "answer 26",
            "both identities checked on the first 9 coefficients"),
        obs("example", "Puttenham's Arte of English Poesie (1589) drew seven such 5-line schemes (28); there are eight, and the missing one is 14|235, the reflection of its second pattern.", 32, "answer 25; display (28) p.19",
            "the eight complete indecomposable non-trivial partitions of {1..5} include 14|235"),
        obs("construction", "Indecomposable set partitions with n > 1 correspond to vacillating tableau loops with no three consecutive zero shapes (exercise 7.2.1.5-27).", 32, "answer 26"),
    ],
    relations=[
        rel("specialises", "set-partition", 32, "a set partition with no proper prefix block-union"),
        rel("requires", "bell-number", 32, "its generating function is 1 - 1/B(z)"),
    ],
    facets=[
        msc("05A18", "Partitions of sets", "broadMatch", "p.32: a class of set partitions"),
        msc("05A15", "Exact enumeration problems, generating functions", "relatedMatch", "p.32: counts and generating functions"),
        {"scheme": "oeis", "code": "A074664", "match": "closeMatch", "standing": "observed",
         "evidence": OEIS % ("A074664", "Number of algebraically independent elements of degree n in the algebra of symmetric polynomials in noncommuting variables.",
                             "its comments identify it also as the number of indecomposable (atomic) set partitions; terms 1, 1, 2, 6, 22, 92, 426 agree with answer 26 (pf4b p.32) and with the brute force to n = 9; close rather than exact because the entry is named for the polynomial interpretation")},
        {"scheme": "oeis", "code": "A098742", "match": "relatedMatch", "standing": "observed",
         "evidence": OEIS % ("A098742", "Number of indecomposable set partitions of [1..n] without singletons.",
                             "a'_n of answer 26 (0, 1, 1, 3, 9, 33, 135), the complete indecomposable subclass; terms agree with the brute force to n = 9")},
    ],
))

CONCEPTS.append(dict(
    id="wallis-factorization-algorithm", label="Wallis's algorithm for listing factorizations",
    aliases=["Wallis's aliquot-parts listing", "factorizations of an integer (Wallis 1685)"],
    type="algorithm",
    summary="John Wallis's 1685 method for listing all factorizations of an integer, equivalently all partitions of a multiset of primes: order the divisors by number of prime factors and then colexicographically, take each divisor in decreasing order as first factor and recursively list the cofactor's factorizations whose first factor does not exceed it. With lexicographic divisor order it would be Algorithm 7.2.1.5M.",
    content=[
        obs("method", "Answer 28: rank the divisors of n (as prime words like cbbaaa) by number of prime factors, then colex; for each divisor d in decreasing rank make d the first factor and append every factorization of n/d whose first factor ranks <= d.", 32, "answer 28",
            "this rule reproduces Wallis's 52 factorizations of a^3 b^2 c in exercise 28 in exactly his order"),
        obs("data", "For a^3 b^2 c Wallis listed 52 factorizations, starting cbbaaa, cbbaa.a and ending c.b.b.a.a.a.", 27, "exercise 28", "52 distinct factorizations, equal in number and order to the rule's output"),
        obs("history", "With the divisors in lexicographic order the procedure is Algorithm 7.2.1.5M on multiplicities (1, 2, 3); Wallis's ranking tends to follow numerical order when a, b, c are of similar size, exactly so for (a, b, c) = (7, 11, 13); generating the divisors amounts to generating multiset combinations (bounded compositions).", 33, "answer 28",
            "the divisor ranking is increasing numerically for (a, b, c) = (7, 11, 13)"),
        obs("history", "Factorizations of p^3 q^2 r are the partitions of the multiset {p,p,p,q,q,r}; Wallis's generality kept him from the special cases (prime powers: integer partitions; squarefree: set partitions) and so from partition numbers, Bell numbers and Stirling numbers.", 19),
    ],
    relations=[
        rel("solves", "multiset-partition", 19, "lists all factorizations, equivalent to multiset partitions"),
        rel("variant-of", "algorithm-7-2-1-5m", 33, "equivalent to Algorithm 7.2.1.5M under lexicographic divisor order"),
        rel("attributed-to", "person:john-wallis", 19, "Discourse of Combinations (1685), chapter 3"),
    ],
    facets=[
        msc("05A18", "Partitions of sets", "relatedMatch", "p.19: multiset partitions, of which set partitions are the squarefree case"),
        msc("05A17", "Combinatorial aspects of partitions of integers", "relatedMatch", "p.19: prime-power case gives integer partitions"),
        msc("01A45", "History of mathematics in the 17th century", "broadMatch", "p.19: Wallis 1685"),
    ],
))

CONCEPTS.append(dict(
    id="boscovich-partition-algorithm", label="Boscovich's partition generation",
    aliases=["Boscovich's algorithm (1747)", "partitions with parts in a set S"],
    type="algorithm",
    summary="R. J. Boscovich's 1747 method, the first published direct (successor-step) algorithm for integer partitions, visiting them in exactly the reverse of Algorithm 7.2.1.4P's order; his 1748 sequels restricted parts to a set S and generated partitions into m parts.",
    content=[
        obs("history", "Giornale de' Letterati (Rome, 1747): for n = 6 the outputs (32) run 111111, 11112, 1122, 222, 1113, 123, 33, 114, 24, 15, 6, precisely the reverse of Algorithm 7.2.1.4P's order, which Knuth preferred as slightly easier and faster.", 21, "display (32)",
            "(32) is the reverse of decreasing lexicographic order"),
        obs("history", "1748 sequels: partitions with parts in a given set S (for raising sparse multinomials to powers; he required gcd(S) = 1, though the method can fail when 1 is not in S), and partitions of n into m parts, a task done slightly better by Hindenburg's Algorithm 7.2.1.4H.", 21),
        obs("method", "Answer 32, parts in {1, 7, 10}: write the current partition as a.10 + b.7 + c.1, starting from c = n; if c >= 7 trade seven 1s for a 7; else if c + 7b >= 10 add a 10 and keep only 1s for the rest (c + 7b - 10 of them); else stop. For n = 20 this lists 20x1, 7+13x1, 2x7+6x1, 10+10x1, 10+7+3x1, 2x10.", 33, "answer 32",
            "the six partitions for n = 20 agree; the rule visits every partition of n into {1, 7, 10} exactly once for n = 1..299"),
        obs("history", "Predecessors listed partitions only by building on lists of smaller cases: de Moivre (1697) in increasing colex order (30), Montmort (1708) in increasing lexicographic order (31), the reverse of Algorithm 7.2.1.4P.", 20, "displays (30), (31); answer 31",
            "(30) is increasing colex and (31) is the reverse of decreasing lexicographic order"),
    ],
    relations=[
        rel("solves", "integer-partition", 21, "generates all partitions of n"),
        rel("variant-of", "algorithm-7-2-1-4p", 21, "visits the same partitions in exactly the reverse order"),
        rel("attributed-to", "person:roger-joseph-boscovich", 21, "Giornale de' Letterati 1747-1748"),
    ],
    facets=[
        msc("05A17", "Combinatorial aspects of partitions of integers", "broadMatch", "p.21: generation of integer partitions"),
        msc("01A50", "History of mathematics in the 18th century", "relatedMatch", "p.21: 1747-1748"),
    ],
))

CONCEPTS.append(dict(
    id="hindenburg-combinatorial-school", label="Hindenburg's combinatorial school",
    aliases=["Hindenburg's Combinatorial School", "kombinatorische Schule"],
    type="historical-note",
    summary="C. F. Hindenburg and about a dozen followers (Leipzig, 1776-c.1800) who promoted combinatorial lists and formalism; they found Algorithm 7.2.1.4H, rediscovered Narayana's Algorithm 7.2.1.2L, and contributed Rothe's Morse-sequence successor and Klugel's permutation method (later Ord-Smith's), but little new mathematics, and gave combinatorics a bad name.",
    content=[
        obs("history", "Hindenburg invented Algorithm 7.2.1.4H (partitions into m parts) and rediscovered Narayana's Algorithm 7.2.1.2L for multiset permutations; his 1776 booklet gave combinatorial meaning to decimal digits and ended with tables of 0000-9999.", 21, "pp.21-22"),
        obs("history", "His 1796 Sammlung called de Moivre's multinomial theorem the most important proposition in analysis; Rothe's successor rule for Morse code sequences and Burkhardt's listing by number of dashes served to enumerate continuant terms; on its p.53 Klugel gave the permutation listing now called Ord-Smith's algorithm (7.2.1.2, Eqs. (23)-(26)).", 22),
        obs("history", "Mittag-Leffler later shelved the school's work as 'Dekadenter'; Ettingshausen's Die combinatorische Analysis (1826) was the first text to treat generation methods perspicuously (lexicographic principles, permutations, combinations, partitions).", 22),
    ],
    relations=[
        rel("attributed-to", "person:carl-friedrich-hindenburg", 21, "founder of the school"),
    ],
    facets=[
        msc("01A50", "History of mathematics in the 18th century", "broadMatch", "pp.21-22: Leipzig, 1776-1800"),
        msc(*H05, "broadMatch", "pp.21-22: a school of combinatorial analysis"),
    ],
))

CONCEPTS.append(dict(
    id="llull-combinatorial-art", label="Llull's combinatorial art (ars combinatoria)",
    aliases=["Ars Magna", "Llullian circles", "Lullian art", "ars combinatoria"],
    type="historical-note",
    summary="Ramon Llull's method (c. 1274 onward) of identifying basic principles, coding them by letters and contemplating all their pairwise and triple combinations, drawn as complete graphs, stair-step charts and movable concentric wheels; extended by Kircher (1669) to complete bipartite graphs and echoed in Schillinger's musical system.",
    content=[
        obs("history", "Ars Compendiosa Inveniendi Veritatem (c. 1274): sixteen attributes of God give C(16,2) = 120 short essays; seven virtues and seven vices give C(14,2) = 91 subchapters; other chapters split into 28, 105, 6 and 120. Wibold's 56 virtues would have needed C(56,2) = 1540.", 8, "pp.8-9", "120, 91, 28, 105, 6, 1540"),
        obs("construction", "Fig. 44 (1280) draws the sixteen letter-coded attributes as the complete graph K16 and the virtues and vices as two independent K7s; Fig. 45 (c. 1325) reduces to nine (B..K) with the C(9,2) = 36 pairs in a stair-step chart, triangles as three-valued logics, and a vertical table that exercise 11 deciphers as the C(6,3) = 20 combinations of (b,c,d,B,C,D) in lexicographic order, with two typographic errors.", 9, "Figs. 44-45; answer 11 pp.29-30", "36 and 20"),
        obs("history", "Movable concentric wheels let several letter sets be combined at once; Kircher's Ars Magna Sciendi (1669) added five wheels and drew complete bipartite graphs K(m,n) (Fig. 46, K(9,9)).", 11, "Fig. 46"),
        obs("example", "Schillinger's System of Musical Composition (1946), the most extensive modern Llull-like work, lists the 24 permutations of {a,b,c,d} in plain-changes order and gives (13), a universal cycle of 2-combinations of {0,...,6}: an Eulerian trail in K7 using each of the 21 pairs once.", 12, "display (13)",
            "the 21 cyclically adjacent pairs of (13) are all distinct and exhaust the 2-subsets of 7"),
    ],
    relations=[
        rel("attributed-to", "person:ramon-llull", 8, "c. 1232-1316"),
        rel("exemplifies", "combination", 8, "systematic contemplation of all pairs and triples"),
    ],
    facets=[
        msc("01A35", "History of mathematics in Late Antiquity and medieval Europe", "broadMatch", "pp.8-11: Llull's 13th-14th century works"),
        msc(*H05, "broadMatch", "pp.8-12: combinations as a method of inquiry"),
        msc("00A65", "Mathematics and music", "relatedMatch", "p.12: Schillinger's combinatorial composition"),
    ],
))


def toml_str(s):
    return json.dumps(s, ensure_ascii=False)


def inline(d):
    return "{ " + ", ".join("%s = %s" % (k, toml_str(v)) for k, v in d.items()) + " }"


def render(cn):
    out = []
    out.append("id = %s" % toml_str(cn["id"]))
    out.append("label = %s" % toml_str(cn["label"]))
    out.append("aliases = [%s]" % ", ".join(toml_str(a) for a in cn["aliases"]))
    out.append("type = %s" % toml_str(cn["type"]))
    out.append('summary = """%s"""' % cn["summary"])
    out.append('defined_in = ["%s"]' % (cn.get("defined_in") or U))
    out.append("occurs_in = []")
    out.append("content = [")
    out += ["  %s," % inline(x) for x in cn["content"]]
    out.append("]")
    out.append("relations = [")
    out += ["  %s," % inline(x) for x in cn["relations"]]
    out.append("]")
    out.append("facets = [")
    out += ["  %s," % inline(x) for x in cn["facets"]]
    out.append("]")
    out.append('merged_into = ""')
    return "\n".join(out) + "\n"


def main():
    import os
    root = sys.argv[1]
    have = {f[:-5] for f in os.listdir(os.path.join(root, "inventory/concepts"))}
    mine = {cn["id"] for cn in CONCEPTS}
    for cn in CONCEPTS:
        if cn["id"] == "algorithm-7-2-1-7n":
            cn["defined_in"] = "pf4b:7.2.1.7:alg-N"
        kept = []
        for r in cn["relations"]:
            t = r["to"]
            if t.startswith("person:") or t in have or t in mine:
                kept.append(r)
            else:
                print("dropped relation to missing record:", cn["id"], r["rel"], t)
        cn["relations"] = kept
        with open(os.path.join(root, "inventory/concepts/%s.toml" % cn["id"]), "w") as f:
            f.write(render(cn))
    print("wrote", len(CONCEPTS))


if __name__ == "__main__":
    main()
