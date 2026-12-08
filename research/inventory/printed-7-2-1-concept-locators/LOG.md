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
