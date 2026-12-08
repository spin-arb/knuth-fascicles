# Investigation log: fascicle-inventory--printed-pf0-pf1-concept-locators

Append-only. Acquired 2026-12-08 (session 90d0e1bc3c53; an earlier hold of the same slug, session
4d79de6c5f14, was released within a minute and re-taken to add the ten unit-record paths the
validator's `inverse` rule makes necessary). Mechanism `concept-locators:pf0-pf1-printed`, one of the
three separable mechanisms of the idea claim `printed-concept-locators-remaining`. Peer in swarm run
20261208T071519Z-68abff. Budget: one session plus the second reading the claim's stop test asks for.

Paths: this directory; the 167 concept records in `data/concepts.txt`; the unit records
v4a:7, v4a:7.1.1-7.1.4, v4f0:7, v4f0:7.1.1, v4f0:7.1.2, v4f1:7.1.3, v4f1:7.1.4 (their
`defines`/`uses` only, derived mechanically by `research/inventory/unit-concept-backfill/tools/backfill.py`).

Draws on (pins in the hold): `research/inventory/v4a-printed-units` (segments.tsv: draft folio ->
Volume 4A page per segment, offsets observed by errata anchors; section7-pages.tsv: pf0a folios 2-16 =
4A pages 2-16, observed; items.tsv and the v4a unit records' `draft_item`),
`research/inventory/v4f0-published-unit-records/data/page-zones.tsv` (provisional zone offsets),
`research/inventory/v4f1-printed-units` (page-zones.tsv, provisional; the v4f1 unit records' items with
`draft`), `research/inventory/printed-pf7a-concept-locators` (the method), and
`research/inventory/unit-concept-backfill` (108 v4f1 section locators already mirrored into this range).

## Range

The premise list `research/synthesis/coverage-feda89/data/concepts-unlocated-in-print.tsv` has 170
rows whose draft units begin with pf0a, pf0b, pf0c, pf1a or pf1b (sections 7 and 7.1.1-7.1.4). Three
of them (`two-sat`, `langford-pairs`, `implication-digraph`, whose lists also name pf5b/pf6a) are
held by the live investigation `fascicle-inventory--printed-pf5-pf6-concept-locators`; the claim was
refused on them, so they are excluded and their pf0 counterparts handed off. Range: 167 records.
Only locators of pf0a/pf0b/pf0c/pf1a/pf1b are carried; other drafts a record names (pf4a, pf5b, pf6a,
pf7a, pf8a, pf12a, v1f1) are left alone.

Printed counterparts: pf0a:7 -> v4f0:7 and v4a:7; pf0b:7.1.1 -> v4f0:7.1.1 and v4a:7.1.1;
pf0c:7.1.2 -> v4f0:7.1.2 and v4a:7.1.2; pf1a:7.1.3 -> v4f1:7.1.3 and v4a:7.1.3; pf1b:7.1.4 ->
v4f1:7.1.4 and v4a:7.1.4 (unit records' `aligned_from`/`fascicle_predecessor`/`cross_refs`).

## Frozen before editing records

**Rule** (`tools/locate.py`, deterministic). For each record and each of its draft locators L in
D:S (D one of the five drafts), in list K (defined_in or occurs_in), and for each printed
counterpart U of D:S:

- item rule: if L is an item locator, or the record id names a lettered item of S
  (algorithm-/theorem-/lemma-/corollary-, letter, optional -prime/-plus/-minus), giving draft item
  D:S:kind-X, and U's unit record lists an item whose `draft_item` (v4a) or `draft` (v4f1) is that
  draft item, the locator is that printed item, with the item's standing;
- page rule: otherwise, the record's content `at` pages D:pN that lie inside the draft unit's own span
  (text, exercises and answers of inventory/units/D/S.toml) are carried; if any is, the locator is the
  section U, standing provisional (position inferred from the draft, printed text not read). The
  printed page is given where an alignment covers the draft page (v4a: a segment of segments.tsv or,
  for pf0a, an observed row of section7-pages.tsv; v4f0/v4f1: the zone offset, provisional) and is
  `unknown` otherwise (a gap between answer segments, or pf0a folios 17-66 in 4A);
- no carry: no aligned item and no draft page in span -> no locator for that (L, U), recorded
  `unknown` with the reason.
- errata evidence: an integrated errata row (inventory/errata/{err4f0,err4f1,err4a,all4a-pre}) whose
  `concepts` names the record and whose `unit` is U (or whose `item` is the printed item) is cited; if
  the row's standing is observed, the locator's standing becomes observed (the row is keyed by a
  printed page and names the concept). Errata rows naming the record at a printed unit the rule does
  not reach are listed in the checks, not added.
- existing locators: a printed locator to U already in the record (the 108 v4f1 locators mirrored by
  unit-concept-backfill) is kept in its list; when the item rule gives an item of U, the section
  locator is replaced in place by the item locator. Nothing else already present is changed.
- the new printed locator joins list K of the draft locator it mirrors (defined_in wins when the
  record's two lists both reach U). Each changed record gains a comment pointing to `data/locators.tsv`.
- survival into print: every carried locator is recorded as surviving with its standing; check (c)
  lists errata rows on the carried printed pages whose summaries delete or remove material, to be read
  for whether the record's subject goes; a removal would turn the locator into "absent from print".
- afterwards `backfill.py --write` derives the ten unit records' defines/uses; the validator's
  `inverse` rule must then report 0.

**Checks before integration** (at least 10 assertions):
(a) each item locator: concept label vs printed item label; draft item page vs printed item page under
    the segment offset;
(b) errata naming: every integrated errata row in the four files naming a range record: does its unit
    equal a carried printed locator's unit? (agree / not reached / contradiction = the record was
    found absent from print by the rule);
(c) deletion-worded errata rows (summary matching delet|remov|omit|withdraw|drop) on printed pages the
    rule assigns to a record, read for whether the record's subject is removed.

**Second reading.** Sample of 20 locators, `random.Random(20261208).sample` over the new or upgraded
locator rows, written to `data/second-reader-sample.tsv`; a separate participant's work
(`verify:second-reader:fascicle-inventory--printed-pf0-pf1-concept-locators`), agreement >= 18.

## Attempt 1 (2026-12-08)

Clarification while running, not a change of rule: v4f1 items carry the draft item in `draft`, v4a
items in `draft_item`; both are read. A draft locator with no content page of its own draft (the
record cites e.g. pf0b:7.1.1 but its content entries sit in pf1a) falls under "no carry" for that
draft; such a record is still located through its other drafts.

`locate.py --apply`: 352 (draft locator, printed unit) pairs over the 167 records.
- Volume 4A: 168 locators added, 52 at item level (Algorithms, Theorems, Lemmas and Corollaries of
  7.1.1-7.1.4 through the v4a units' `draft_item`); 29 observed through an integrated errata row
  naming the record at that unit, 139 provisional. All 167 records now name Volume 4A.
- Fascicle 0: 59 section locators added (v4f0:7, 7.1.1, 7.1.2; Fascicle 0 has no item records),
  15 observed through err4f0 rows, 44 provisional.
- Fascicle 1: the 108 locators mirrored by unit-concept-backfill were already present; 33 of them are
  upgraded in place to the printed item (5 observed), 75 stay at section level (19 observed by err4f1
  rows); 1 locator added (section).
- 16 pairs carry nothing (no page of that draft in the record): sideways-addition (pf0b, pf0c,
  pf1b), bitwise-boolean-operations (pf0b, pf0c, pf1b), multiplexer-function (pf0c),
  sheep-and-goats-operation (pf1b), each into both printed counterparts. Every one of these records
  is located through another draft.
- No record ends without a printed locator; none is found absent from print.
`backfill.py --write`: 0 mismatches before rewriting; 9 unit records' defines/uses derived
(v4f1:7.1.4 needed no change). `software/validate/validate.py`: 0 problems.

Check (a) (`data/checks.tsv`, rows `a`): 85/85 item locators agree on label (kind and letter, primes
and J+/J- included) and on page (a record's own draft page within one folio of the item's draft folio).

Check (b) (rows `b`): 157 integrated errata rows name range records. 149 name a unit the record now
locates; 4 name a printed unit of the range the rule did not reach (symmetric-boolean-function at
v4f1:7.1.4 pp.129, 192 and v4a:7.1.2 p.565; boolean-function-classification at v4a:7.1.2 p.581),
both records being keyed only to pf0b; 4 name units outside the range (the v4a preface p.x and the
index to notations pp.825-826). None contradicts: no row puts a record's subject on a page the rule
marks as removed. The four not-reached rows are erratum-justified occurrences the stop test would
admit; by the frozen rule they are listed, not added.

Check (c) (rows `c`): 5 deletion-worded errata rows fall on carried printed pages. Read: err4f1:48
(p.121) removes a stray period; all4a-pre:105 (p.140) changes the word "remove" to "replace by zero"
in formulas (36)-(43); all4a-pre:137 (p.253) is a caption saying what a ZDD diagram omits;
all4a-pre:149 (p.272) adds a hint about removing nodes. None removes a record's subject.

Together 85 + 157 + 5 = 247 assertions re-checked; 239 agree or are read as harmless, 8 are
uninformative (4 not reached, 4 elsewhere), 0 contradict. Standing kept as recorded.

Second reading: 20 of the 261 added or upgraded locators sampled (seed 20261208) in
`data/second-reader-sample.tsv`, handed off as
`verify:second-reader:fascicle-inventory--printed-pf0-pf1-concept-locators`; the stop test is not met
until that reading agrees in at least 18.

## Not done (next steps)

- The second reading above.
- `two-sat`, `langford-pairs`, `implication-digraph`: their pf0a/pf0b locators still lack v4f0 and
  v4a counterparts; the files were held by the pf5-pf6 mechanism at the time. By this rule they would
  carry; `tools/locate.py` runs on them unchanged.
- The four not-reached errata rows of check (b) could add occurs_in locators (v4f1:7.1.4, v4a:7.1.2)
  to symmetric-boolean-function and boolean-function-classification.
- Section-level locators into v4f0 and 75 of v4f1 stay provisional until the printed text is read;
  Fascicle 0 has no item records, so its item-level locators wait on them.
