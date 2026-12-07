# fascicle-inventory--v4f5-printed-units: printed Fascicle 5 aligned to the pf5a-c drafts

**Question.** Align the printed sections of Volume 4 Fascicle 5 (2019: Mathematical Preliminaries
Redux, 7.2.2 Backtrack programming, 7.2.2.1 Dancing links) to the inventoried pf5a/pf5b/pf5c unit
records, and write printed `inventory/units/v4f5/` records with provenance, standing and evidence
(campaign lead 2, docs/campaigns/2026-12-07.md). Divergences are recorded, never guessed.

**Frozen rule and budget (set 2026-12-07T09:15Z, before reading any range).**

- Sources: the vendored `sources/knuth/errata/err4f5.textxt` (via the integrated
  `inventory/errata/err4f5.textxt/` rows and their head page keys), the free alpha-test drafts
  `fasc5a/5b/5c.ps.gz` (digest-checked against `sources/registry.tsv`, rendered with Ghostscript
  and `pdftotext -layout`), and the existing pf5a-c unit and exercise records. The printed fascicle
  itself is not freely available and is not read.
- Page map: one zone per draft region (text+exercises, answers) of each draft; a zone's offset is
  the constant print-minus-draft difference measured by err4f5 anchors. An offset is `observed`
  only if at least two errata entries in the zone name a numbered item (exercise, answer,
  algorithm step, table) whose same-numbered draft counterpart sits exactly at printed page minus
  offset, *and* I re-find at least one of them in the rendered draft myself; otherwise
  `provisional`. Zone boundaries derived by adding the offset to the draft's own boundaries are
  `provisional` (tiling inference), and any printed page not covered by a zone is `unknown`.
- Items: every draft item in the pf5a-c records (subsection headings, algorithms, theorems,
  figures, tables, exercises) gets one alignment row: printed page = draft page + zone offset.
  Standing `observed` only where an err4f5 entry names the same item at exactly the predicted
  printed page (or, for an item spanning pages, within its span); `provisional` where the zone
  offset is observed but the item is not named; a named item whose page disagrees is a
  `divergence` row with both values, never adjusted. Exercise numbering identical to the draft is
  an inference, tested by the agreement rate of all errata-named exercise and answer numbers.
- Unit records: one per unit id the err4f5 rows already use (front-matter, preface, mpr, 7.2.2,
  7.2.2.1, index) plus `_work.toml`; item lists carry printed pages with the row's standing;
  exercise sidecars likewise. Item counts that the drafts cannot fix for print are `unknown`.
- Check before integration: `software/validate/validate.py` 0 new problems; an independent
  recomputation of 20 seeded alignment rows directly from the rendered draft text agrees; anchor
  re-reads recorded in LOG.md.
- Budget: one session, at most about 3 hours of lease; no paid or non-free source.

## Result (2026-12-07)

**Page map** (`data/page-zones.tsv`). Six draft zones, each shifted by its measured offset, tile the
printed fascicle without overlap: MPR text and exercises 1-26 (pf5a, +0), 7.2.2 28-61 (pf5b folios
2-35, +26), 7.2.2.1 63-181 (pf5c, +62), answers MPR 182-205 (+155), 7.2.2 206-223 (+170), 7.2.2.1
224-359 (+104); index from 361. All six offsets are `observed`: every zone has between 6 and 70
errata anchors on a numbered item at exactly the predicted page.

**Errata anchors** (`data/errata-anchors.tsv`, every err4f5 row naming an item): 135 exact, 17
within the named item's span (a change on the second page of a multi-page answer or algorithm), 15
with no draft item to compare (8 equations, whose numbers pdftotext renders as `()`; 2 answer
figures A-5; MPR exercises 135-136 and answers 133, 135, 136, which the draft lacks), and **1
divergence**: err4f5.textxt:213 adds two pictures for answer 416 on p.359, ten pages past answer
416's predicted span 345-346 (the head names the exercise, not where the pictures sit; recorded,
not adjusted).

**Item alignment** (`data/item-alignment.tsv`, 1,391 rows: 41 subsection headings, 20 algorithms,
5 theorems, 8 figures, 5 tables, 660 exercises, 652 answers). 126 rows `observed` (an erratum names
the item at the predicted page), 1,264 `provisional` (observed zone offset carries the draft page),
1 `divergence`.

**Records** (`inventory/units/v4f5/`): `_work`, `front-matter`, `preface`, `mpr`, `7.2.2`, `7.2.2.1`,
`index`, and exercise sidecars for the three content units (each row: printed page, answer page,
draft item, standing, evidence). Item counts stay `unknown`: the drafts fix numbering only where
errata confirm it. `defines`/`uses` are not restated from the drafts (they stay on pf5a-c).

**Divergences between draft and print, recorded.**
1. Printed MPR runs to p.27, one page beyond pf5a's last folio 26: the errata add exercises 135 and
   136 there as new, and name line 4 of answer 133 on p.205, while pf5a has 131 exercises. So the
   first printing had 133 or 134 MPR exercises; exercises 132-134 have no draft counterpart and
   their content is unknown.
2. pf5b folio 1 is an MPR stub page (pf5b's own unit record gives 7.2.2 as pages 1-27); 7.2.2
   opens on draft folio 2, printed p.28, a left-hand page as the draft's note says it must.
3. Printed p.62 (between 7.2.2's exercises ending p.61 and 7.2.2.1 opening on p.63) is not
   established. Printed p.360 carries an answer added after printing (err4f5.textxt:214); the
   index begins p.361 and p.384 holds the later-added Breaking News section.

**Checks.** Vendored errata untouched (the rows were read, not the TeX). Drafts digest-checked
(`sha256sum` equals the registry for fasc5a/5b/5c). Folio = PDF page minus 6/5/6, re-checked on
running heads. `software/validate/validate.py`: 0 problems. Independent recomputation of 20 seeded
alignment rows (seed 20261207) from the rendered text, not the sidecars (`tools/check20.py`):
20/20 agree (a first run gave 17/20 because the check's own regex missed the `x` marker on
recommended exercises; fixed in the check, no data changed). Old-wording anchors re-found myself in
four zones; in the two answer zones every errata-named answer was re-read at its folio (21 of 22;
answer 101's head is not matched by the regex). Author's checks, not a second reader's.

## Reproduce

Fetch `fasc5a/5b/5c.ps.gz` into `sources/cache/`, check digests, `zcat`, `gs -sDEVICE=pdfwrite`,
`pdftotext -layout` to `sources/cache/fasc5{a,b,c}.txt`; then `tools/align.py`,
`tools/build_units.py`, `tools/check20.py`.
