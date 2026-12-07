# fascicle-inventory--v4b-printed-units: printed Volume 4B aligned to the pf5a-c and pf6a drafts

**Question.** Align the printed sections of Volume 4B (2022: Mathematical Preliminaries Redux,
7.2.2 Backtrack programming, 7.2.2.1 Dancing links, 7.2.2.2 Satisfiability, and their answers) to
the inventoried pf5a/pf5b/pf5c/pf6a draft unit records, by piecewise draft-to-print offsets tested
against every err4b row that names a numbered item, and write printed `inventory/units/v4b/`
records with provenance, standing and evidence, recording where print and draft diverge and which
locators are provisional. Models: v4f2, v4f5, v4f6/v4f7 printed-units investigations. Not in scope:
redoing the err4b resolution (`research/errata/err4b-resolution/`), Fascicle 0, or 4A.

**Frozen rule and budget (set 2026-12-07T18:08Z, before reading any err4b anchor against a draft).**

- Sources: the integrated `inventory/errata/err4b.textxt/` rows (page key and named item), the
  publisher's free Volume 4B contents start pages as already recorded in
  `research/errata/err4b-resolution/data/sections.tsv`, the free alpha drafts
  `fasc5a/5b/5c/6a.ps.gz` (digest-checked against `sources/registry.tsv`, rendered with
  Ghostscript and `pdftotext -layout`), the pf5a-c/pf6a unit records and sidecars, and the
  integrated v4f5/v4f6 printed records for comparison. No copy of Volume 4B is read; none is free.
- Why piecewise: 4B is a reset hardcover, not a reprint of the drafts' pages (MPR grows from 26 to
  29 pages, 7.2.2 starts at 30 not 28, 7.2.2.2 at 185 not 1), so one offset per zone is not
  assumed. For each (section, region = text+exercises | answers), every err4b row naming a
  numbered item with a draft counterpart gives an anchor offset = printed page - draft page
  (an interval when the draft item spans pages). Anchors are ordered by draft page. A **segment**
  is a maximal run of consecutive anchors whose offset intervals share a common value; that value
  is the segment's offset. A segment offset is `observed` only with >= 2 anchors, at least one of
  which I re-find in the rendered draft myself; a one-anchor segment is `provisional`.
- Items (subsection headings, algorithms, theorems, figures, tables, exercises, answers): an item
  named by an err4b anchor at its predicted page is `observed`; an item lying between two anchors
  of one observed segment gets the offset, `provisional`; an item between segments with different
  offsets, or before the first / after the last anchor, gets the page **range** bracketed by the
  neighbouring anchors (and the contents start/end of its section), standing `provisional` with
  the range, and an exact page `unknown`. An anchor whose printed page lies outside its section's
  contents span, or whose item the draft lacks, is recorded (`divergence` / `no-draft-item`), never
  adjusted. Exercise-number identity between draft and print is an inference, tested by the
  monotonicity of anchor offsets (an exercise anchor whose offset falls below the preceding
  anchor's by more than 2 pages is a recorded `order-break`).
- Records: `_work`, front matter, preface, notes on the exercises, `mpr`, `7.2.2`, `7.2.2.1`,
  `7.2.2.2`, answers, appendices, index, with exercise sidecars for the four content units; item
  counts `unknown` unless the sources fix them. Each item carries `draft_item`.
- Checks before integration: `software/validate/validate.py` 0 problems; 20 seeded alignment rows
  recomputed independently from the rendered draft text and the err4b rows; result in this README.
- Budget: this session, lease to 21:03Z (about 3 hours); no paid or non-free source.

## Result (2026-12-07)

**Volume 4B keeps each draft section's page breaks and resets only its start.** Every err4b anchor
with a draft counterpart (158) lands on the page that one offset per section and region predicts
(`data/segments.tsv`, `data/anchors.tsv`): 145 on the item's first page, 13 on a continuation
page of a multi-page item; none outside its section's contents span, no order break.

| region | draft folios | offset | printed pages | anchors | standing |
|---|---|---|---|---|---|
| MPR text and exercises | pf5a 1-26 | +0 | 1-26 (MPR runs to 29) | 3 + contents | observed |
| 7.2.2 text and exercises | pf5b 2-35 | +28 | 30-63 (7.2.2 runs to 64) | 7 + contents | observed |
| 7.2.2.1 text and exercises | pf5c 1-119 | +64 | 65-183 (to 184) | 28 + contents | observed |
| 7.2.2.2 text and exercises | pf6a 1-184 | +184 | 185-368 (to 369) | 11 + contents | observed |
| MPR answers | pf5a 27-50 | +343, one anchor +344 | 370-393/394 (MPR answers run to 397) | 5 + contents | observed (27-35) / provisional |
| 7.2.2 answers | pf5b 36-53 | +362 | 398-415 | 6 | observed |
| 7.2.2.1 answers | pf5c 120-252 | +296 | 416-548 | 69 | observed |
| 7.2.2.2 answers | pf6a 185-291 | +364 | 549-655 | 29 | observed |

The carried regions tile the volume with the contents: 7.2.2's answers end on 415 and 7.2.2.1's
begin on 416 (the err4b resolution's spans had left 412-418 open); 7.2.2.2's answers end on 655
and Appendix A begins on 656. Against the printed fascicles, 4B is v4f5 +0 (MPR text), +2 (7.2.2
and 7.2.2.1 text), v4f6 +184 (7.2.2.2 text), and +188, +192, +192, +364 in the four answer regions.

**Items** (`data/items.tsv`, 2,568 rows: 92 subsection headings, 42 algorithms, 21 theorems, 31
figures, 12 tables, 1,186 exercises, 1,184 answers): 136 `observed` (an err4b row names the item at
its predicted page or extent), 2,424 `provisional` (carried by an observed segment offset, or a
bracketed range where no segment covers the item, exact page unknown: 55 rows), 8 `conjecture`
(MPR answers on draft folios 41-42, carried by one-anchor segments).

**Records** (`inventory/units/v4b/`): `_work`, `front-matter`, `preface`, `notes-on-exercises`,
`mpr`, `7.2.2`, `7.2.2.1`, `7.2.2.2`, `appendix-a` to `appendix-e`, `index`, and exercise sidecars
for the four content units (printed exercise and answer page, draft item, fascicle item and page,
standing, evidence). Every unit an err4b row names now exists, so the validator checks those rows'
unit references. Item counts stay `unknown`; `defines`/`uses` stay on the drafts.

**Where print and draft diverge, recorded.**
1. MPR grows past pf5a: pf5a has 131 exercises on folios 12-26; err4b names exercise 135 on p.27
   and answers 133, 135, 140 and 144 on 394-397, so 4B's MPR has at least 144 exercises, on pages
   27-29 and answers 394-397 that have no draft counterpart (content unknown). Sidecar rows for the
   named ones carry `draft_item = none`.
2. MPR answers need two offsets: answers 1, 18, 51 (draft 27-34) at +343; answer 100 (draft 41,
   opening 70% down the page, keyed at its line 2) on 385 = +344; answer 104 (draft 42) also on 385
   = +343. Either answer 100 reflowed one page or draft folios 41-42 were compressed; not
   established, so answers 96-105 are `conjecture` and answers after draft folio 42 carry a range.
   Answer 51 opens 85% down draft folio 34 and is keyed at line 3 on 378: admitted as a one-page
   continuation by the frozen rule's extent, recorded with a 377-378 extent.
3. Pages not established: 64 (between 7.2.2's last carried page 63 and 7.2.2.1 at 65), 184, 369;
   MPR 27-29 beyond exercise 135; front matter other than the contents start pages.
4. Exercise 5 of 7.2.2.2 was replaced in a later printing (err4b.textxt:86, new answer :201); the
   draft's exercise 5 is the first printing's. Eight err4b rows on seven pf5a-c equations cannot be
   tested (pdftotext renders those equation numbers as `()`), nor answer figure A-3.
5. Draft sidecar repairs (`data/draft-sidecar-repairs.tsv`, used here, not written back): pf5c
   answers 30, 69, 202, 238, 252 are on folios 125, 135, 175, 182, 184, not "none found"; answers
   421 (pf5c) and 193 (pf6a) still not found. err4b's answer 30 (the root-only special case of the
   tree construction) is pf5c's answer 30, so numbering agrees there too.

**Numbering identity** is tested, not assumed: page agreement for every anchor, plus content
checks of the rendered drafts at the numbers err4b names (7.2.2.1 exercises 29-30 tree/exact
cover, 172 snake-in-the-box, 398-399 kenken, 408 hidato: all match).

**Checks.** Drafts digest-checked (= registry). Folio = PDF page minus 6/5/6/8. Publisher contents
re-fetched: same digest as the err4b resolution's retrieval; appendix titles from it.
`software/validate/validate.py`: 0 problems. `tools/check20.py` recomputes 20 seeded exercise or
answer pages directly from the rendered drafts and the err4b rows (no sidecar, no segment table):
20/20 agree (`data/check20.txt`). Author's checks, not a second reader's.

**Locator-search test.** The first hardcover records for 7.2.2.1, 7.2.2.2 and MPR now come first
on unqualified queries under the site's designed shelf order (a volume before its fascicles before
drafts; `site/kfsite/load.py`), so `site/tests/find.test.mjs` failed in CI. Repaired as
site-find-printed-works did for v4f5 in #77: the ten unqualified cases expect the v4b record first
and still require the v4f5 and draft records; work-qualified, record-id and page cases unchanged;
ranking code unchanged. `node site/tests/find.test.mjs`: 30 of 30.

## Reproduce

Fetch `fasc5a/5b/5c/6a.ps.gz` into `sources/cache/`, check digests, `zcat`, `gs -sDEVICE=pdfwrite`,
`pdftotext -layout`; then from the repository root `tools/align.py`, `tools/build_units.py`,
`tools/check20.py`.
