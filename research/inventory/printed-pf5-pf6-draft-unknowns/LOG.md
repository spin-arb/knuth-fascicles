# Investigation log: fascicle-inventory--printed-pf5-pf6-draft-unknowns

Append-only. Acquired 2026-12-08 (session ed0c3fbe4174), mechanism
`concept-locators:pf5-pf6-draft-unknowns`; paths this directory and seven concept records
(conditional-probability, dynamic-variable-ordering, fkg-inequality, n-queens-problem, polyomino,
probability-space, word-rectangle). Swarm run 20261208T101512Z-22fd87. Budget: one session.

## Question

`fascicle-inventory--printed-pf5-pf6-concept-locators` (#178) left 16 printed-target decisions
`unknown` (its `data/locators.tsv`): eight records name a pf5b, pf5c or pf6a draft unit but locate no
content item in it, so its page rule had nothing to carry. Read those drafts, record located
content, and carry it by #178's frozen rule.

Range: 7 of the 8 records (14 decisions). `langford-pairs` (pf5c, 2 decisions) is excluded: the claim
was refused because the live hold `fascicle-inventory--printed-pf0-handoff-locators` owns that
record. It stays `unknown`; pf5c pp.6, 41, 46-48, 54, 58, 61-62 name Langford pairs (index and
running text of the same rendering), for whoever next holds the record.

## Rule

Reading: pinned drafts fasc5b/fasc5c/fasc6a.ps.gz, fetched afresh 2026-12-08, sha256 equal to
`sources/registry.tsv`. Text layer: glyph names repaired with
`research/inventory/pf1a-bitwise/tools/repair_glyphs.py`, then `gs -sDEVICE=pdfwrite` and
`pdftotext -layout` (local reading aid, never committed). Draft page p = form-feed page p + 4 (5b),
+ 5 (5c), + 7 (6a), from the running heads. Candidate pages from each draft's own index and a term
search, then read; a page is recorded only where the record's subject is used there, in our words
(`data/readings.tsv`, standing observed, evidence naming the page).

Carry: `tools/apply.py` imports #178's `tools/locate.py` unchanged (same offsets, same item and page
rules, same `unknown` case), with its own note and output (`data/locators.tsv`). Checks: #178's
`tools/checks.py` (b)-(d) unchanged via `tools/checks.py`, and (e) `tools/termcheck.py`: each
reading's page has the matching running-head folio and a fixed key term for its record.

Order, stated plainly: the reading rule above was followed but written here after the readings;
the carry rule and checks (b)-(d) were frozen by #178 before any of this; check (e) was written after
the readings and before integration.

## Attempt 1 (2026-12-08)

15 readings on 7 records (`data/readings.tsv`):
- pf6a: conditional-probability pp.82 (Lemma L's hypothesis (133) is a conditional-probability
  bound; complement bars not recoverable from the text layer, so not described), 254 (answer 356
  uses the chain rule, MPR-14; draft index 'Chain rule for conditional probability, 254');
  probability-space pp.81, 82, 89; fkg-inequality p.89 (FKG of MPR-61 in the Algorithm M bound;
  draft index 'FKG inequality, 89').
- pf5b: polyomino pp.34 (exercise 75, connected subsets; margin and index 'Polyominoes, 34, 52'),
  52 (answer 76: 1, 4, 22, 113, 571, 2816, 13616, 64678, 302574; n = 1..6 recomputed,
  `data/checks-run.txt`).
- pf5c: dynamic-variable-ordering pp.5 (step X3), 61 (exercises 9-10, MRV), 8 (item order and
  16-queens timings); n-queens-problem pp.6 (exact cover formulation, continuing to p.7), 8;
  word-rectangle pp.27, 30 (the eight-letter MCC problem, continuing to p.31).

`apply.py --apply`: 29 decisions on 7 records (`data/locators.tsv`). Of the 14 decisions in range,
13 now carry a provisional section locator and 1 stays `unknown`:
- v4f6:7.2.2.2 and v4b:7.2.2.2 for conditional-probability, probability-space, fkg-inequality;
- v4f5:7.2.2.1 and v4b:7.2.2.1 for dynamic-variable-ordering, n-queens-problem, word-rectangle;
- v4f5:7.2.2 for polyomino (pf5b pp.34 -> 60, 52 -> 222);
- polyomino pf5b -> v4b stays `unknown`: pp.34 and 52 fall in the gaps between the observed v4b
  segments for pf5b (text pp.2-31, answers pp.36-49), and the rule carries nothing there. Polyomino
  is still located in v4b through pf5c (v4b:7.2.2.1, its defining section).
The other 15 rows re-derive #178's existing locators unchanged. `backfill.py --write` rewrote
defines/uses in v4f5/7.2.2, v4f5/7.2.2.1, v4f6/7.2.2.2, v4b/7.2.2.1, v4b/7.2.2.2 (mechanical mirror
the validator requires); `backfill.py --check` 0 mismatches; `validate.py` 0 problems.

Checks (`data/checks.tsv`): (b) the carried pages differ between fascicle and v4b by the input
offsets (pf5a 0, pf5b 2, pf5c 2, pf6a text 184, pf6a answers 364 = v4b pf6a answers segment);
(c) 28 locators, errata keys on carried pages, none worded as a deletion; (e) first run 14/15:
word-rectangle at pf5c p.31 lacked the key term (that page prints the six solutions and the MCC
encoding; the problem is posed on p.30). The item's `at` was moved to p.30, where the evidence
already began (pp.30-31); rerun 15/15 agree. No locator changed (both pages carry to the same
section).

Standing: readings observed (draft text read); printed locators provisional (draft positions carried
by observed offsets, printed text not read), as in #178.

## Not done

- langford-pairs in pf5c (2 decisions): held by the pf0 handoff; pages listed above.
- polyomino pf5b -> v4b: needs an observed v4b alignment for pf5b pp.32-35 or 50-53 (for example
  an err4b key on those pages), not available in the current segments.
