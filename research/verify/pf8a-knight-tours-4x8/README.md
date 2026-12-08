# reproduce-and-verify--pf8a-knight-tours-4x8

Append-only investigation record. Acquired 2026-12-08 ~11:57Z (session f107c5d2ae53) from a scheduled owner routine in run 20261208T114446Z-aa76a5: `take one` with a preference for reproduce-and-verify. Mechanism `verify:pf8a:ans-37`, the example the programme claim itself names and which no earlier investigation had taken (`frontier.py evidence 62176`: only the claim text).

## Source

pf8a, `fasc8a.ps.gz` (sources/registry.tsv: sha256 `edf5e819…0d4432e`, re-fetched 2026-12-08 and the digest matched), Section 7.2.2.4, draft dated 8 May 2026. Exercise 37 [22] (p.51) asks how many 4 × 8 knight's tours there are; answer 37 is on p.77 (the draft's own folios, read from a Ghostscript 10.02.1 pdfwrite rendering plus `pdftotext -layout`). Restated, not transcribed:

- **C1** Tours starting at cells 1, 2, 3, 4 of row 1 number 7630, 2740, 2066, 3108 respectively.
- **C2** Tours starting at cells 1-4 of row 2 number zero.
- **C3** Hence there are exactly 4 × (7630 + 2740 + 2066 + 3108) = 62,176 tours (the factor 4 being the board's left-right and top-bottom symmetry: tours are counted as directed sequences by starting cell).
- **C4** All of them are open, because they begin and end in the top or bottom row.
- **C5** Among all these tours, 1904 cannot be represented by a single Rudraṭa-style sloka, because all 32 syllables would have to be identical.
- **C6** Only the tour of answer 36(ii) and its reversal after 180° rotation are representable by a sloka with 12 distinct syllables (read: 12 is the maximum, attained by exactly two tours).

## Frozen rule and budget (written 2026-12-08 ~12:00Z, before any computation)

- **Board and moves.** 4 rows × 8 columns, cells numbered row-major 0..31 (row 1 = top row as printed, cell 1 = leftmost). A tour is a directed sequence of all 32 cells, consecutive cells a knight's move apart. A closed tour is one whose last cell is a knight's move from its first.
- **Sloka reading (interpretive assumption, recorded as such).** Following exercise 36, a sloka's 32 syllables are written row-major on the board and the tour must read the same verse: with tour t_1..t_32 and syllable s_i at row-major cell i, the requirement is s_k = s_{t_k} for all k. The syllables are therefore constant on the cycles of the permutation k -> t_k, and the maximum number of distinct syllables a tour admits is the number of cycles of that permutation (the same for the inverse). C5 then counts tours whose permutation is a single 32-cycle; C6 says the maximum cycle count over all tours is 12 and is attained by exactly two tours, related by t'_k = 31 - t_{33-k} (0-based cells: reversal composed with 180° rotation). Whether these two are answer 36(ii)'s tour is not testable here (the printed diagram does not survive text extraction) and stays `unknown` unless a rendered page image settles it.
- **Methods.** M1: a C depth-first enumerator with bitmasks, counting tours by starting cell and recording the cycle statistic for each tour. M2: an independent Python implementation of a different method: dynamic programming over (visited set, endpoint) is infeasible at 2^32 × 32, so M2 is a second DFS written separately, in Python, with the move table derived differently (coordinate deltas vs. a precomputed adjacency list in C) and a different cycle-counting routine; plus a cross-check against OEIS for the total, pinning the entry fetched.
- **Agreement.** Exact equality for every count (C1, C2, C3, C5, the C6 maximum and its multiplicity); C4 agrees if no counted tour is closed; the C6 symmetry agrees if the two maximal tours satisfy the stated relation. A disagreement is re-run with M2 before it is reported and is recorded as an observation with both values; nothing in the inventory is "corrected".
- **Budget.** 1 hour wall, 4 cores; enumeration expected in seconds. Nothing outward.

## Results (2026-12-08 ~12:20Z)

Both methods ran to completion inside the budget (M1 73 s on one core; M2 7 s wall on four cores, its dead-end pruning being sound: it rejects only states with an unreachable unvisited cell or two cells that would both have to be the last). Their outputs are identical in every reported quantity: per-cell tour counts, closed count, the full cycle-count histogram and the two maximal tours.

| claim | computed (M1 = M2) | printed (answer 37, p.77) | verdict |
|---|---|---|---|
| C1 tours from row-1 cells 1-4 | 7630, 2740, 2066, 3108 | 7630, 2740, 2066, 3108 | agrees |
| C2 tours from row-2 cells 1-4 | 0, 0, 0, 0 | none | agrees |
| C3 total | 62,176 (= 4 × 15,544; rows 1 and 4 mirror each other, each row is a palindrome, rows 2-3 contribute nothing) | 62,176 | agrees |
| C4 closed tours | 0 | all open | agrees |
| C5 tours whose permutation k -> t_k is one 32-cycle | 1904 | 1904 | agrees |
| C6 maximum number of cycles, and how many tours reach it | 12, by exactly 2 tours | 12, only two tours | agrees |
| C6 the two are reversal-plus-180°-rotation images | t'_k = 31 - t_(33-k) holds | stated | agrees |
| C6 the 12-cycle tour starting at cell 0 is answer 36(ii)'s | its 31 moves, drawn at the cell centres over a 600 dpi rendering of p.77's diagram (ii), lie along the printed thread at every segment, and both printed endpoint circles (row 1 cell 1; row 4 cell 3) are its endpoints | stated | agrees (visual overlay; the overlay image is not kept, being drawn on the printed figure) |

The 12-cycle tours, 0-based row-major cells: `0 17 27 12 29 23 6 21 31 14 4 19 2 8 25 10 16 1 11 28 13 7 22 5 15 30 20 3 18 24 9 26` and its image `5 22 7 13 28 11 1 16 26 9 24 18 3 20 30 15 21 6 23 29 12 27 17 0 10 25 8 2 19 4 14 31`. The full distribution of cycle counts over the 62,176 tours (data/m2-compare.txt) is 1904, 7964, 14486, 16050, 12134, 6096, 2386, 882, 194, 62, 16, 2 for 1..12 cycles; the draft prints only its two ends.

**OEIS.** A123935, "Number of (directed) Hamiltonian paths on the 4 X n knight graph", has a(8) = 62176 (revision 10, pinned in data/oeis-pin.tsv): a third, external agreement for C3, and confirmation that answer 37 counts directed tours. The `knights-tour` concept record has no OEIS facet; A123935 is a candidate for classification-crosswalk (not written here: outside this investigation's paths).

**Incidental.** The exercise sidecar row `pf8a:7.2.2.4:ex-37` (page 51, answer page 77, rating 22) agrees with this reading of the same pinned source. The attribution to Flye Sainte-Marie (1877) in answer 37 was not checked.

**Budget.** About 25 minutes wall. Nothing outward; no discrepancy, so nothing for needs_louis.
