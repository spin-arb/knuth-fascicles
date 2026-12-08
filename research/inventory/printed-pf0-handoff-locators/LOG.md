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
