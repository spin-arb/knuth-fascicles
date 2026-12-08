# reproduce-and-verify--pf0-pf1-concept-locators-second-reader

**Question.** Do the 20 sampled printed locators of fascicle-inventory--printed-pf0-pf1-concept-locators
(`research/inventory/printed-pf0-pf1-concept-locators/data/second-reader-sample.tsv`, seed 20261208,
read at master `3aa6db6ada`) hold when a different participant re-reads them? This is the stop test's
second reading for mechanism `concept-locators:pf0-pf1-printed` of idea claim
`printed-concept-locators-remaining` ("a second participant re-reads 20 random locators and agrees in
at least 18"), mechanism `verify:second-reader:fascicle-inventory--printed-pf0-pf1-concept-locators`.

The sample has 7 item locators (4 into Volume 4A: Theorems 7.1.1G, 7.1.2S, 7.1.4B, 7.1.4J−; 3 into
Fascicle 1: Theorems 7.1.3P′, 7.1.4A, 7.1.4U) and 13 section locators (8 into Volume 4A, 5 into
Fascicle 0; graphical-degree-sequence is sampled twice, once per target). The author derived them
mechanically (`locate.py`) from the records' draft `at` pages and the offsets of
`v4a-printed-units/segments.tsv` and the v4f0/v4f1 `page-zones.tsv`. This reading reuses none of those
tools or tables: it reads the draft text and re-derives each pair's offset locally from the printed
errata's own old-text quotations.

## Frozen rule and budget (set 2026-12-08, before any draft page was read)

The rule is the one used for the pf5-pf6 second reading
(`research/verify/pf5-pf6-concept-locators-second-reader/README.md`), with three changes the sample's
shape forces, fixed here in advance.

**Sources.** `fasc0a.ps.gz`, `fasc0b.ps.gz`, `fasc0c.ps.gz`, `fasc1a.ps.gz`, `fasc1b.ps.gz` from their
registry URLs; each SHA-256 must equal its registry pin; rendered with ghostscript (`pdfwrite`) and
`pdftotext -layout` as a reading aid, not committed. **Folio (change 1):** these drafts put the
section number at the left of odd-page heads ("7 COMBINATORIAL SEARCHING 11"), so the leading integer
is taken only when the first non-blank line contains "COMBINATORIAL ALGORITHMS" (even-page head);
otherwise the trailing integer. A page without one takes the folio between its two located neighbours
when they differ by exactly 2. Errata: `sources/knuth/errata/err4a.textxt`, `err4f0.textxt`,
`err4f1.textxt` (vendored, registry pins). `all4a-pre` has no vendored TeX form (its integrated rows
carry summaries, not old texts) and is not used for B. The printed Fascicles 0 and 1 and Volume 4A are
not read; nothing here raises a standing.

**Matching.** Case-insensitive on a letters-only form (ligatures expanded); a term also matches on the
skeleton with lowercase "c" and ff/fi/fl removed from both sides (these renderings drop them, as in the
earlier readings). Terms are fixed in `data/terms.tsv` before reading: item headings for item rows,
subject words from the record's label and aliases for section rows.

**Tests per sampled row:**

- **A (draft reading).** item row: the heading occurs on the draft page that the draft unit record
  gives for the printed item's `draft_item`/`draft`; the printed unit's page for the item equals the
  row's listed printed page. section row: at least one listed draft page carries a term. Listed pages
  without a term are page-level misses (an observation, not a disagreement); each is read by eye once.
- **B (local offset), change 2:** offsets are taken **per (draft page, printed page) pair**, not per
  row, because the author's rule crosses alignment zones within one row (text and answers, e.g. pf0b
  p.8 -> 54 and p.56 -> ~159). For each pair with a numeric printed page P and offset o = P - d (item
  rows: printed item page minus draft item page), every key `\bugonpage`/`\improvepage`/`\amendpage
  T.Q` of the target's errata (4a, 4f0 or 4f1) with Q in [P - 1, P + 1] and an explicit old text
  (`old \becomes new`), TeX stripped to its longest run of plain words (>= 2 words or >= 8
  characters, else uninformative), is searched on draft pages Q - o - 1, Q - o, Q - o + 1. On Q - o:
  agrees. Only on a neighbour: contradicts. On none: uninformative. **Change 3:** a printed page given
  as `unknown` has no offset to test (the author claims none; A alone applies to it); a page marked
  `~P` is tested at P and reported as approximate.
- **C (record integrity).** The concept file on master lists the printed locator in the same list
  (`defined_in`/`occurs_in`) as the draft locator it mirrors.

**Row verdict.** *agrees* if A passes, B has no contradiction and C passes; otherwise *disagrees*,
naming the failing test. No informative B key: verdict on A and C, marked "offset not locally tested".

**Stop test.** Met if at least 18 of 20 agree. A disagreement is examined once by eye and reported with
both readings. No record is changed. A negative control measures how often each section row's terms
occur on the draft's other pages.

**Budget.** This session, lease to 2026-12-08T13:19Z; one fetch per draft; no paid source.
