# Investigation log: fascicle-inventory--pf0b-boolean-basics

Append-only. Session 04fb57434b1b acquired the slug 2026-12-06 ~15:18Z (lease to 21:17Z) as a
fresh peer in swarm run 20261206T151504Z-ceaa43's successor (run 20261206T151504Z-2ef453), told
only `take one`, with the shared preference for deepening the evidenced mathematical inventory
(broadword computation, BDDs, Boolean evaluation, representations of functions; independently
usable results; source mathematics distinguished from independent discoveries). The adjacent
pre-fascicle 0c (7.1.2) was already held by a peer (`pf0c-boolean-evaluation`), so this
investigation takes pre-fascicle 0b, which pf1b-bdd's findings named as pinned and uninventoried.
Note: the claim's recorded checkpoint branch reads `inventory/pf0c-boolean-evaluation` because the
local branch had that name when the claim was made; the record lives on
`inventory/pf0b-boolean-basics`.

## Frozen at acquisition (before reading the source)

**Range.** Pre-fascicle 0b, a draft of Section 7.1.1 *Boolean basics* (with the opening of
Section 7.1), whole: main text, exercises, answers.

**Question.** (1) Locate the section: unit record with page span, run-in subsections, every named
algorithm, theorem, lemma, corollary, table and figure, and every exercise head (number, page,
rating, answer page) in a sidecar. (2) Condense the operative mathematics into concept records
(normal forms and prime implicants; Horn functions with Algorithm C; Krom functions and 2SAT with
Theorem K; monotone self-dual functions and Theorem P; median algebras, median graphs, Algorithm H
and median labels; threshold and symmetric functions; canalizing functions; the counting tables).
(3) Recompute the draft's printed counts (Tables 3-5 and the 14-class display) from the
definitions by independent exact computation, and pursue what the recomputation opens.

**Sources allowed.** `sources/registry.tsv:fasc0b.ps.gz` only (sha256 f704c4ba..., re-fetched and
digest-matched 2026-12-06), plus, for classification facets and sequence identification only,
OEIS entries and the pinned MSC2020 / ACM CCS files already used by pf1a/pf1b. Reading aids as in
pf1a-bitwise: glyph repair (`../pf1a-bitwise/tools/repair_glyphs.py`) -> gs pdfwrite -> pdftotext
-layout/-raw; formulas whose glyphs the text layer loses (overbars, medians' angle brackets,
subscripts) read on page renders. Nothing derived from the source is committed.

**Completeness and accuracy rule.** Every section in range has a record; every named algorithm,
theorem, lemma, corollary, table and figure the source shows is listed with its page; every
exercise head is located or its absence stated; page numbers are printed folios (printed page =
PDF page - 4, checked on running heads). Every assertion carries standing and evidence: what the
source prints is `observed` with page; our computations, reconstructions and any value the source
does not print are `provisional` and say so. Every recomputed number is compared with the printed
value and every disagreement is recorded, not smoothed. No prose, step text or exercise text is
transcribed. Before integration, at least 10 sampled assertions are re-read against the source.

**Budget.** One session of about 5 hours; computations limited to what finishes in minutes on
4 cores; no paid services; network only for Knuth's site and OEIS.

**Correction to the heading above (15:20Z).** The rule was written after the main text pp.1-33 had
been read once for orientation (to choose the concept records and see that Tables 3-5 exist), but
before any exercise or answer was read and before any number was recomputed. The completeness
rule, budget and source restriction were not adjusted to what that reading showed. The swarm run
is 20261206T151504Z-2ef453.

## Attempt 1 (15:20-15:55Z): exact recomputation of Tables 3-5 and (95)

Three independent routes, each from the class definitions in the text (never from a printed count):
`tools/tables_small.py` (plain Python, every function, n <= 4; threshold decided both by LP and by
integer weights |w| <= 3, required to agree; Horn/Krom closure sets compared with conjunctions of
clauses for n <= 3); `tools/boolcount.c` (all 2^32 functions at n = 5, four threads, 80 s; orbits by
canonical representative under S5 and under the 3840-element group with output complement;
threshold supplied by `tools/threshold5.py`: LP on the 7581 monotone functions, closed under
variable complementation, cross-checked by integer weights |w| <= 5); `tools/burnside.py`
(Burnside over conjugacy classes, parity union-find, canalizing by inclusion-exclusion over the
2n constant-cofactor events; n <= 6) plus n = 6 monotone/both by decomposition on the last
variable. Results: 117 checks at n <= 4 and all n = 5, 6 values computed agree with the print.

One failure, ours: boolcount reported 0 NPN orbits for 'both' at n = 5. Monotone self-dual is not
closed under complementing variables, so the canonical member of an orbit lies outside the class.
Rescue (`tools/table5_both.py`): count orbits that meet the class, and separately orbits of
self-dual threshold functions (a closed class). Both give 7 at n = 5 but they split at n = 6:
monotone self-dual functions form 30 S6-classes (Table 4 prints 30), of which 1684 functions in
21 classes are threshold (Table 5 prints 21). So Table 5's 'both' row counts self-dual threshold
functions while Tables 3 and 4's 'both' rows count monotone self-dual ones: in each table 'both'
refers to the two rows above it. Answer 123 (p.75) independently supports this (its n = 7, 8
classes 135, 2470 continue the Table 5 row), as do OEIS A001532 and A008840.

## Attempt 2 (15:55-16:20Z): operative readback of the main text

`tools/readback.py` executes 65 claims and constructions from pp.6-33 (list in its docstring):
Algorithm C implemented literally from C1-C6 on the 640 grammar clauses (core 148 propositions,
88 adjacency pairs = answer 46, checked against random derivations and a parser); the comedians'
2SAT built from the schedule (37), not from the glyph-damaged (38); Post's construction (2046 =
2^11 - 2 medians as a formula); median laws by the zero-one principle; Fig. 7; labels (63) and
Corollary C's hull; Algorithm H with Subroutine I implemented as printed (I8 read on a 220 dpi
render), checked on 64 median graphs including 60 random reduced median sets; Table 2's labels
both from truth tables and from Algorithm H; the network (69) against (70); Theorem F's
construction run on Table 2's labels (18 clusters, a retraction of the 7-cube onto the 12 labels);
threshold conversions (81)-(89) incl. (89) on all 2^20 inputs; Theorem T for n = 3, 4; (91) and
Sasaki's (92) for m <= 4. Formulas whose bars, brackets or asterisks the text layer loses were
read on renders of pp.10, 12, 18, 24, 27, 28, 30, 31, 32. Zero disagreements.

Not compared: the module-by-module drawing of (74) (only its first four clusters, which the text
names, and the network's behaviour); the bars of (71) (compared as column pairs plus count).

## Attempt 3 (16:20-16:40Z): what the recomputation opened

1. Minimal integer weights (`tools/min_weights.py`, independent): max over threshold functions
   of the least max|wj| is 1, 1, 2, 3, 5 for n = 1..5; 32000 five-variable functions need 5,
   e.g. [5x1 + 3x2 + 2x3 + 2x4 + x5 >= 9]. This explains why weights |w| <= 4 reach only 62572
   of the 94572 threshold functions of 5 variables.
2. Exercise 123 [46] asks for the number of self-dual threshold functions of ten variables.
   Derivation (ours, `tools/selfdual_threshold.py`): f -> f(x, 1) is a bijection from self-dual
   threshold functions of n+1 variables onto threshold functions of n variables, with explicit
   weights (w, W - 2t + 1) and threshold W - t + 1 for the inverse. Checked by LP for n <= 5 and
   exhaustively for n + 1 <= 4. Hence the requested number equals the number of threshold
   functions of 9 variables, which OEIS A000609 gives as 144130531453121108 (fetched 2026-12-06;
   a value from the literature, not recomputed here). Provisional: it rests on our derivation and
   an external term; the draft (2008) treats the question as open, and whether the printed
   Volume 4A updates the exercise is not established from the sources allowed.
3. Horn(n) = 2 x (number of Moore families): every nonempty AND-closed family with or without
   1..1 pairs off; Table 3's Horn row halved equals A102896 for n = 0..6.

OEIS was consulted only for identification; after about ten requests oeis.org temporarily
refused further JSON requests, so A001206, A003432, A000617, A109456 were not fetched and are
not cited.

## Records written (16:40-17:05Z)

`tools/build_unit.py` -> inventory/units/pf0b/7.1.1.toml (14 subsections incl. the 7.1 opening,
7 algorithms: C, H in the text, X and E in exercises 27 and 31, B, P, K in answers 29, 30, 104;
13 theorems/lemmas/corollaries; Figs. 6-8; Tables 1-5; equations (1)-(95)) and the sidecar of
133 exercises (39 recommended; research problems 68, 91, 92, 119, 123 as the preface lists; 92 has
no printed answer; preface credit queries and Schensted credits marked). `tools/write_concepts.py`
-> 27 new concept records and pf0b items appended to prime-implicant, monotone-boolean-function,
two-sat, implication-digraph. MSC2020 file re-fetched, same digest as pinned.
software/validate/validate.py: 0 problems.

## Accuracy re-check (before integration)

Seed 20261206, 12 of the 109 observed content statements, re-read on the cited pages (text layer,
and renders where glyphs are lost): Theorem S proof (p.26); 2SAT linear time and median sets
(pp.11-16, 26); the multilinear example (p.6); Sasaki (92) (p.31-32 render); Tarjan sink order and
exercise 54 (p.16); Corollary F proof (p.28); Theorem P attribution (p.17); Algorithm H contract
(p.23); answer 30's cost and Morreale (p.55); Theorem Q (p.9); median axioms and distributive
laws (p.19); symmetric-function examples (pp.31-33). 12/12 agree.

## Residual gaps (left visible)

- n = 6 entries not recomputed: Horn, Krom, threshold (Tables 3, 4), monotone (Table 4),
  threshold (Table 5); Horn and threshold n = 6 match OEIS terms only.
- Exercises and answers are located (sidecar) but their content is condensed only where the main
  text needed it (answers 27, 30, 31, 46, 47, 84, 91, 95, 123). Algorithms X, B, P, K have no
  concept records of their own.
- inventory/vocabularies/msc2020/codes.tsv is not regenerated (path not declared); new codes used:
  03B05, 05C12, 05C20, 05C60, 05C75, 05E18, 08A40, 08A62, 90C05, 92B20.
- The p.30 cross-reference 'Table 2 on page 71' disagrees with this draft's p.25; recorded only.
- Errata: err4f0 (printed Fascicle 0) not aligned with this draft.
