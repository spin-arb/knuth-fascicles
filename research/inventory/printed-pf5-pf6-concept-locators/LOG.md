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

## Attempt 1 (2026-12-08)

`locate.py --apply` (data/locators.tsv): 241 locator decisions on 111 records; every record gained at
least one printed locator.
- v4f5: 70 (12 item, 1 of them observed: Algorithm 7.2.2C; 58 section, provisional), 5 unknown;
- v4f6: 42 (19 item, 3 observed: Algorithms X, Y, Theorem F; 23 section, provisional), 3 unknown;
- v4b: 112 (31 item, 3 observed: Algorithms 7.2.2.1P, 7.2.2E, 7.2.2W; 81 section, provisional),
  8 unknown;
- v4f7: 1 (dynamic-variable-ordering, section, provisional by the pf7a identity).
The 16 unknown decisions are all the same case: a record lists a draft unit in occurs_in/defined_in
but none of its content items is located in that draft, so there is no page to carry (for example
conditional-probability and probability-space name pf6a but locate content only in pf5a; langford-
pairs, n-queens-problem, word-rectangle and dynamic-variable-ordering name pf5c with content only
in pf5b/pf7a). They are `unknown`, not "absent from print"; each such record is located in print
through its other draft. No page fell in a v4b segment gap.
`backfill.py --write`: 0 mismatches left, 9 printed units' defines/uses rewritten (v4f5 mpr, 7.2.2,
7.2.2.1; v4f6 7.2.2.2; v4b mpr, 7.2.2, 7.2.2.1, 7.2.2.2; v4f7 7.2.2.3 gains
dynamic-variable-ordering in uses). `validate.py`: 0 problems.

**Added check, frozen before running** (not in the first freeze; it adds independent printed pages):
(d) the index amendments of err4f5 (`\amendpage 4f5.361 and following`) and err4f6
(`\amendpage 4f6.293 and following`) print fascicle page numbers. A head matches a record when the
head text before the first comma, lower-cased with TeX markup removed, equals the record's label or
one of its aliases, lower-cased (mechanical; no hand mapping). Agreement = a carried fascicle page
(item page for item locators) equals or is adjacent (+-1) to an index page. Rows with no common or
adjacent page are listed, not counted as contradictions (an index head may cite pages a record does
not locate). Only fascicle pages are compared; err4b prints no index amendments.

Checks (`tools/checks.py`, `data/checks.tsv`):
(a) 62 item locators (12 v4f5, 19 v4f6, 31 v4b): 62/62 agree. Each printed item's label begins with
    the concept's kind and letter, and the aligned draft item's page equals or neighbours one of the
    concept's own content pages in that draft.
(b) 224 draft pages carried to both a fascicle and v4b: the differences fall into six classes, each
    equal to the difference of the two input offsets (pf5a text 0, pf5a answers 188 = 343 - 155, pf5b
    text 2, pf5c text 2, pf5c answers 192 = 296 - 104, pf6a text 184). Consistent, as expected; this
    checks the tool, not the alignments.
(c) 135 errata keys (err4f5, err4f6, err4b, err4f7) fall on the 225 locators' carried printed pages;
    none is worded as a deletion (delete/remove/omit/strike within the key's first lines), so no
    record is found absent from print.
(d) The two index amendments hold 230 parsed heads, mostly personal names; one head matches a
    located record's label or alias mechanically: "extended resolution" (alias of
    resolution-refutation), err4f6.textxt:1606, pages 60, 71, 133, ... against carried v4f6 pages
    54-60: agree at p.60. Near misses not counted under the frozen rule (no exact head): "Lower
    bounds for resolution" pp.57-60, "n queens problem", "Ternary commafree codes" pp.36-39,
    "Sudoku" p.183 (v4f6 index, a pf6a exercise page the sudoku record does not locate).
Together 62 + 6 + 225 + 1 = 294 assertions re-checked, all consistent; no contradiction. Standing
kept as recorded: none of the checks reads the printed text, so no section locator is raised to
observed.

Second reading: sample of 20 fixed in `data/second-reader-sample.tsv` (seed 20261208, over the 225
rows with a locator), handed off as
`verify:second-reader:fascicle-inventory--printed-pf5-pf6-concept-locators`; the stop test is not
met until that reading agrees in at least 18.

## Not done (next steps)

- The second reading above.
- The 16 `unknown` decisions: a record that names a draft without a located content item there
  (for example langford-pairs in pf5c, conditional-probability in pf6a) needs a reading of the
  draft to give that occurrence a page; until then its printed counterpart stays unrecorded.
- Records in this range that also name pf7a:7.2.2.3 (for example two-sat, mirrored after the
  premise list was made) could carry a v4f7 locator by the pf7 rule; only dynamic-variable-ordering
  was handed here, so the others are left (check with `backfill.py --check` and the coverage tool).
- The pf0/pf1 locators of langford-pairs, two-sat and implication-digraph belong to
  `concept-locators:pf0-pf1-printed`, the last open mechanism of the idea claim.
