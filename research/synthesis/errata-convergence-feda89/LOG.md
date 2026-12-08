# Errata convergence: does a longer fascicle life mean fewer errata in the hardcover? (8 December 2026)

Claim `errata-convergence` (admitted in #166, then held with an ordinary claim), swarm run
20261208T054729Z-feda89, hold sessions 7677adfc27ae (consolidation) and 9c5c926d1874. Data computed at origin/master d2f746dcf2; #166 changed only the claim status.
Tests R1 of `research/synthesis/inventory-relations-723c43/` at item level.

## Frozen before reading the data (05:58Z, the claim's stop test, unchanged)

- **Material:** integrated errata rows (`inventory/errata/*/*.tsv`), unit records and exercise
  tables (`inventory/units/`), and the integrated alignments under `research/inventory/*/data/`
  (hardcover `segments.tsv`, fascicle `page-zones.tsv`, 4A `section7-pages.tsv`). Pairs and windows
  exactly as the synthesis's `convergence.tsv` (16 pairs, equal windows from each era's first dated
  erratum). No new reading of the vendored sources was needed: no count here is new; every count is
  recomputed from integrated rows by the two scripts in `tools/`.
- **PASS iff** each hardcover erratum in each pair's window is classed carried-over or new with its
  basis, or unknown with the reason; R1 is stated as holding, failing or confounded by a named
  variable; the 4C prediction is stated with its window and threshold before any 4C errata exist.
- **Standing:** classes are `provisional` (they rest on provisional alignments); a `new` call rests
  only on absence from item lists carried from the drafts and is `conjecture`. Interpretations are
  conjecture and say so. No `inventory/` record is edited.
- **Budget:** one session, inside the hold (to 07:46Z).

## Method

`tools/classify.py REPO OUT` writes `data/items.tsv` (415 rows, one per hardcover erratum in a
window), `data/pairs.tsv` and `data/confounds.tsv`; `tools/verdict.py OUT` prints the group
comparisons (`data/verdict.txt`). Counterparts are found, in order, through the hardcover exercise
table's `fascicle_item` (exercises and answers), the same algorithm/theorem letter in the fascicle unit
record, and otherwise the page map hardcover page -> draft folio -> fascicle page. A counterpart is
*touched* if any fascicle erratum fell on it (same exercise, same item, or same mapped page), and
*amended* if one of those was an amendment or new text/exercise. Groups as R1: long exposure
4.8-5.8 y (Fascicles 2-4, 7 pairs), short < 3 y (Fascicles 0, 1, 5, 8 pairs), Fascicle 6 apart
(6.7 y, its hardcover window ends 2029, so today truncates it).

## Results (`observed` counts from integrated rows; groups long / short)

1. **Classification:** 415 hardcover rows: 328 carried (217 untouched, 57 touched, 54 amended),
   3 new (conjecture: 4A Algorithm W of 7.2.1.1, p.291, two rows; Algorithm I of 7.1.1, p.70; neither
   is in the draft or fascicle item lists), 84 unknown. Unknowns are concentrated where alignments are
   thin: 66 on Fascicle 0's three sections (no v4f0 exercise table; 4A Section 7 is aligned only on
   pp.2-16), 7 on 4B MPR answers without `fascicle_item`, 11 elsewhere (pages outside any segment).
2. **New material does not explain R1.** Counting only hardcover bugs on carried material, the ratio is
   long median 0.10 (0.00-0.36) against short 0.56 (0.22-1.40). Restricted to pairs with at most 25%
   unknown rows: long 0.14 (0.04-0.36, n=5) against short 0.55 (0.22-0.76, n=4). Spearman (exposure,
   carried ratio) over 16 pairs -0.50 (R1's raw ratio: -0.47).
3. **Not the equal-window rule.** With one fixed 640-day window (the shortest pair window) from each
   era's own first erratum: long median 0.10 (0.00-0.43), short 1.45 (0.22-5.25).
4. **Not the hardcover's reporting era.** Within 4A every section shares one hardcover (first erratum
   2010-12-08), so the hardcover-era community is identical: long median 0.10 against short 1.00. And
   4B's short pairs (fascicles 2019, hardcover 2022) sit with 4A's (carried 0.38, 0.76, 0.40).
5. **Not section length** (pages as recorded: long median 35, short 34.5; Spearman pages vs ratio
   0.06) **nor item mix** (hardcover answer share: long 0.33, short 0.41, overlapping ranges).
6. **Amendment share at incorporation** is higher for short exposure (fascicle amendments/rows 0.47
   against 0.35), but hardcover bugs on amended material are few (long 4 of 21 carried bugs, short
   13 of 103), so it cannot carry the gap.
7. **Bug depletion signature:** long-exposure fascicles drew more bugs per page (median 0.69 against
   0.42) and their hardcovers fewer (0.06 against 0.37 per page in the pair window). The residual
   hardcover bugs of long-exposure sections fall mostly on material the fascicle errata had already
   touched (15 of 21), short-exposure ones mostly on untouched material (38 of 103 touched).
8. **Repair begets repair (exercises):** 68 of 219 hardcover exercise/answer errata (0.31) fall on an
   exercise the fascicle errata had touched, against a base rate of 422 of 2,311 aligned exercises
   (0.18); z = 4.9 under a binomial null. Conjecture: either reworked exercises carry new bugs or
   long, hard exercises draw errata in both eras; these rows cannot separate the two.

## Verdict on R1

**Holds; not confounded by any variable the claim named, except that within 4A exposure is
inseparable from fascicle publication order** (Fascicles 2-4 came out in 2005-2006, 0-1 in 2008-2009,
and all reached the same hardcover in 2010; Spearman exposure vs fascicle year -0.69). The 4B short
pairs, from a fascicle era eleven years later, behave like 4A's short pairs, which argues against
fascicle era as the driver. Causation is not shown: 16 pairs from two hardcovers. Fascicle 6's 7.2.2.2
(6.7 y) is at 0.26 with its window about two-thirds elapsed; at its current rate it would end near
0.4, at the top of the long range. 7.2.2.1's non-convergence (0.76 carried) is mostly untouched
carried material (39 of 52 bugs), so it is not rework of the fascicle's corrections.

## Dated prediction for Volume 4C's 7.2.2.3 (recorded 2026-12-08, before any 4C errata exist)

No `err4c` is vendored and no 4C erratum is recorded (`sources/knuth/errata/`, 8 December 2026).
Fascicle 7's errata (err4f7) start 2025-01-01; 7.2.2.3 carries 203 bugs to 2026-11-06.
Window and measure exactly as `synth.py`: L = last minus first dated err4f7 erratum (index rows
excluded) when 4C's first dated erratum appears; ratio = 4C 7.2.2.3 bugs dated within L of 4C's first
dated erratum, over v4f7:7.2.2.3 bugs.

- **If L < 3 years** (4C's errata begin before about January 2028): ratio >= 0.20 (every short pair
  so far is >= 0.22); central expectation 0.4-0.8, as Fascicles 1 and 5.
- **If L >= 4.8 years** (4C's errata begin after about October 2029): ratio <= 0.45 (every long pair
  so far is <= 0.43).
- **Falsified** by a ratio below 0.20 with L < 3, or above 0.45 with L >= 4.8. For 3 <= L < 4.8 no
  threshold is predicted (no pair lies there). A later errata session can check it with
  `research/synthesis/inventory-relations-723c43/tools/synth.py` once 4C rows are integrated.
