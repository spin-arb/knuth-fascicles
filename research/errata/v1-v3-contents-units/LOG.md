# errata-resolution--v1-v3-contents-units: log

## 2026-12-08 02:45Z, frozen before any row is changed

**Question.** Do the printed contents pages of Volume 1 (3rd ed.), Volume 2 (3rd ed.) and
Volume 3 (2nd ed.), freely served as catalogue-enrichment scans by the GBV document server (TU
Ilmenau copies), settle the section unit of the err1/err2/err3 rows that the first resolutions left
`provisional` or `unknown` for want of section page spans?

**Sources.** `sources/registry.tsv` rows `v1-contents-scan`, `v2-contents-scan`, `v3-contents-scan`
(URL, bytes, SHA-256, retrieval date). Each is a 3-page ABBYY-OCR PDF: title page and the two
contents pages. Every start page in `data/contents-v<n>.tsv` was read from the OCR text layer and
checked by eye against a rendering of the page image (two OCR misreads corrected: v1 "Ill" = 111,
v2 "l" = 1). Only section numbers, our short titles and start pages are recorded: facts, no text.

**Assumption, tested not assumed.** Knuth keeps the pagination of an edition fixed across
printings, so the scanned printing's start pages hold for the printing the errata files address.
Test (T1): every row already `observed` on independent evidence (Appendix C anchor, named item,
paired entry) must fall in the span the contents give its unit. Any disagreement is recorded and
stops the upgrade of that volume until explained.

**Spans.** A listed entry's span runs from its start page to the page before the next listed entry
in contents order (so a section with subsections owns only its introduction). Answers run from the
"Answers to Exercises" page to the page before Appendix A; appendices and index likewise; the last
listed entry runs to the end of the book.

**Location rule.**
- R1 (interior): the row's page lies in exactly one span and is not that span's start page, or is a
  start page shared with no other span's end (the previous entry ends strictly before it). Unit =
  that entry; standing `observed`, basis `contents`.
- R2 (boundary): the page is the start page of entry E and the previous entry P has text before
  it (start(P) < page). The page is shared. If the row's existing unit is P or E, keep it; if the
  head names an exercise or its answer, P (exercises close a section; this is the all4a-pre rule)
  only if the existing basis agrees; otherwise keep the existing unit. Standing stays
  `provisional`, basis `contents-boundary`. Sections where start(P) = start(E) (a heading with no
  intro text, e.g. v1 1.2.11 and 1.2.11.1 on p.107) are not shared: deepest entry, R1.
- R3 (answers, front matter, appendices): a page in the Answers span gets unit `v<n>:answers`
  (Volume 1 already has it; Volumes 2 and 3 get the record) unless the existing row already names
  a section answer it observed; the contents cannot place an answer in its section, so a row
  whose standing rested only on the answer zone stays `provisional`. Pages in roman numerals are
  untouched.
- Items are not changed except where a page-only item prefix moves with the unit
  (`v3:p296:l12` is a page item and stays as written; item ids that embed a unit are rewritten to
  the new unit only if the item is a named exercise/answer of that unit).
- Every change is listed in `data/changes.tsv` (row, old unit/standing, new unit/standing,
  rule). Nothing else in a row changes.

**Check before integration.** T1 above; an independent second derivation of each row's unit from
the contents tables by a separate script (`tools/check.py`) agreeing with `data/changes.tsv` on
every row; validator 0 new problems.

**Budget.** One session; no further sources. If T1 fails for a volume, that volume's rows are
left as they were and the failure is the finding.
