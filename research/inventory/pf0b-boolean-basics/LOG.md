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
