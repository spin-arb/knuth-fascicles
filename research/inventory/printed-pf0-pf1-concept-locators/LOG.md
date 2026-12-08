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
