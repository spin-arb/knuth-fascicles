# reproduce-and-verify--pf5-pf6-concept-locators-second-reader

**Question.** Do the 20 sampled printed locators of fascicle-inventory--printed-pf5-pf6-concept-locators
(`research/inventory/printed-pf5-pf6-concept-locators/data/second-reader-sample.tsv`, seed 20261208,
read at master `7f71387ec0`) hold when a different participant re-reads them? This is the stop test's
second reading for mechanism `concept-locators:pf5-pf6-printed` of idea claim
`printed-concept-locators-remaining` ("a second participant re-reads 20 random locators and agrees in
at least 18"), mechanism `verify:second-reader:fascicle-inventory--printed-pf5-pf6-concept-locators`.

The sample covers 8 v4f5 locators (5 MPR at offset +0, 1 7.2.2 at +26, 2 7.2.2.1 at +62), 6 v4f6
(2 items, 4 sections, identity pf6a = v4f6) and 6 v4b (4 MPR at +0, 1 7.2.2.1 at +64, 1 7.2.2.2 at
+184; resolution-refutation is sampled twice, once per target). The author derived every locator
mechanically (`locate.py`) from the records' draft `at` pages and the observed offsets of
`v4f5-printed-units/page-zones.tsv`, `v4b-printed-units/segments.tsv` and `anchors-v4f6.tsv`. This
reading reuses none of those tools or tables: it reads the draft text and re-derives each row's
offset locally from the printed errata's own old-text quotations.

## Frozen rule and budget (set 2026-12-08, before any draft was fetched or page read)

**Sources.** `fasc5a.ps.gz`, `fasc5b.ps.gz`, `fasc5c.ps.gz`, `fasc6a.ps.gz` from their registry URLs;
each SHA-256 must equal its registry pin; rendered with ghostscript and `pdftotext -layout` as a
reading aid, not committed. A rendered page's draft page number is its folio, the integer at the
start or end of its first non-blank line; a page without one takes the folio between its two located
neighbours when they differ by exactly 2 (the gap rule found necessary in the pf7a reading, adopted
in advance here). Errata: `sources/knuth/errata/err4f5.textxt`, `err4f6.textxt`, `err4b.textxt`
(vendored, registry pins). The printed Fascicles 5 and 6 and Volume 4B are not freely available and
are not read; nothing here raises a standing.

**Matching.** Case-insensitive on a letters-only form (ligatures expanded). Because the pf7a
reading found renderings that drop lowercase "c" and fi/fl/ff, a term also matches on the
skeleton with those removed from both sides (fixed in advance, not an amendment). Terms are fixed in
`data/terms.tsv` before reading: item headings for item rows, subject words from the record's label
and aliases for section rows.

**Tests per sampled row** (concept, printed locator, mapping draft page d -> printed page P):

- **A (draft reading).** item row: the heading occurs on the draft page that the draft unit record
  (`inventory/units/pf6a/7.2.2.2.toml`) gives for the aligned draft item; that page, carried by the
  row's offset, equals the printed unit's page for the item (`inventory/units/v4f6/7.2.2.2.toml`),
  which must be among the listed printed pages. section row: at least one listed draft page carries a
  term. Listed pages without a term are page-level misses (an observation, not a disagreement); each
  is read by eye once and its reason recorded.
- **B (local offset).** The row's offset is P - d (constant across the row's mapping, else B
  fails). Every key `\bugonpage`/`\improvepage`/`\amendpage T.Q` of the target's errata (4f5, 4f6 or
  4b) with Q in [min P - 1, max P + 1] and an explicit old text (`old \becomes new`): the old text,
  TeX stripped to its longest run of plain words (>= 2 words or >= 8 characters, otherwise
  uninformative), is searched on draft pages Q - offset - 1, Q - offset, Q - offset + 1. Found on
  Q - offset: agrees. Found only on a neighbour: contradicts the offset there. Found on none:
  uninformative (text changed between the alpha draft and the printing).
- **C (record integrity).** The concept file on master lists the printed locator in the same list
  (`defined_in`/`occurs_in`) as the draft locator it mirrors.

**Row verdict.** *agrees* if A passes, B has no contradiction and C passes; otherwise *disagrees*,
naming the failing test. No informative B key: verdict on A and C, marked "offset not locally tested".

**Stop test.** Met if at least 18 of 20 agree. A disagreement is examined once by eye and reported
with both readings. No record is changed (a reading of the draft is not a reading of the printed
page). A negative control measures how often each row's terms occur on the draft's other text pages.

**Budget.** This session, lease to 2026-12-08T12:01Z; one fetch per draft; no paid source.

## Result (2026-12-08)

**The stop test is met: 20 of 20 sampled locators agree** (`data/verdicts.tsv`; 127 per-assertion
rows in `data/results.tsv`). No amendment to the frozen rule was needed. All four draft digests equal
their registry pins (fasc5a `81293c62...`, fasc5b `0e8695be...`, fasc5c `1d0cb9e9...`, fasc6a
`a2004921...`). Folios located by the frozen rule (`data/folios.tsv`): pf5a pp.2-55, pf5b pp.2-58,
pf5c pp.1-270, pf6a 308 of pp.1-310, each at one constant form-feed shift (5, 4, 5, 7).

- **A, draft reading.** Both item locators: "Algorithm I" stands on draft p.61 and "Lemma L" on draft
  p.82, the pages the pf6a unit gives for the aligned draft items, equal to the printed v4f6 item
  pages and among the listed pages. All 18 section locators: the subject occurs on at least one listed
  draft page. 3 of 50 listed section pages lack the frozen terms; each was read by eye and carries the
  subject in other words: pf5c p.13 classifies the Sudoku items "as secondary, leaving only pij as
  primary"; pf5a p.11 uses the union bound Pr(A ∪ B) ≤ Pr(A) + Pr(B) without naming it; pf5b p.32 is
  exercise 70 (random self-avoiding paths "as in Algorithm E", whose expected product is the number of
  paths), the estimator under another name. None is a misplaced locator.
- **B, local offset.** 45 distinct errata keys (err4f5, err4f6, err4b) fall within one printed page of
  a sampled span, giving 53 row-key comparisons: 32 find the old text on the draft page that the row's
  offset predicts, **0 only on a neighbouring page**, 21 are uninformative. Every distinct offset in
  the sample is confirmed locally by at least one row: v4f5 MPR +0 (err4f5 at 4f5.4, 4f5.24), v4f5
  7.2.2 +26 (4f5.48, 4f5.51), v4f5 7.2.2.1 +62 (4f5.78 to 4f5.102), v4b MPR +0 (4b.21), v4b 7.2.2.1
  +64 (4b.88 to 4b.111), v4b 7.2.2.2 +184 (4b.214, 4b.215), v4f6 identity (4f6.51). Ten rows have no
  informative key within one page (the two items, five MPR rows on +0, sat-restarts and both
  resolution-refutation rows); their offset rests on the confirmation of the same offset elsewhere in
  the sample and on the author's observed zone tables. Some agreeing old texts are short ("random bit",
  "solutions", "Exercises"), so B checks against drift, not the exact line.
- **C, record integrity.** In all 20 records the printed locator stands in the same list as the draft
  locator it mirrors (all in `defined_in`).
- **Control** (`data/control.tsv`). Most terms occur on 2-10% of the draft's unlisted pages; loose
  ones are pentomino 20%, fair 23%, primary/secondary items 38%, polyomino ("omino") 36% and Pólya's
  urn ("urn", which also matches "return", "turn") 38%. For those rows the listed pages were read by
  eye: pf5c pp.15-18, 42 name polyominoes, pentominoes, tetrominoes; pp.16, 17, 46 name pentominoes;
  pp.6-8, 24 name primary and secondary items; pf5a p.6 introduces "Pólya's famous urn model" and
  p.19 carries exercises on it; p.7 defines "fair with respect to the sequence".

**Standing.** Unchanged. The printed volumes are not read here; the reading confirms the draft pages
and the offsets at them, which is what the provisional standings already claim.

**Not done.** The other 205 locators of the 225 were outside the sample and are not re-read here.
