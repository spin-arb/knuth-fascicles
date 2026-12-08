# unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual

Claim: `frontier/claims/unit-concept-backfill.toml`. Swarm run 20261208T063331Z-24ff31.
Base: origin/master 9c5be5b790 (after #169 and #170).

## Frozen before writing (2026-12-08)

**Stop test (the claim's, unchanged):** after the change, every concept locator naming a unit
appears in that unit's `defines` or `uses`, and every entry in a unit's lists is backed by the
concept record, checked by a script kept here (`tools/backfill.py --check`); zero mismatches.
Budget: one session.

**Correspondence rule (decided here; the claim's one judgement).** For a unit U with a record and
a live concept K, let K name U when some entry of K's `defined_in` or `occurs_in` has U as its
`work:section` prefix (an item locator such as `pf7a:7.2.2.3:alg-V` names `pf7a:7.2.2.3`; a page
locator such as `v3:p711` names no unit and is out of scope). Then:

- K belongs in U's `defines` iff K's `defined_in` names U;
- K belongs in U's `uses` iff K's `occurs_in` names U and its `defined_in` does not.

A section that defines a concept also uses it, but the schema's `uses` is "relied on, not
defined", so `defined_in` wins. The answer to "defines or uses for a concept defined in a draft
and reprinted" therefore follows the concept record field by field, per unit: earlier
investigations recorded printed counterparts in `defined_in` where they carried the definition
into print (#160, #162, #169) and in `occurs_in` where they did not (for example `majorization`,
`cayley-graph`, `focus-pointers`, `alphametic` and `loopless-generation` occur in, but are not
defined in, the Volume 4A section); this investigation does not re-decide those placements.

**Direction of repair.** Both directions hold integrated, evidenced assertions, so nothing is
deleted:

1. A concept locator missing from its unit's lists is added to the unit (`defines` or `uses` by
   the rule above). Existing order is kept; additions are appended in id order.
2. A unit list entry naming a live concept that does not name the unit is mirrored into the
   concept: a `defines` entry into `defined_in`, a `uses` entry into `occurs_in`. The mirrored
   locator inherits the unit record's standing and basis, recorded per locator in
   `data/mirrored.tsv`, and the concept file gains one comment line pointing there (the form
   #160 and #169 used for carried locators).
3. A `uses` entry for a concept whose `defined_in` names the unit moves to `defines` (rule above).
4. Entries naming no concept record are dangling references (validator rule `concept-ref`, already
   in the baseline) and belong to `missing-concept-records`; they are left as they are and
   counted separately, not as mismatches.

**Validator.** A new rule `inverse` in `software/validate/validate.py` enforces the
correspondence on every run, so the directions cannot drift again; the fix for a failure is
`python3 research/inventory/unit-concept-backfill/tools/backfill.py --write`.

## Attempt 1 (2026-12-08): derive, mirror, check

`tools/backfill.py --check` at 9c5be5b790: 545 mismatches (`data/mismatches-before.tsv`):
317 concepts missing from a unit's `defines`, 14 from `uses`, and 214 unit entries that no concept
record backed (116 in `defines`, 98 in `uses`). The synthesis (C3) counted only the first
direction, from an earlier master (228 + 12 references); #160-#169 added printed locators since.
The second direction was larger than the claim expected: the v4f1 units (7.1.3, 7.1.4) and
v4f6:7.2.2.2 carry the draft's concept lists by provenance (provisional; "not re-read in print")
without the concepts naming them, and 15 draft units list `uses` their concepts never recorded.
Two entries (`multiset-permutation` in pf3a:7.2.1.3 and pf3b:7.2.1.4) name no concept record.

`tools/backfill.py --write --base 9c5be5b790`: mirrored 214 unit entries into 168 concept records
(93 from observed draft-unit lists, 121 from provisional printed-unit lists; per locator in
`data/mirrored.tsv`), then rewrote 32 unit records. The four `not restated here` comments on
printed units' empty lists became false and were replaced by a pointer here.

**Verdict under the frozen stop test: pass.** `--check` afterwards: 0 mismatches; 2 dangling
entries left to `concept-ref` (baseline) and missing-concept-records. The new validator rule
`inverse` reports 0 problems on the result and 522 on master before it (it counts per field
direction slightly differently from the script: an entry in both a unit's lists is one problem
there); its fixtures break the rule both ways. Printed units with empty lists: 227 -> 206 of 240;
the rest are sections no concept record names yet (Volumes 1-3 and their fascicles, mostly).

Consequence for printed-concept-locators-remaining: the 108 v4f1 locators mirrored here are
section-level and provisional, inherited from the v4f1 unit records' zone alignment
(research/inventory/v4f1-printed-units/); they do not settle item-level locators, survival into
print, Volume 4A, or that claim's second reading.
