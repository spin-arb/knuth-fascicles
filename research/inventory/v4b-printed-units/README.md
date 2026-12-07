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
