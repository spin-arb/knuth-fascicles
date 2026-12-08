# Investigation log: fascicle-inventory--printed-pf0-handoff-locators

Append-only. Acquired 2026-12-08 (session c23f726f2007), mechanism
`concept-locators:pf0-pf1-printed:handoff-two-sat-langford-implication`, peer in swarm run
20261208T101512Z-22fd87. Budget: this one session; the second reading is a separate participant's.

**Question.** The pf0-pf1 printed-locator investigation (`research/inventory/printed-pf0-pf1-concept-locators`,
#179) excluded `two-sat`, `langford-pairs` and `implication-digraph` because their files were then held by
`fascicle-inventory--printed-pf5-pf6-concept-locators`; its LOG "Not done" hands off their pf0a/pf0b
locators, which lack v4f0 and v4a counterparts. That hold has since been released (no live hold in the
brief of 2026-12-08), and the pf5-pf6 locators (v4f5/v4f6/v4b) are already in the records.

Paths: this directory; `inventory/concepts/{two-sat,langford-pairs,implication-digraph}.toml`; the unit
records v4f0:7, v4f0:7.1.1, v4a:7, v4a:7.1.1 (their `defines`/`uses`, derived only by
`research/inventory/unit-concept-backfill/tools/backfill.py --write`, for the validator's `inverse` rule).
Draws on `research/inventory/printed-pf0-pf1-concept-locators@3aa6db6ada7b`.

## Frozen before editing records

**Rule.** Exactly the frozen rule of `research/inventory/printed-pf0-pf1-concept-locators/LOG.md`
("Frozen before editing records": item rule, page rule, no carry, errata evidence, existing locators,
list placement, survival, backfill), applied to the range `data/concepts.txt` (the three records). Only
pf0a/pf0b locators are carried; their pf5b/pf5c/pf6a/pf7a and printed v4f5/v4f6/v4b locators are left alone.

`tools/locate.py` and `tools/checks.py` are copies of that investigation's tools with two changes that do
not touch the rule: `INV` names this directory (so the record comment and outputs point here), and the
second-reader sample is `min(20, len(pool))` with the same seed, since the range has fewer than 20 new
locators (the claim's stop test then reads all of them).

**Checks before integration**: (a)-(c) of the same LOG over this range; with three records the claim's
"sample of at least 10 assertions (or all, if fewer)" is met by all of (a)-(c) plus an own reading of the
draft pages each carried locator rests on, against the pinned pf0a/pf0b copies (digest checked).

**Second reading**: all new locators (fewer than 20), handed off as
`verify:second-reader:fascicle-inventory--printed-pf0-handoff-locators`; agreement required in all but
at most 10% (i.e. all, for six locators).

Dry run before freezing (no records written): 6 rows over 3 records; 3 v4f0 section locators
(provisional), 3 v4a section locators (observed through integrated all4a-pre rows naming the record at
the unit). No item locators (none of the three is a lettered item).

## Attempt 1 (2026-12-08)

Rule frozen and pushed (eb23da45b8) before any record was edited. `locate.py --apply`: 6 (draft
locator, printed unit) pairs over the 3 records, all `added`, all section level in `defined_in`:
- `two-sat` pf0b:7.1.1 (pp.11,14) -> v4f0:7.1.1 (pp.57,60 by v4f0 zone z3 offset 46, provisional) and
  v4a:7.1.1 (pp.57,60 by segment 7.1.1:text:1, offset 46 observed; observed through all4a-pre.ps.gz:269,
  p.544);
- `implication-digraph` pf0b:7.1.1 (p.15) -> v4f0:7.1.1 (p.61, provisional) and v4a:7.1.1 (p.61;
  observed through all4a-pre.ps.gz:269);
- `langford-pairs` pf0a:7 (pp.1,2,8) -> v4f0:7 (pp.1,2,8 by zone z1 offset 0, provisional) and v4a:7
  (pp.2,8 by section7-pages.tsv, observed; p.1 `unknown`, no observed row; observed through
  all4a-pre.ps.gz:14 p.3, :51 p.36, :232 p.515).
No record ends without a printed locator; none is found absent from print. `backfill.py --write`
derived the four unit records' `defines` (v4a:7, v4a:7.1.1, v4f0:7, v4f0:7.1.1), then `--check`: 0
mismatches.

Checks (`data/checks.tsv`): (a) no item locators; (b) 5 integrated errata rows name the range records,
5 agree (each names a unit now located), 0 not reached, 0 elsewhere; (c) no deletion-worded errata
row falls on a carried printed page. Own reading (`data/own-reading.tsv`): the six draft pages the
locators rest on were read in freshly fetched pf0a/pf0b (digests equal to sources/registry.tsv) with
`research/crosswalk/oeis-facets-second-reader/tools/pstext.py`; 6/6 carry the record's subject.
Finding, not an edit: `implication-digraph`'s `at = "pf0b:p15"` holds the implication and
contrapositive forms (40)-(42); the digraph itself is named on p.16 (its evidence already says
p.15-16), so the derived printed page 61 is the start, and p.62 also applies.
Together 5 + 6 = 11 assertions re-checked, 11 agree.

Second reading: all 6 new locators in `data/second-reader-sample.tsv` (fewer than 20), handed off as
`verify:second-reader:fascicle-inventory--printed-pf0-handoff-locators`; it could be folded into the
reading of the pf0-pf1 sample if that one is still open.

With these, the pf0a/pf0b/pf0c/pf1a/pf1b range of `concept-locators:pf0-pf1-printed` is complete:
all 170 records of the premise list name Volume 4A.
