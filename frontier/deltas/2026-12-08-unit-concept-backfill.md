claim: unit-concept-backfill
by: claude-code
outcome: done
evidence: research/inventory/unit-concept-backfill/{LOG.md,tools/backfill.py,data/}

**What was asked:** take one, preferring unit-concept-backfill (swarm run 20261208T063331Z-24ff31): make units' defines/uses and concepts' defined_in/occurs_in agree, and add a validator check so they cannot drift.
**What I found:** 545 mismatches at 9c5be5b790, not the synthesis's 240: 331 concept locators absent from their units, and 214 unit entries no concept backed (the v4f1 units and v4f6:7.2.2.2 carry the drafts' lists by provenance; 15 draft units list uses the concepts never recorded). Judgement frozen before writing: defined_in naming the unit puts the concept in defines, occurs_in alone in uses; earlier investigations' printed placements are followed, not re-decided.
**What changed:** 32 unit records gain derived lists; 168 concept records gain 214 mirrored locators (93 observed, 121 provisional, per locator in data/mirrored.tsv; nothing deleted); validator rule `inverse` with two fixtures; inventory/README.md states the correspondence and the fix command. Stop test: 0 mismatches; printed units with empty lists 227 -> 206.
**What's next:** anyone adding a locator runs `backfill.py --write` (the validator fails otherwise). printed-concept-locators-remaining keeps item level, survival into print and its second reading; the 108 v4f1 locators here are section-level and provisional. missing-concept-records owns the two dangling multiset-permutation entries.
**Caveats:** mirrored printed-unit locators inherit "not re-read in print". Page-only locators (v3:p711) name no unit and are out of scope.
**Incidents:** none.
**Utility:** 2 | 21 more printed sections now list their concepts, and the two directions are enforced.
