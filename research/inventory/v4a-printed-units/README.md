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

## Result (2026-12-07)

**Volume 4A keeps each draft section's text page breaks and resets only its start.** All 559
err4a and all4a-pre rows were read for anchors: 321 name a numbered item; 308 have a draft
counterpart, and every one of them lies inside its section's span and in draft order (no
`divergence`, no `order-break`; `data/anchors.tsv`). In the text, one offset per section carries
every anchor (114, with the 11 contents starts):

| section | draft | text offset | 4A text pages | answer offsets | 4A answers (provisional) |
|---|---|---|---|---|---|
| 7.1.1 | pf0b 1-50 | +46 | 47-96 | +483 / +484 alternating | 534-561 |
| 7.1.2 | pf0c 0-37 | +96 | 96-133 | +523 / +524 | 561-581 |
| 7.1.3 | pf1a 1-70 | +132 | 133-202 | +511 / +512 (one +510) | 582-621 |
| 7.1.4 | pf1b 0-78 | +202 | 202-280 | +542 / +543 | 621-678 |
| 7.2.1.1 | pf2a 1-39 | +280 | 281-319 | +638 / +639 | 678-702 |
| 7.2.1.2 | pf2b 1-37 | +318 | 319-355 | +665 | 703-722 |
| 7.2.1.3 | pf3a 1-35 | +354 | 355-389 | +688 | 724-746 |
| 7.2.1.4 | pf3b 0-25 | +390 | 390-415 | +696 | 747-761 |
| 7.2.1.5 | pf3b 25-50 | +390 | 415-440 | +696 | 761-780 |
| 7.2.1.6 | pf4a 0-45 | +440 (one anchor +441) | 440-485 | +735 | 781-810 |
| 7.2.1.7 | pf4b 0-27 | +486 | 486-513 | +783 | 811-816 |

The carried text regions tile the contents: each section ends on the page the next begins (7.2.1.7
ends on 513, Answers begin on 514). 7.2.1.4 and 7.2.1.5 share pf3b's single offset. Against the
printed fascicle records the text is v4f1 +132, v4f2 +280, v4f3 +354, v4f4 +438 throughout.

**Answers.** The 194 answer anchors, 167 of them on rows whose section the errata resolutions
had placed only `provisional`ly by numbering restarts, all fall in draft order on one or two
offsets per section; that page agreement corroborates those section assignments (finding, not
written back). In 7.1.1-7.2.1.1 the answer offset alternates by one page (36 observed answer
segments): 4A's answer page breaks drift within a line or two of the drafts'. Where a draft folio
holds anchors of both offsets, the printed break moved inside that folio, and its unnamed items
carry the two-page range (49 items).

**Section 7.** The publisher's sample pages 2-16 begin and end on the same lines as pf0a folios
2-16 (`data/section7-pages.tsv`, opening words matched after normalisation; nothing transcribed):
offset 0, page for page, as v4f0's zone offset predicted. pf0a has no unit record, so `v4a:7`
records the span (1-46) and answers (514-534, provisional) only.

**Items** (`data/items.tsv`, 3,057 rows: 149 subsection headings, 84 algorithms, 60 theorems, 60
figures, 25 tables, 1,346 exercises, 1,333 answers): 245 `observed` (a row names the item at that
page), 2,800 `provisional` (segment offset, or a bracketed range where no segment or two segments
cover the folio: 378 rows), 12 `conjecture` (one-anchor answer segments).

**Records** (`inventory/units/v4a/`, 25 files): `_work`, front matter, preface, notes on the
exercises, `7`, `7.1.1`-`7.1.4`, `7.2`, `7.2.1`, `7.2.1.1`-`7.2.1.7` (each with an exercise sidecar
carrying the draft item, the fascicle item and page, standing and evidence), appendices A-D,
index. Counts stay `unknown`; `defines`/`uses` stay on the drafts.

**Where print and draft diverge, recorded.**
1. Print-only items: 7.1.3 exercise 219 (p.202) and answers 218-219 (pf1a has 217); 7.2.1.3
   exercise 111 (p.389; pf3a has 110); 7.2.1.4 answer 73 (pf3b has 72); 7.2.1.5 Algorithm P,
   inserted on p.428 in 2023 (err4a.textxt:39). Sidecar rows carry `draft_item = none`.
2. Names that changed: 4A's Algorithm I of 7.1.1 (step I4 on p.70) is pf0b's Subroutine I of
   Algorithm H (step I4 on folio 24, +46); 4A's Algorithm W of 7.2.1.1 (step W1 on p.291) is an
   unlettered procedure on pf2a folio 11 (+280), absent from the pf2a record. Both are anchored by
   the step label in the rendered draft (identity inferred).
3. Figures are numbered chapter-wide and were renumbered (4A's 7.2.1.6 figures 61-62 against
   pf4a's 36-42), so printed figure numbers are not assigned; the six figure rows are recorded
   `fig-not-identity`.
4. 7.2.1.6: all4a-pre.ps.gz:204 (p.457 line 9, a sentence about (33)) gives +441 between +440
   anchors; not resolved, so items on draft folios 10-23 carry ranges. Equation 74 of 7.1.1 is not
   matched in the rendered draft.

**Checks.** Drafts and the publisher sample digest-checked. `software/validate/validate.py`: 0
problems. Site build, `zensical --strict`, `--post`, `check_site`, `exposure` and
`find.test.mjs` (30/30) pass locally. `tools/check20.py` recomputes 20 seeded exercise or answer
pages from the rendered drafts and the errata rows (no sidecar, no segment table). First run
16/20: two answers on folios split between two offsets had been given one page; the rule's
placement was too confident there, so split folios now carry both pages (align.py). Second run,
check unchanged: 18/20 (`data/check20.txt`). The two remaining: 7.2.1.7 exercise 10 (the check
has no exercise anchor in 7.2.1.7, only the contents start; the record's 512 is +486) and 7.1.1
answer 51 on folio 60 (the check's nearest-anchor tie picks folio 59's +484, but folio 59 is a
split folio; the record's 543 is the +483 of the four-anchor segment covering 59-65). Author's
checks, not a second reader's.

## Reproduce

Fetch `fasc0a`-`fasc4b.ps.gz` into `sources/cache/`, check digests, `zcat`, `gs -sDEVICE=pdfwrite`,
`pdftotext -layout`; fetch the publisher sample, `pdftotext -layout` to `v4A_i-16.txt`; then from
the repository root `tools/align.py`, `tools/section7_pages.py`, `tools/build_units.py`,
`tools/check20.py`.
