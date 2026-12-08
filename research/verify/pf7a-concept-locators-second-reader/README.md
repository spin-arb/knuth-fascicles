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

## Amendment 1 (2026-12-08, after the first run, before any verdict was recorded)

The first run (16/20) was an artefact of the rendering, not of the records. Two parsing faults were
found by printing the failing pages: (i) the rendering turns lowercase "c" **and** the ligatures fi,
fl, ff, ffi, ffl into spaces or stray glyphs ("De nition V", "dire t en oding", "eÆ ien y",
"max- losed onstraints"), so removing "c" alone left a space and missed; (ii) 52 rendered pages
whose head line is wrapped carry no folio on that line (among them p.45). Fixes in `tools/check.py`:
both sides are reduced to a letters-only skeleton with lowercase c and the pairs ff/fi/fl removed
(uppercase C, as in "CSP", is kept); a page without a folio takes the folio between its two located
neighbours when they differ by exactly 2 (all 261 folios then located, each equal to form-feed
index minus 13). The tests, the terms and the verdict rule are unchanged. A negative control
(`tools/control.py`, `data/control-a.tsv`) measures how often each row's terms occur on the 1-112
text pages the row does not list, so a loose term is visible.

## Result (2026-12-08)

**The stop test is met: 20 of 20 sampled locators agree** (`data/verdicts.tsv`; 94 per-assertion
rows in `data/results.tsv`). Draft digest checked: `24ab2d899b0ab91c25c1d760b3ba5afef09e89dbc7c80c94047fed26cfcb255d`,
equal to the registry pin.

- **A, draft reading.** All 7 item locators (Algorithm N; Theorems D, F, I; Lemmas N, R;
  Definition V): the heading stands on the draft page that the printed unit gives for the item, and
  that page is among the record's listed pages. All 13 section locators: the subject occurs on at
  least one listed page. 3 of 48 listed section pages lack the frozen terms; each was read by eye
  and carries the subject in other words: p.42 of csp-log-encoding names it "Log" in the timing
  ranking ("Log (8.1)"), p.74 of generalized-arc-consistency uses the abbreviation "DC" throughout
  (an alias the frozen term list omitted), p.57 of constraint-satisfaction-problem is the CSP
  solver's domain-representation discussion with no literal "CSP" on the page. None is a misplaced
  locator.
- **B, local page identity.** 32 distinct err4f7 keys fall within one page of a sampled span (90
  row-key comparisons): 24 keys (67 comparisons) find their old text on the same-numbered draft page,
  **0 only on a neighbouring page**, 8 keys (23 comparisons) are uninformative (old text not on the
  draft page or too short to use). This re-derives the pf7a =
  v4f7 identity at the sampled pages from err4f7 alone, without anchors-v4f7.tsv. Two rows,
  theorem-7-2-2-3d (pp.97-98) and sparse-set (pp.59-60), have no err4f7 key with an old text within
  one page; their identity rests on the section-wide identity (identity not locally tested). Some
  agreeing old texts are short ("quadruple", "element of"), so B is a check against drift, not a
  proof of the exact line.
- **C, record integrity.** In all 20 records the printed locator stands in the same list as the pf7a
  locator it mirrors (sparse-set in `occurs_in`, the rest in `defined_in`).
- **Control.** Item headings occur on 0-5% of unlisted text pages; most subject terms on 1-12%;
  xcc-supports ("support", "trigger", "fixit") on 21% and constraint-satisfaction-problem ("CSP") on
  50%. For those two rows test A is weak; their listed pages were read by eye: p.38 opens "Solving a
  CSP", and pp.70-72 are the "Maintaining XCC supports" subsection (running head).

**Standing.** Unchanged. The printed Fascicle 7 is not read here; the reading confirms the draft
pages and the page identity at them, which is what the provisional standings already claim.

**Not done.** The other 18 locators of the 38 were outside the sample and are not re-read here.
