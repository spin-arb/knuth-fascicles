# fascicle-inventory--v4a-printed-units: printed Volume 4A aligned to the pf0b-pf4b drafts

**Question.** Align the printed sections of Volume 4A (2011: Chapter 7's opening, 7.1.1-7.1.4,
7.2, 7.2.1, 7.2.1.1-7.2.1.7, their answers, and the front and back matter) to the inventoried
pre-fascicle unit records pf0b, pf0c, pf1a, pf1b, pf2a, pf2b, pf3a, pf3b, pf4a and pf4b, by
piecewise draft-to-print offsets tested against every err4a and all4a-pre row that names a
numbered item, and write printed `inventory/units/v4a/` records with provenance, standing and
evidence, recording where print and draft diverge and which locators are provisional
(campaign lead 2, docs/campaigns/2026-12-07.md; the last printed row at 0%). Models:
v4b-printed-units (same segment method), v4f1-v4f4 printed-units. Not in scope: redoing the
err4a/all4a-pre resolutions, inventorying pf0a (Section 7's draft has no unit record), or
deepening the draft records.

**Frozen rule and budget (set 2026-12-07T21:25Z, before any errata anchor was compared with a draft).**

- Sources: the integrated rows of `inventory/errata/err4a.textxt/` and
  `inventory/errata/all4a-pre.ps.gz/` (page key, named item, and the row's own standing, which is
  carried: answer rows' section assignment is mostly `provisional` there); the publisher's free
  Volume 4A sample `9780201038040_v4A_pages_i-16.pdf` (pinned in
  `research/errata/err4a/data/sources.tsv`, digest re-checked) for the contents start pages and
  for printed pages 1-16 of Chapter 7; the free drafts `fasc0a`-`fasc4b.ps.gz`
  (digest-checked against `sources/registry.tsv`, rendered with Ghostscript and
  `pdftotext -layout`); the pf0b-pf4b unit records and sidecars; the integrated v4f0-v4f4 printed
  records for comparison only. No copy of Volume 4A beyond the sample is read; none is free.
- Why piecewise, and expected drift: 4A (2011) is a reset hardcover of drafts dated 2004-2008
  and fascicles printed 2005-2009, with material added between them, so offsets are expected to
  drift inside a section. For each (section, region = text+exercises | answers), every row naming a
  numbered item (exercise, answer, algorithm or a step of it, theorem, figure, table, equation)
  with a draft counterpart gives an anchor offset = printed page - draft page (an interval when
  the draft item spans pages). Anchors are ordered by draft page. A **segment** is a maximal run of
  consecutive anchors whose offset intervals share a common value. A segment offset is
  `observed` only with >= 2 anchors; a one-anchor segment is `provisional`.
- Items (subsection headings, algorithms, theorems, figures, tables, exercises, answers) are
  placed exactly as in v4b: named by a row at the predicted page -> `observed`; between two
  anchors of one observed segment -> the offset, `provisional`; between segments of different
  offsets or outside every segment -> the bracketed page **range**, `provisional`, exact page
  `unknown`. An anchor outside its section's printed span, or whose item the draft lacks, is
  recorded (`divergence` / `no-draft-item`), never adjusted. Exercise-number identity between
  draft and print is an inference tested by offset monotonicity (`order-break` when an anchor's
  printed page falls below the preceding anchor's while its draft page rises).
- Section spans: text spans from the contents start pages (observed). Answer spans: the contents
  give only "Answers 514" and "Appendix A 818"; a per-section answer span is the range its
  segments carry, bracketed by the neighbouring sections' anchors, `provisional`.
- Section 7 (pp.1-46): pf0a has no unit record, so no item-level alignment; the sample's pages
  1-16 are compared with pf0a's rendered folios by their opening words to record which draft
  folio each printed page starts in (`observed` page correspondence), and the unit records span
  and errata counts only.
- Records: `_work`, `front-matter`, `preface`, `notes-on-exercises`, `7`, `7.1.1`-`7.1.4`,
  `7.2`, `7.2.1`, `7.2.1.1`-`7.2.1.7`, `appendix-a`-`appendix-d`, `index`, with exercise sidecars
  for the draft-aligned sections; item counts `unknown` unless the sources fix them; every aligned
  item carries `draft_item`, and the fascicle item and page where the v4f1-v4f4 sidecars hold one.
- Checks before integration: `software/validate/validate.py` 0 problems; 20 seeded alignment rows
  recomputed independently from the rendered drafts and the errata rows; result recorded here.
- Budget: this session, lease to 2026-12-08T03:15Z (about 3 hours of work); no paid or non-free
  source.
