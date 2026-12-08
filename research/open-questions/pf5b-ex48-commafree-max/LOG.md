# pf5b exercises 46 and 48: maximum commafree codes

Investigation `open-questions--pf5b-ex48-commafree-max`, mechanisms `oq:pf5b:ex-48`, `oq:pf5b:ex-46`. Append-only.

## Frozen before searching (2026-12-08, 13:00Z)

**Located question.** Pre-fascicle 5b (`sources/registry.tsv:fasc5b.ps.gz`, sha256 0e8695be…3ffb, dated 11 Sep 2019), section 7.2.2, p.30:
exercise 46 [M30] asks, in our words, whether for every word length n there is a binary commafree code that
contains one word from every aperiodic cycle class; answer 46 (p.43) says no (n = 12 refuted by SAT) and that the
maximum binary code for n = 12 is unknown. Exercise 48 [M42] asks for a maximum commafree code of length 4 on
5 letters; answer 48 (p.44) says the maximum is unknown, and that the ternary n = 6 case is open too (116 classes;
a full code is refuted by SAT).

**Evidence for or against.** (a) A located statement, in a freely available source, of each maximum (with its
standing: claimed by whom, with what method). (b) Independently computed codes of the claimed sizes, verified by a
checker that is separately validated by reproducing answer 47's counts (28, 144, 2304 codes of sizes 3, 18, 57
for m = 2, 3, 4). A found code is proof of the lower bound. (c) Upper bounds only where our own UNSAT run finishes
inside budget; an unfinished run is recorded as such, never as evidence.

**Method.** Own Python checker (direct definition: no codeword occurs at an interior offset of any concatenation
xy of codewords). SAT via python-sat (CaDiCaL 1.9.5 bundled) with a prefix/suffix auxiliary encoding, checked
against the direct pairwise encoding on small cases.

**Budget.** About 3 wall-clock hours on 4 cores; any single solver call 45 minutes at most.

**Sources consulted (free only).** fasc5b.ps.gz (pinned above); Knuth's errata files vendored at
sources/knuth/errata/err4f5.textxt and err4b.textxt; Crossref, Unpaywall and Semantic Scholar metadata for
DOI 10.1007/s10817-023-09662-6 (the article itself is closed access: not read).

## Literature status (free sources, read 2026-12-08)

| source | what it establishes | standing |
|---|---|---|
| sources/knuth/errata/err4f5.textxt, amendment "4f5.213 replacement for last paragraph of answer 46" (21.02.08) | A. Windsor found by SAT in 2021 a binary commafree code for n = 12 with a word from every cycle class except [000011001011]: size 334 = 335 - 1. With answer 46's refutation of 335 (Knuth's SAT run), the maximum is 334. | observed (Knuth's text); method claimed, not shown |
| err4f5.textxt, amendment "4f5.214 replacement for answer 48" (21.02.08) | Windsor found by SAT a code of size 139 = (5^4 - 5^2)/4 - 11 for m = 5, n = 4 and proved 140 impossible; also that an optimum ternary n = 6 code has 113 = 116 - 3 words. | observed (Knuth's text) |
| err4f5.textxt, Knuth's note list near the end of the file | "Windsor's commafree codes? (I asked him Dec21 to tell me if he publishes)" | observed; superseded by the next row |
| sources/knuth/errata/err4b.textxt, amendment "4b.406 append new line to answer 48" (23.02.18) | cites Journal of Automated Reasoning 67 (2023), 12:1-12:10 | observed |
| Crossref / Unpaywall / Semantic Scholar metadata for DOI 10.1007/s10817-023-09662-6 (fetched 2026-12-08) | A. A. Windsor, "Computer-Aided Constructions of Commafree Codes", J. Automated Reasoning 67 (2023), no. 1, article 12, published 17 Feb 2023; Unpaywall oa_status "closed", no repository copy | observed (metadata) |
| web search snippets of the article's abstract | W_4(5) = 139, W_6(3) = 113, W_12(2) = 334 | provisional: snippet only, the closed article was not read |

So all three of pf5b's open maxima were settled in 2021 and published in 2023; the 2019 draft's "unknown" markers on
exercises 46 and 48 are superseded by Knuth's own amendments. The err4f5 note asking whether Windsor publishes is a
stale to-do in that file (the answer, JAR 2023, is already in err4b). The v4f5 exercise sidecar already links answers
46 and 48 to these errata rows (inventory/errata/err4f5.textxt/p183-223.tsv).

## Validation of the checker and encodings (13:00-13:02Z)

`tools/cf.py`: `is_commafree` is the direct definition; `build` gives two CNF encodings, `direct` (one clause per
x, y, offset) and `presuf` (auxiliary "some codeword has suffix s / prefix p" variables, O(words x n) clauses).
Every code a solver returns is re-checked by `is_commafree` before it is counted (`tools/solve.py`).

| case | answer 47 says | direct | presuf |
|---|---|---|---|
| m=2, n=4, size 3 | 28 codes | 28 | 28 |
| m=3, n=4, size 18 | 144 | 144 | 144 |
| m=4, n=4, size 57 | 2304 | - | 2304 (`data/m4n4-57-all.txt`) |
| m=4, n=4, size 58 | none (57 is the 1960s maximum) | - | UNSAT, 0.4 s |

## Constructions (python-sat 1.9.dev26, CaDiCaL 1.9.5, one core each)

| target | result | time | file |
|---|---|---|---|
| m=5, n=4, >= 139 | SAT, 139 words, commafree verified; omits 11 classes 0203 0412 0413 0414 1213 1214 1314 2223 2233 2333 2434 | 3.2 s | data/m5n4-139.txt |
| m=3, n=6, >= 113 | SAT, 113 words, verified; omits 011012 011022 012022 | 0.2 s | data/m3n6-113.txt |
| m=2, n=12, >= 334 | SAT, 334 words, verified; omits 001011001111 | 20 s | data/m2n12-334.txt |
| m=2, n=12, >= 334 with classes 000011001011 and 001011001111 both required | SAT, verified; omits 000011010011 | 90 s | data/m2n12-334-other.txt |

The three binary omitted classes found (Windsor's 000011001011 and our 001011001111, 000011010011) all lie in one orbit of
the reversal/complement group, {000011001011, 000011010011, 001011001111, 001101001111} (checked by `cf.py`: reversal
of 000011001011 gives class 000011010011; complement gives 001101001111; both give 001011001111).

## Upper bounds

- m=3, n=6, >= 114: UNSAT after 127 s (python-sat CaDiCaL 1.9.5). Repeated on the DIMACS export (`tools/dimacs.py`;
  CNF sha256 3367d9e4…66ba, 1766 vars, 13560 clauses) with Ubuntu's cadical 1.7.3: `s UNSATISFIABLE` in 92 s, writing a
  text DRAT proof of 340.9 MB (sha256 68a7df51…8da6; not committed: size). Checking it with drat-trim (built from
  github.com/marijnheule/drat-trim at 2e3b2dc0) was refused by this session's automatic permission check; not retried.
  Standing: two solver verdicts, proof unchecked. Agrees with Windsor's 113.
- m=5, n=4, >= 140 and m=2, n=12, >= 335: both unfinished at the 45-minute cap (13:02-13:49Z; the python-sat
  interrupt was not honoured, so both were killed at 48 minutes). No verdict; Windsor's and Knuth's refutations stand
  unreproduced here.
- Binary n=12, 334 words with all four orbit classes required (does the omitted class have to lie in that orbit?):
  unfinished at its 40-minute cap (13:19-13:59Z), killed. Open here.

## Verdict (frozen)

Literature: all three maxima are settled (334, 139, 113), located in Knuth's own errata with Windsor's 2023 article
as the publication; standing observed for Knuth's statements, provisional for the closed article's contents.
Independent computation: lower bounds 139, 113 and 334 proved by explicit verified codes; upper bound 113 for
ternary n = 6 by two solver verdicts with an unchecked DRAT proof; upper bounds 139 and 334 not reproduced within budget.

## Next

1. In a session allowed to run drat-trim: regenerate the CNF with `tools/dimacs.py 3 6 114`, check sha256 3367d9e4…,
   run cadical with a DRAT proof and check it.
2. Refute 140 (m = 5, n = 4) and 335 (binary n = 12) with symmetry breaking (letter permutations and reflection;
   2*5! = 240 for m = 5) or cube-and-conquer; Knuth's n = 12 split into seven subproblems is a template.
3. Decide whether the omitted binary n = 12 class must lie in the orbit of [000011001011] (same tools, longer budget).
