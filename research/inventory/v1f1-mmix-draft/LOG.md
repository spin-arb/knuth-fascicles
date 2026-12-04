# v1f1-mmix-draft: investigation log (append-only)

Claim: `fascicle-inventory--v1f1-mmix-draft` (mechanism `units:v1f1`, path `inventory/units/v1f1/`),
acquired 2026-12-04T03:23Z by claude-code. Draws on `research/inventory/initial-research-surface@38a0e26`.

## Frozen rule (2026-12-04T03:30Z, before reading the range)

- **Range:** Volume 1 Fascicle 1 (MMIX), every numbered section the pinned draft contains
  (expected 1.3.1´-1.3.3´ and 1.4´-1.4.3´; the actual list is whatever the draft's own contents
  page and section heads show), plus a work-level record.
- **Sources allowed:** `fasc1.ps.gz` (pinned in `sources/registry.tsv`, sha256 7df3c023...,
  "zeroth printing (revision 15), 15 February 2004"), fetched into the gitignored cache and
  digest-checked; the vendored `sources/knuth/errata/err1f1.textxt` (heads only: work, page,
  line, date) as an independent page-map check against the 2005 printing; Knuth's programs page
  as already pinned. Nothing else.
- **Completeness rule:** every section the draft contains gets a unit record; every named
  algorithm, MMIX program, table, figure, theorem/lemma and exercise (number, rating, page,
  answer page) the draft prints is listed; every page or count not established for the 2005
  printing is recorded with the draft's pages and the edition named, never presented as the
  2005 pagination; anything unreadable is `unknown`.
- **Edition decision (delegated schema matter, decided here):** records use work id `v1f1`
  with `editions = ["v1f1 zeroth printing (revision 15), 15 Feb 2004 draft"]`; pages are the
  draft's printed pages. Whether those pages agree with the 2005 printing is tested against the
  errata heads, and the result is stated in each record's notes, not assumed.
- **Accuracy check before integration:** at least 10 sampled assertions re-read against the
  rendered page images (a second rendering path: pypdfium2 bitmaps vs. pdftotext text), agreement
  recorded in the delta.
- **Budget:** one session, about 3 hours of wall time; no new sources fetched beyond the pin.
- **Copyright:** records hold locators, Knuth's names and labels, and our own short summaries;
  no transcription of text, exercises, answers or program listings.

## Attempts

### Attempt 1 (2026-12-04): pdftotext and gs txtwrite on the rendered PDF
Both lose the letter c (and the fl ligature, ff, fi, ffi) because the draft's dvips Type 3 bitmap
fonts carry no usable encoding; titles come out as "Desription". Not usable for names.

### Attempt 2: pdfium text with glyph repairs (tools/pagetext.py)
pdfium reports c and fl both as U+000D. First tried glyph height / font size (font size not
reported for these fonts: every c became fl); then height against the median height of nearby
x-height letters (threshold 1.25): contents page, heads and body read correctly. Residual: an
italic math c beside digits can still come out as fl; affects formulas only, never a recorded name.

### Attempt 3: bold heads from the PostScript font switches (tools/psfonts.py)
dvips writes `Fx(` switches and declares every font by TFM name. Runs in cmbx/cmbxti/cmssbx give
Knuth's heads. PS sheets do not align with PDF pages (figure inserts are separate sheets, labelled
1), so heads are placed on the printed page whose text has a line starting with the head.

### Build (tools/build_v1f1.py, tools/records_v1f1.py, data/items.json)
- Sections from the contents page (p.1) and section heads; 1.3.3´ found only in the text (p.51).
- Exercises: 138 heads, numbers contiguous in every section; the bold exercise-number runs of the
  PostScript give the same per-section maxima (1.3.1´ 58, 1.3.2´ 35, 1.4.1´ 16, 1.4.2´ 7, 1.4.3´ 22).
- Answers: monotone matching of answer heads within each "SECTION" block; 132 of 138 located.
- Curated items (data/items.json): every algorithm, program, figure, table and subsection head
  with the printed page it was read on; wording of notes checked against the page text.
- Errata page-map test against err1f1.textxt heads (data/errata-pagecheck.tsv): 38 testable heads,
  38 agree (2 on an answer continuing from the previous page); 72 untestable by locator kind.

### Accuracy check (frozen rule: >= 10 assertions, second rendering path)
Rendered page images (pypdfium2 bitmaps) compared with the records: contents page (9 section
start pages, and 1.3.3´ absent: 10), p.24 (Summary head, Exercises start, exercises 1-9 ratings and
the recommended mark on 6: 12), p.32 (Algorithm P with steps P1-P11 and Program P on p.32: 2),
p.73 (1.4.2´ exercises 5-7 ratings and the mark on 7, 1.4.3´ starts on p.73: 5), p.97 (no answer
45: 1). 30 of 30 agree.

### Outcome
Integrated unit records for all 8 sections plus _work.toml and 5 exercise sidecars in
inventory/units/v1f1/. Budget used: about 1.5 hours.
