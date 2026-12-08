# Investigation log: fascicle-inventory--printed-pf5-pf6-concept-locators

Append-only. Acquired 2026-12-08 (session 3eea66f15ccd), mechanism `concept-locators:pf5-pf6-printed`
(one of the three separable mechanisms of the idea claim `printed-concept-locators-remaining`);
paths this directory, the 111 concept files of `data/concepts.txt` and the printed unit records
v4f5/{mpr,7.2.2,7.2.2.1}, v4f6/7.2.2.2, v4b/{mpr,7.2.2,7.2.2.1,7.2.2.2}, v4f7/7.2.2.3 (their
`defines`/`uses` only, through the backfill tool). Peer in swarm run 20261208T071519Z-68abff.
Budget: one session plus the second reading the claim's stop test asks for.

Draws on `research/inventory/v4f5-printed-units` (page-zones.tsv: observed offsets per draft zone),
`research/inventory/v4b-printed-units` (segments.tsv: observed offsets per segment),
`research/inventory/v4f6-v4f7-printed-units` (page identity pf6a = v4f6, pf7a = v4f7), the printed
unit records' items, and the method of `printed-pf7a-concept-locators` and
`printed-v4f4-concept-locators`.

## Range

The 111 concept records of `research/synthesis/coverage-feda89/data/concepts-unlocated-in-print.tsv`
whose draft units include pf5a:mpr, pf5b:7.2.2, pf5c:7.2.2.1 or pf6a:7.2.2.2: 108 keyed first to those
drafts (among them `dynamic-variable-ordering`, whose pf7a:7.2.2.3 part the pf7 mechanism handed to
this one), plus three keyed first to pf0a/pf0b whose pf0 locators belong to the
`concept-locators:pf0-pf1-printed` mechanism and are not touched here. Fresh
check at acquisition: none of the 111 names a v4f5, v4f6 or v4b locator. Draft locators in pf0*,
pf1*, pf8a, pf9c are untouched (unpublished or another mechanism's).

## Frozen before editing records

**Rule** (`tools/locate.py`, deterministic). For each draft locator D of a record in pf5a/pf5b/pf5c/
pf6a (and pf7a for dynamic-variable-ordering), two printed targets: the fascicle (pf5x -> v4f5,
pf6a -> v4f6, pf7a -> v4f7) and the hardcover (pf5x, pf6a -> v4b; pf7a -> none, Volume 4C is
unpublished).
- item rule: when D is item-level (`pf5b:7.2.2:alg-W`), or the record id names an item
  (algorithm-/theorem-/lemma-/corollary-<section><letter>[-dollar]) of D's section, the draft item is
  looked up in the printed unit (v4f6, v4b, v4f7: `draft_item`; v4f5: the item's evidence
  `draft <item> p.N`); if aligned, the locator is the printed item, with that item's standing;
- page rule: otherwise the record's content `at` pages in D's draft are carried by an observed
  offset: v4f5 page-zones.tsv (all six zones observed), v4b segments.tsv rows whose standing is
  observed (provisional segments carry nothing), v4f6/v4f7 identity (pf6a pp.1-291, pf7a pp.1-261);
  any carried page gives the printed section locator, standing provisional (position inferred from
  the draft, printed text not read);
- no carry: no aligned item and no content page inside an observed zone/segment: that target is
  recorded `unknown` with the reason, no locator added;
- the printed locator joins the same list (defined_in or occurs_in) as D; duplicates are not added;
  each changed record gains one comment naming `data/locators.tsv` for per-locator standing.
- survival into print: `yes` with the locator's standing when carried; an errata key on a carried
  page that deletes the record's subject would make it `no` (check c).
After applying, `research/inventory/unit-concept-backfill/tools/backfill.py --write` makes the
printed units' defines/uses mutual (the validator requires it).

**Checks before integration** (at least 10 assertions):
(a) each item locator: printed item label vs concept label; the concept's draft pages vs the
    printed item's draft page (same or adjacent);
(b) fascicle/hardcover agreement: for every record with both targets carried by the page rule, the
    v4f5/v4f6 printed page and the v4b printed page of the same draft page must differ by the known
    difference of the two offsets (a consistency check on the inputs, not new evidence);
(c) errata keys (err4f5, err4f6, err4b) on each record's carried printed pages: count, and any key
    worded as a deletion is listed and read for whether it removes the record's subject.

**Second reading.** Sample of 20 locators, `random.Random(20261208).sample` over data/locators.tsv
rows with a locator, written to `data/second-reader-sample.tsv`; the reading is a separate
participant's work (`verify:second-reader:fascicle-inventory--printed-pf5-pf6-concept-locators`).
