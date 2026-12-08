# Investigation log: fascicle-inventory--printed-pf7a-concept-locators

Append-only. Acquired 2026-12-08 (session ba2363639293), mechanism `concept-locators:pf7-printed`
(one of the three separable mechanisms of the idea claim `printed-concept-locators-remaining`);
paths this directory and the 38 concept files listed in `data/locators.tsv`. Peer in swarm run
20261208T063331Z-24ff31. Budget: one session plus the second reading the claim's stop test asks for.

Draws on `research/inventory/v4f6-v4f7-printed-units` (anchors-v4f7.tsv: page identity pf7a = v4f7
over 7.2.2.3, 240 err4f7 keys agreeing, none differing), the printed unit record
`inventory/units/v4f7/7.2.2.3.toml` (items with `draft_item` and standing), the method of
`research/inventory/printed-v4f4-concept-locators`, and the premise list
`research/synthesis/coverage-feda89/data/concepts-unlocated-in-print.tsv`.

## Range

The 38 concept records of the premise list whose draft units are pf7a:7.2.2.3 only (37) or
pf7a:7.2.2.3 with pf8a:7.2.2.4 (sparse-set). Excluded: `dynamic-variable-ordering`, whose list
begins pf5b:7.2.2 and so belongs to the `concept-locators:pf5-pf6-printed` mechanism; its pf7a
locator is left to that holder (stated in the delta). The pf8a locator of sparse-set has no printed
counterpart (7.2.2.4 is unpublished) and is untouched.

## Frozen before editing records

**Rule** (`tools/locate.py`, deterministic):
- item rule: a record named algorithm-/theorem-/lemma-/definition-7-2-2-3X whose draft item
  pf7a:7.2.2.3:{alg,thm,lemma,def}-X is the `draft_item` of a printed item in
  inventory/units/v4f7/7.2.2.3.toml gets that printed item locator (`v4f7:7.2.2.3:alg-D`), inheriting
  the printed item's standing (observed where an err4f7 key names the item on that page);
- page rule: otherwise the record's content `at` pages pf7a:pN are carried by the page identity
  (anchors-v4f7.tsv, observed); the record gets the section locator `v4f7:7.2.2.3`, standing
  provisional (position inferred from the draft, printed text not read); a page outside 1-261 (the
  unit's text, exercise and answer pages) carries nothing;
- no carry: a record with no `at` page in pf7a and no aligned item gets no locator and is recorded
  `unknown` with the reason;
- survival into print: every record whose locator is carried is recorded as surviving, with the
  locator's standing; an err4f7 entry that deletes the record's material at its page would be
  recorded as not surviving (searched in check (c)).
- Volume 4C: not published (taocp.html, unit record's `incorporated_into = "unknown"`), so no v4c
  locator is added.
- The printed locator joins the same list (defined_in or occurs_in) as the pf7a locator it mirrors;
  each changed record gains a comment pointing to `data/locators.tsv` for per-locator standing.

**Checks before integration** (at least 10 assertions):
(a) each item locator: concept label vs printed item label; concept's own draft pages vs the
    printed item's page;
(b) printed index: the err4f7.textxt index amendments print v4f7 pages. Mapping from index head to
    concept, fixed here by subject before any page comparison:
    Active variables and bindings -> domain-filtering, algorithm-7-2-2-3d;
    Compact Maltsev stubs -> maltsev-operation;
    Compact stub for an NU polymorphism -> near-unanimity-operation, algorithm-7-2-2-3n;
    Domain consistency / Forward consistency -> domain-filtering, generalized-arc-consistency;
    Multivalued encoding, Prefix encoding -> csp-sat-translation;
    Horn clauses -> implicational-constraint;
    Idempotent operators -> csp-polymorphism, clone-of-operations;
    Ore -> galois-connection; Montanari -> path-consistency;
    Unary operations -> clone-of-operations; Unary relations -> constraint-satisfaction-problem;
    "Fail early" strategy -> dom-wdeg-heuristic.
    Agreement = a carried content page equals an index page (pages <= 261 only). The index confirms
    the identity at those pages, not each record's presence, so it raises no standing.
(c) err4f7 keys (`4f7.N ...`) at each record's carried pages: count, and any key whose replacement
    removes the record's subject (deletion) is listed.

**Second reading.** The stop test requires a second participant to re-read 20 random locators
(agreement >= 18). The sample (seed fixed: `random.Random(20261208).sample`) is written to
`data/second-reader-sample.tsv`; the second reading is a separate participant's work
(`verify:second-reader:fascicle-inventory--printed-pf7a-concept-locators`).

## Attempt 1 (2026-12-08)

Clarification while running, not a change of rule: nine records already carry an item-level draft
locator (`pf7a:7.2.2.3:alg-N`, `...:thm-R`, ...); the item rule takes that item directly instead of
deriving it from the record id (both give the same item in every case).

`locate.py --apply`: 38 records, 38 located, 0 unknown.
- 14 item locators (Algorithms C, D, N, S, V; Definition V; Lemmas M, N, R; Theorems D, F, I, P,
  R): 2 observed through err4f7 keys naming the item on that page (Lemma M, Theorem R), 12
  provisional (draft page under the observed identity);
- 24 section locators `v4f7:7.2.2.3` by the page rule, provisional.
- Every record survives into print by this rule; check (c) found no deletion of any record's material.
`software/validate/validate.py`: 0 problems.

Check (a) (`data/checks.tsv`, rows `a`): 14/14 agree: each printed item's label is the concept's
label without the section prefix, and each printed item page is one of the concept's own carried
pages or adjacent to one.

Check (b) (rows `b`): 19 index comparisons from the frozen mapping. 13 agree: Compact Maltsev stubs
p.104 (maltsev-operation), Compact stub for an NU polymorphism pp.102-103 (algorithm N,
near-unanimity-operation), Domain/Forward consistency pp.51-56, 74 (domain-filtering,
generalized-arc-consistency, twice each), "Fail early" p.68 (dom-wdeg-heuristic), Montanari p.107
(path-consistency), Multivalued and Prefix encoding pp.40-45 (csp-sat-translation, twice), Ore p.93
(galois-connection), Unary operations p.94 (clone-of-operations). 6 have no common page: Active
variables and bindings p.50 against domain filtering's pp.48-53 (adjacent, not equal), Horn clauses
p.49 against implicational constraints pp.80-86, Idempotent operators pp.97-98 against
polymorphisms pp.86-99 and clones pp.94-96, Unary relations p.2 against the CSP record's pp.38-58.
These are mapping misses (the index head names a page the record does not cite), not contradictions:
no index page falls inside a record's carried span at a different position. Pages 283-289 in the
index belong to the amended matter and were excluded with every page above 261.

Check (c) (rows `c`): 64 err4f7 keys fall on the records' carried pages. The only deletion-worded
key is err4f7.textxt:481 (`\amendpage 4f7.85`), which replaces the paragraph after the proof of
Theorem R with a worked CRC example; its wording "deleting all rows and columns" is mathematics, and
the key itself names Theorem R on printed p.85, agreeing with that item locator. No record's
subject is removed from print.

Together 14 + 19 + 38 = 71 assertions re-checked; 65 agree, 6 uninformative, 0 contradict.
Standing kept as recorded: the index and errata keys confirm the identity at those pages, not each
record's presence, so no section locator is raised to observed.

Second reading: sample of 20 fixed in `data/second-reader-sample.tsv` (seed 20261208), handed off as
`verify:second-reader:fascicle-inventory--printed-pf7a-concept-locators`; the stop test is not met
until that reading agrees in at least 18.

## Not done (next steps)

- The second reading above.
- `dynamic-variable-ordering` (pf5b:7.2.2 and pf7a:7.2.2.3) still lacks `v4f7:7.2.2.3`; by this
  rule its pf7a pages would carry, but the file belongs to the pf5-pf6 mechanism's range.
- `defines` of `inventory/units/v4f7/7.2.2.3.toml` could name these concepts (outside this
  investigation's paths).
