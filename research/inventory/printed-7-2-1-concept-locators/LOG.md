# Investigation log: fascicle-inventory--printed-7-2-1-concept-locators

Append-only. Acquired 2026-12-08T05:53Z (session 136cbb936966), mechanism
`concept-locators:pf2-pf3-printed`; paths this directory and the 53 concept files named in the
claim. Peer in swarm run 20261208T054729Z-feda89 (preference: fascicle inventory, for example
extending the printed-unit concept locator rule to the 7.1.x and 7.2.1.1-5 records). Budget: one
session, custody deadline 07:47Z.

Draws on `research/inventory/printed-v4f4-concept-locators` (the rule this generalises),
`research/inventory/v4a-printed-units` (items.tsv, segments.tsv), the v4f2/v4f3 item alignments and
`research/inventory/v4f3-concepts-printed/data/defining-pages.tsv`.

## Why this range

Both handoffs of printed-v4f4-concept-locators were sized first (dry run of `tools/locate.py`):
7.1.1-7.1.4 (pf0b/pf0c/pf1a/pf1b, 154 records needing v4f0/v4f1 and v4a) and 7.2.1.1-7.2.1.5
(pf2a/pf2b/pf3a/pf3b, 53 records needing v4a; their v4f2/v4f3 locators already exist). A claim on
both was refused: 69 of the 7.1 records are held by
`classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader`. This investigation takes the
7.2.1 range; the tool already covers 7.1 (`--drafts=pf0b,pf0c,pf1a,pf1b`) for a later take.

## Frozen before editing records

**Range.** The concept records whose defined_in/occurs_in names a pf2a/pf2b/pf3a/pf3b draft
locator (section or item) and no v4a locator for that section (list: `data/locators.tsv`).

**Rule** (`tools/locate.py --drafts=pf2a,pf2b,pf3a,pf3b`, deterministic):
- item rule: every named draft item of the record (the record's own algorithm/theorem id, and any
  item-level draft locator it lists) that v4a items.tsv aligns gets that v4a item locator,
  inheriting the alignment's standing; when at least one exists no section locator is added;
- page rule: otherwise draft pages are taken in this order: the record's own content `at` pages in
  that draft; else the located defining pages of v4f3-concepts-printed/defining-pages.tsv (term
  found on the page); else the draft pages of the items the record names (draft items via v4a
  items.tsv, printed v4f2/v4f3 items via their item alignments). The first page inside an observed
  v4a segment of the same section gives `v4a:SECTION`, standing provisional (inferred position,
  printed text not read);
- no carry: otherwise v4a is recorded `unknown` and no locator is added;
- the printed locator joins the list (defined_in or occurs_in) holding the draft locator it mirrors;
  each changed record carries a comment naming `data/locators.tsv`.

The fallbacks beyond content pages are the change from the v4f4 rule: 34 records here (built from
the printed fascicles 2 and 3) carry no draft content pages, and their located pages exist only in
those prior tables.

**Check before integration.** (a) every item locator against the v4a unit records
(`inventory/units/v4a/7.2.1.N.toml`) and items.tsv labels; (b) independent printed pages: the index
amendments in `sources/knuth/errata/err4a.textxt` print v4a page numbers; for each index head word
found in a located record, compare the record's carried v4a pages with the index pages
(`tools/index_check.py`). At least 10 assertions.

## Attempt 1 (2026-12-08)

`locate.py --drafts=pf2a,pf2b,pf3a,pf3b --apply`: 69 locator decisions on 53 records, all 53 files
changed. 40 item locators on 27 records (3 observed via errata: 7.2.1.3 alg-R, thm-W, 7.2.1.4
ex-58; 37 provisional), 26 section locators (22 from defining pages, 4 from named-item pages; none
of these records has draft content pages), 3 unknown (combination pf3b:7.2.1.4, integer-partition
and partition-function pf3b:7.2.1.5: the record locates no page of that section).

A first application put every named item into the list of the record's first draft locator
(sims-table's alg-G and alg-H went to defined_in although their draft items are in occurs_in). The
rule says the printed locator mirrors its draft locator's list; the tool was corrected to keep each
item's own list, the records reset and the rule re-applied. Only that run is committed.

`software/validate/validate.py`: 0 problems.

Check (a) (`tools/check_items.py`, `data/item-check.tsv`): 40/40 item locators are items of the v4a
unit records (or exercises tables) with the same draft item and printed page; 20/20 algorithm and
theorem records match their item's letter.

Check (c), added because the err4a index rows in range are few (`tools/span_check.py`,
`data/span-check.tsv`): the 23 section locators carried from a text page land inside the section's
printed span from the publisher's contents (start of this section to start of the next); 3 carried
from answer pages are not checkable this way.

Check (b) (`tools/index_check.py`, `data/index-check.tsv`): only five err4a index rows cite
7.2.1.1-7.2.1.5 pages with a head found in these records. Exact agreement: revolving-door Gray
codes p.362 (revolving-door-gray-code), discrete torus p.376 (theorem-7-2-1-3w), Euler p.395
(partition-function, pentagonal-number-theorem). The other rows are mentions of a head at pages a
record does not locate (Algorithm R at p.363 beside the index's p.362, where the term is
introduced; "Recurrence relations"), none contradicting an offset.

Together 40 + 20 + 23 + 4 = 87 assertions re-checked, all consistent. Standing kept as recorded.

## Not done (next steps)

- 7.1.1-7.1.4: `tools/locate.py --drafts=pf0b,pf0c,pf1a,pf1b` covers them (dry run: 154 records,
  45 v4f0 and 109 v4f1 section locators through the provisional v4f0/v4f1 zones, 79 v4a items and
  about 115 v4a sections); 69 of the files were held by
  `classification-crosswalk--wikidata-oeis-7-1-boolean-second-reader` at 05:53Z. The v4f0/v4f1
  zones are provisional as a whole, so that run should state its zone standing per locator.
- The v4a unit records' `defines` lists could name these concepts (unit files outside these paths).
