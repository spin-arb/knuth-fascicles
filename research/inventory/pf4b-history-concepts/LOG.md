# Investigation log: fascicle-inventory--pf4b-history-concepts

Append-only. Acquired 2026-12-08 (session 9d20542dc071), mechanism `concepts:pf4b:7.2.1.7`, paths
this directory, `inventory/units/pf4b/7.2.1.7.toml` and fourteen named concept files. Peer in swarm
run 20261208T040738Z-723c43 (preference: fascicle sections that still have no concept records).
Draws on `research/inventory/pf4b-history` (the unit record, which left the history's own concepts
out of its frozen range).

Why this range: ranking every pre-fascicle and fascicle unit by the number of concept records that
name it, pf4b:7.2.1.7 is the only pre-fascicle content section with zero (its unit's `defines` is
empty; pf8b:7.2.2.5 is a two-page stub). Its printed counterparts v4f4:7.2.1.7 and v4a:7.2.1.7 have
none either.

## Frozen before writing records

**Range.** Pre-fascicle 4b, Section 7.2.1.7, main text pp.0-25, exercises pp.25-27, answers
pp.28-33 (`sources/registry.tsv:fasc4b.ps.gz`, sha256 95204027..., zeroth printing revision 7).

**Concept set (frozen).** Fourteen records for what the section itself introduces and that no
existing record carries: king-wen-ordering, morse-code-sequence, indian-prosody-ranking,
yamatarajabhanasalagam, algorithm-7-2-1-7n, seki-permutation-rule, ludus-clericalis,
tot-tibi-problem, genji-ko, indecomposable-set-partition, wallis-factorization-algorithm,
boscovich-partition-algorithm, hindenburg-combinatorial-school, llull-combinatorial-art. Concepts
already recorded (de-bruijn-cycle, plain-changes, set-partition, catalan-number, ...) are linked by
relation, not edited.

**Sources allowed.** The pinned PostScript fetched to a scratch directory and digest-checked;
conversion as in pf4b-history (repair_glyphs.py, Ghostscript pdfwrite, pdftotext -layout, page
renders). MSC2020 from the pinned MSC_2020.csv (digest-checked); OEIS entries fetched live and
saved. Nothing derived from the PostScript is committed.

**Completeness and accuracy rule.** Every content item has a page in pf4b and the standing it
earns: `observed` when read on that page; a recomputation is stated in evidence. Every count,
order or formula that can be recomputed from the draft's own data is recomputed by
`tools/recompute.py` (output in `data/recompute.txt`); a disagreement is recorded as a finding,
never smoothed. No prose, exercise or answer is transcribed. Pages are the draft's own; nothing is
asserted about Fascicle 4 or Volume 4A pages. MSC facets `provisional` (classification judgement,
code verified in the pinned file); no Wikidata facet without a saved answer.

**Accuracy check before integration.** Every `at` locator of every content item (whole
population) re-read against the page text; disagreements resolved on the page image.

**Budget.** This session, lease to 12:12Z, no paid services; network only for Knuth's site,
msc2020.org and oeis.org.

## Attempt 1 (2026-12-08 ~04:10-05:00Z): read, recompute, record

Pin re-verified (sha256 95204027... matches). Converted as in pf4b-history; printed page p is
form-feed chunk p + 4 of the `-layout` text. Read pp.0-33 in full.

Recomputation (`tools/recompute.py TEXT`, output `data/recompute.txt`; the printed lists compared
against are read from the local extraction, not carried in the tool). Every check agrees with the
draft:

- Morse code sequences: F(m+1) of them; the Prakrta Paingala unranking rule is a bijection whose
  inverse is ranking (m <= 12) and lists m = 7 in colex order; exercise 3's two Fibonacci
  decompositions and the rank 314159; continuant term counts F(n+1).
- yamatarajabhanasalagam: the quantity string S L L L S L S S S L is forced by the code names (3)
  and has eight distinct windows; confirmed on the p.3 page image.
- Algorithm N: the 44 compositions for n = 7, q = 3 equal answer 16's list; exhaustive and in
  decreasing lexicographic order for q <= 5, n <= 15; V(n) = F^(q)(n+q-1). Answer 17's relations
  for X, Y and the r = 0 count failed in a first instrumented run; the page image of answer 17
  (p.30-31) confirmed the reading, and the cause was ours: the backward scan's last test is of the
  sentinel a0 = 0 set in N1. Counting it, all four relations hold for q = 2..5.
- Seki: exact parity split for n = 3, 4; for n = 5 the same twelve basic permutations as answer 7
  and all 60 even permutations both alive and dead. Answer 8's repair, first misread from the text
  layer as a bare exchange of ends (which duplicates permutations already at n = 4), was read on the
  page image: ends exchanged and middle rotated by one; with it the split is exact for n = 3..8.
- Ludus Clericalis: classes 6/30/20; 56 H56 = 258.24; the integral 546.56; 42.5% of 216 H216.
- tot-tibi: brute force over 8! orders gives 3312 = 2304 + 432 + 576 exactly as answer 21 splits it;
  all seven verses of (20) and (19) scan, and only 329 and 1022 need tibi short-long (answer 19).
  The Dresden verse gives 24480 under our own syllable quantities (the draft prints none; recorded
  as such in the content's evidence).
- Set partitions: Bell(5) = 52, Bell(11) = 678570, 42 noncrossing of 5; indecomposable and
  complete-indecomposable sequences to n = 9; both generating-function identities of answer 26;
  eight complete indecomposable 5-line schemes including 14|235.
- Wallis: answer 28's divisor ranking and recursion reproduce all 52 of Wallis's factorizations in
  his exact order; the ranking is numerical for (7, 11, 13).
- Partition orders: (31) and (32) are the reverse of Algorithm 7.2.1.4P's order; (30) is increasing
  colex; answer 32's successor rule is exhaustive and repetition-free for parts {1, 7, 10}, n < 300.
- Llull/Schillinger binomials; (13) covers all 21 pairs of K7 once.
- King Wen (from OEIS A102241's terms, saved): the pairing rule of p.0 holds on all 64, with exactly
  the eight symmetric hexagrams 1, 2, 27, 28, 29, 30, 61, 62.

OEIS: A102241 (King Wen order; cites TAOCP 4A 7.2.1.7), A074664 (= indecomposable set partitions,
named for noncommutative symmetric polynomials), A098742 (indecomposable without singletons),
A016098 (crossing set partitions; cites genji-ko). Entries saved whole in `data/oeis-20261208.json`.

Records: 14 concept files written by `tools/write_concepts.py` (our own wording; three relations
to concepts with no record, fibonacci-number, determinant and coupon-collector-problem, dropped).
Unit pf4b:7.2.1.7 now lists them in `defines`.

**Finding (unit record).** Three bold run-in heads were missed by pf4b-history's glyph-width pass:
"Meanwhile, in Europe." (p.3), "Tacquet, van Schooten, and Izquierdo." (p.12) and "Where were the
trees?" (p.22); each read on its page image and added to the unit's subsections (16 now).

## Accuracy check

`tools/accuracy_check.py TEXT .` over the whole population: each of the 56 content items' page
carries its key phrase. First pass 49/56; all seven misses were text-layer forms (macrons and
umlauts as control bytes, fi/fl ligatures, decimal point printed as a colon), not record errors:
**56/56** with the keys in their text-layer form (`data/accuracy.txt`).
`software/validate/validate.py`: 0 problems.

## Not done (handoffs)

- `inventory/vocabularies/msc2020/codes.tsv` needs regenerating for codes first used here (05-03,
  01A25, 01A27, 01A32, 01A35, 01A45, 01A50, 11B39, 68R15, 00A65); all exist in the pinned file.
- A second reader for the MSC facets (all provisional).
- occurs_in links to the printed v4f4:7.2.1.7 and v4a:7.2.1.7 (zone offsets +48 and +486 are
  observed elsewhere, but the printed text was not read here).
- Further candidates not recorded: Izquierdo's cyclic genlex variations (exercise 14), Donnolo's
  permutation table, de Moivre's multinomial partitions (29), van Schooten's tableaux (14)-(18).
