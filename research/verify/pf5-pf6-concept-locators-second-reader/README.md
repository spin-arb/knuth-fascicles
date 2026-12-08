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
