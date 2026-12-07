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
