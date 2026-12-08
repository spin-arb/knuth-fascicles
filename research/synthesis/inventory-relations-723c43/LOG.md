# Synthesis: what the inventory now shows (8 December 2026)

Claim `synthesise` (recurring), swarm run 20261208T040738Z-723c43, hold session d10e705c310c.
Base: origin/master fe398aa2b7 (after #147). First synthesis delta in this repository: the claim
asks for the deltas since the last synthesis, so the range is every integrated record.

## Frozen before reading (04:15Z)

- **Material:** every record under `inventory/` (529 concepts, 282 unit records, 2,637 errata rows,
  9,055 located exercises, 72 exercise-semantics rows) and every second-reader verdict table under
  `research/crosswalk/*/data/` at fe398aa2b7; deltas read where a relation touches them.
- **Accept a relation only if** it is computed from integrated records by a script kept in
  `tools/` (so anyone can recompute it), no single delta states it, and, where it rests on a count,
  the count is re-derived cold from the vendored primary source independently of our TSVs.
- **Standing:** counts are `observed` (records and sources); interpretations are `conjecture` and
  say so. No record under `inventory/` is edited by this synthesis; implied work goes to idea
  claims with their own stop tests.
- **Budget:** one session, ending well before the hold's 06:13Z expiry.

## Method

`tools/synth.py REPO OUT` writes the tables in `data/`; `tools/cold_count.py REPO` recounts errata
heads by printed page range directly from `sources/knuth/errata/*.textxt`. Both standard library,
read-only.

## Cold re-reads

- Completeness of the errata layer: in every vendored errata file the entry heads equal the TSV rows
  plus the four worked examples on page 0.666 (err4f6's contiguous ordinals 5-211 confirm the one
  head my line regex missed). So the convergence counts below are not artefacts of unresolved rows.
- `cold_count.py`: v4f3:7.2.1.4 91 rows / 28 bugs (records: 91 / 28, exact); v4f5:7.2.2.1 141 / 68
  (records 145 / 68; the difference is shared boundary pages and heads split across lines);
  v4b:7.2.2.1 to 13 April 2025 104 / 50 (records 106 / 52). The ratio for 7.2.2.1 is 0.74 cold
  against 0.73 from the records.
- err1f1.textxt lines 433 and 517 print the page keys `141.40` and `141.74` (Knuth's slip for
  `1f1`); err4f1.textxt line 475 prints the date `(10.06.31)`, 31 June 2010, which does not exist.

## Attempts

1. Duplicate detection through shared exact external identifiers: **no** two concept records share
   an `exactMatch` Wikidata, Wikipedia or OEIS identifier. The 95 shared identifiers are all
   hub-and-spoke (one exactMatch plus related/broad matches), which is the intended SKOS use.
   Label/alias collisions found two real overlaps (below, R6) and several harmless ones
   (`Algorithm C` in three sections, theorem primes).
2. Errata by unit, then by fascicle-to-hardcover pair in an equal time window (R1).
3. All 1,517 second-reader verdicts tallied and the 40 non-agreements read (R3, R4).
4. Coverage per work (R2, R5).
