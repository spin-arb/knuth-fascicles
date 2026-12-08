# reproduce-and-verify--pf7a-concept-locators-second-reader

**Question.** Do the 20 sampled printed Fascicle 7 locators of
fascicle-inventory--printed-pf7a-concept-locators (`research/inventory/printed-pf7a-concept-locators/
data/second-reader-sample.tsv`, seed 20261208, at master `e668a14d8`) hold when a different participant
re-reads them? This is the stop test's second reading (idea claim `printed-concept-locators-remaining`:
"a second participant re-reads 20 random locators and agrees in at least 18"), mechanism
`verify:second-reader:fascicle-inventory--printed-pf7a-concept-locators`.

The author derived every locator mechanically (`locate.py`) from the records' existing draft `at`
pages and the page identity pf7a = v4f7 of `research/inventory/v4f6-v4f7-printed-units/data/
anchors-v4f7.tsv`; nobody read the draft pages for this purpose. This reading does not reuse
`locate.py`, `checks.py` or `anchors-v4f7.tsv`: it reads the draft text itself and re-derives the page
identity locally from err4f7's own old-text quotations.

## Frozen rule and budget (set 2026-12-08, before the draft was fetched or any page read)

**Sources.** `fasc7a.ps.gz` from its registry URL; its SHA-256 must equal the registry pin
`24ab2d89...`; rendered with ghostscript and `pdftotext -layout` as a reading aid, not committed.
The printed page number is located on the rendered page by its running head/folio, not assumed from
the form-feed index. `sources/knuth/errata/err4f7.textxt` (vendored, pin `8f29e4e9...`). The printed
Fascicle 7 itself is not freely available and is not read; nothing here raises a standing.

**Tests per sampled row** (concept, printed locator, printed pages P1..Pk):

- **A (draft reading).** The draft pages with the same numbers are read. Terms are fixed in
  `data/terms.tsv` before reading: for an item locator (Algorithm/Theorem/Lemma/Definition X), the item
  heading; for a section locator, the subject words taken from the record's label and aliases.
  Matching is case-insensitive after normalising ligatures, hyphenated line breaks and whitespace;
  because the rendering drops some "c" in ligatures, a term also matches with every "c" removed from
  both sides. A page *carries* the concept if a term occurs on it.
  - item row: the heading must occur on the printed item's page given in
    `inventory/units/v4f7/7.2.2.3.toml`, and that page must be one of P1..Pk;
  - section row: at least one of P1..Pk carries the concept. Listed pages that do not carry it are
    reported as page-level misses (an observation, not a row disagreement), and each miss is examined
    by eye once and its reason recorded.
- **B (local page identity).** Every err4f7 `\bugonpage`/`\improvepage`/`\amendpage` key
  `4f7.P` with P in [min Pi - 1, max Pi + 1] that has an explicit old text (`old \becomes new`):
  the old text, TeX stripped to its longest run of plain words (at least 2 words or 8 characters,
  otherwise the key is uninformative), is searched on draft pages P-1, P, P+1. Found on P: agrees.
  Found only on P-1 or P+1: contradicts identity at P. Found on none: uninformative (draft text
  changed before printing).
- **C (record integrity).** The concept file on master lists the sampled printed locator in the same
  list (`defined_in`/`occurs_in`) as its pf7a locator.

**Row verdict.** *agrees* if A passes, B has no contradiction and C passes; *disagrees* otherwise,
with the failing test named. A row with no informative B key agrees on A and C alone, and is marked
"identity not locally tested".

**Stop test.** Met if at least 18 of 20 agree. A disagreement is examined once by eye against the
draft page and reported with both readings; no record is changed by this reading (standings stay
provisional/observed as the author recorded them; a second reading of the draft is not a reading of
the printed page).

**Budget.** This session, lease to 2026-12-08T11:26Z; one fetch of the draft; no paid source.
