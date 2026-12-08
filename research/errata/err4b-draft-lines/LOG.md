# Investigation log: errata-resolution--err4b-draft-lines

Append-only. Acquired 2026-12-08 01:48Z (session 0e68f0784756), paths
`research/errata/err4b-draft-lines/` and `inventory/errata/err4b.textxt/`, mechanism
`errata:err4b.textxt:page-line`. Peer in preference swarm run 20261208T002616Z-793c27
(preference: resolve the remaining errata against freely available drafts). Draws on
research/errata/err4b-resolution and research/inventory/v4b-printed-units at f95f7b82d.

## Why this range

errata-resolution--err4b-resolution left one recorded obstruction: 66 err4b rows are located only
by a printed Volume 4B page and line (`err4b-resolution/data/hardcover-check.tsv`), and without a
copy of 4B the line could not be tied to a numbered item or checked. Since then
fascicle-inventory--v4b-printed-units measured one draft-to-print offset per section and region
(`v4b-printed-units/data/segments.tsv`): 4B keeps each draft section's page breaks. So a 4B
page now maps to one page of the free pf5a/pf5b/pf5c/pf6a drafts, where the line can be read.

## Frozen before reading (2026-12-08 01:55Z)

**Range.** The 66 rows of `err4b-resolution/data/hardcover-check.tsv` on origin/master f95f7b82d.
No other err4b row is in range.

**Sources.** The vendored `sources/knuth/errata/err4b.textxt` (digest checked against the
registry); the pinned drafts `fasc5a.ps.gz`, `fasc5b.ps.gz`, `fasc5c.ps.gz`, `fasc6a.ps.gz`
fetched into `sources/cache/` (all four digests equal the registry at retrieval). Conversion
outside the repository: zcat, `err4f7-resolution/tools/fix_glyph_names.py`, Ghostscript
pdfwrite, `pdftotext -layout`; page images (pdftoppm) where the text layer drops symbols.
Folio = PDF page minus 6 (5a), 5 (5b), 6 (5c), 8 (6a), as in v4b-printed-units/tools/align.py.
Nothing derived from the drafts is committed beyond short located readings in our own words.

**Map.** 4B page to draft folio by the segment of `segments.tsv` whose printed span holds the page
(MPR text +0, 7.2.2 text +28, 7.2.2.1 text +64, 7.2.2.2 text +184; answers MPR +343 (+344 on
folios 30-35, 41), 7.2.2 +362, 7.2.2.1 +296, 7.2.2.2 +364); text pages past the last anchor
(60-64, 179-184, 365-369) use the region offset with one page of slack. Front matter (ix-xv),
Appendices B-E (656-673) and the index (674-714) have no draft counterpart unless the draft is
checked and found to print one.

**Rule.** For each row read the TeX entry and the mapped draft folio (and one folio either side
for drift). Verdict `confirmed` if a reading that the entry replaces, amends or attaches to (a
phrase, formula fragment, number, name, reference) is on the mapped folio within 3 lines of the
stated line (counting text lines from the top or bottom, discounting the running head and the
draft's footer date); `page` if found on the mapped folio but more than 3 lines away or the head
gives no line; `drift` if only on an adjacent folio; `absent` if not found; `no-draft` if the page
has no draft counterpart. Where a confirmed or page reading lies inside a numbered exercise or
answer (the nearest preceding item number on the draft page or its predecessor, counted through
the draft's numbering, which v4b-printed-units shows equal to 4B's in these sections), the row's
`item` becomes that item (`ex-N` or `ans-N`), keeping the page-line in a verdict column; a text
line outside any numbered item keeps its page-line item. Standing: rows with `confirmed` or `page`
keep or become `observed` (unit and item seen in a page-faithful draft); `drift`, `absent` and
`no-draft` leave the row unchanged. Unit, kind, nature, concepts and summary are re-read and
corrected only if the draft shows them wrong (each correction counted). Before integration an
independent re-check (tool) re-reads every verdict's quoted cue on the stated folio.

**Budget.** This session, within the 6-hour lease; at most two page-image looks per row.

## Reading (2026-12-08 02:00Z-02:40Z)

Drafts fetched; all four digests equal the registry. Ghostscript was installed in the container
(not previously present). Reading with `tools/workbench.py` and a cue search over the mapped folio
and one either side. Two counting repairs during reading: margin-only index lines were first
counted as text lines (fixed: a line whose first 86 columns are blank is not a text line), and the
answer-number scan first required the number within 3 columns of the margin and missed indented
answer heads (widened to 8; :112's scan then hit a continuation line beginning "24." and was set by
hand to answer 66, which the sidecar extent 409-410 confirms). One page image (:199, pf5c folio
251). Verdicts: 43 confirmed, 3 page, 4 absent, 16 no-draft.

## Checks (2026-12-08 02:45Z)

`tools/check.py`: 66/66 (one first failure, :199, whose cue is a figure label the text layer
places mid-page; its line is now recorded as read on the image). `software/validate/validate.py`:
0 problems. The check re-reads every head's page and location from the TeX, so the stop test's
20-row re-read is exceeded (66 of 66); kind is not changed by this investigation. Author check
only; no second reader.

## Accounting

66 rows in range, 66 verdicts. 22 field changes in the inventory (21 items, 1 standing), no
unit, kind, nature, concept or summary changes (none found wrong). Budget: one session, well within
the lease.
