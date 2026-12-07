# Investigation log: fascicle-inventory--concepts-constraint-satisfaction

Append-only. Session 750eb0267291 acquired 2026-12-07 23:16Z (lease to 2026-12-08 02:16Z). Peer in
preference swarm run 20261207T231328Z-94546b (shared preference: move provisional fascicle records
toward confirmed concept records and classifications, each peer a different fascicle, local
sources first). Fascicle 7 (v4f7, printed 2025) has provisional unit records aligned to the free
pre-fascicle 7a; Section 7.2.2.3 had located unit and exercise records
(`inventory/units/pf7a/`) but no concept record defined in it (`defines = []`), and
`xcc-problem` names `constraint-satisfaction-problem` as a missing target.

## Frozen before reading (2026-12-07 ~23:17Z)

**Range.** Section 7.2.2.3 "Constraint satisfaction" in pre-fascicle 7a
(`sources/registry.tsv:fasc7a.ps.gz`, sha256 24ab2d89..., alpha test dated December 5, 2024),
main text pp.38-79: "Solving a CSP" (p.38), "Translating CSP to SAT" (p.39), "SAT encodings of
general relations" (p.46), "Consistency" (p.48, Definition V, Algorithm D), "Efficiency" (p.54),
"Representing the domains" (p.56), "Dancing cells" (p.61, Algorithm C), "Dynamic variable
ordering heuristics" (p.65), "Maintaining XCC supports" (p.69, Algorithm S), "Performance on
benchmarks" (p.73), "Sparse-set methods for MCC problems" (p.76), up to "Tractable families"
(p.79, excluded). Exercises and answers are cited by number only where the main text points to
them.

**Sources allowed.** The pinned PostScript, re-fetched from Knuth's site and digest-checked.
Reading aid as in `prefascicles-5-7`: glyph-name repair
(`research/inventory/pf1a-bitwise/tools/repair_glyphs.py`) -> Ghostscript pdfwrite -> Poppler
`pdftotext -raw` (reading) and `-layout` (independent check); nothing derived is committed.
Printed page = PDF page - 14 (checked on pp.6, 26, 36, 41 by running heads). Classification
authorities: MSC2020 CSV and ACM CCS 2012 SKOS at the URLs and digests recorded by
`pf1a-bitwise` / `concepts-satisfiability`; codes checked mechanically. No OEIS or Wikidata
queries (launch preference: local sources over rate-limited services); Wikidata/Wikipedia facets
are carried over only where an existing record already has them.

**Completeness and accuracy rule.** Every named algorithm (D, C, S) and definition (V) printed
in pp.38-79 gets a concept record with `content` items located to a page (`pf7a:pNN`) with
standing and evidence: contract, method in our own words, invariants, formulas, costs and the
measured data Knuth reports, limitations, history. Techniques and objects these pages give
mathematical substance (the CSP itself, the CSP-to-SAT encodings, consistency notions, domain
filtering, domain representations, dancing cells, variable-ordering heuristics, XCC supports,
sparse-set MCC methods, benchmark findings) get records or content in existing records; a term
merely mentioned is not recorded. Only paths declared in the hold are written. Nothing outside
the pages is asserted as observed; classification matches are `provisional`; nothing invented
(`unknown` instead). Copyright: locators, Knuth's names, formulas and numbers as facts, our own
words; no prose, step text, exercise or answer transcribed.

**Accuracy check before integration.** At least 20 seeded random content items re-read against
the independent `-layout` rendering; agreement recorded below.

**Budget.** This session's lease (to 02:16Z), no paid services; network only for Knuth's site
and the two authority files. On exhaustion a smaller completed page range is frozen as the
deliverable with a precise continuation.

## Attempts

### Attempt 1 (2026-12-07, from 23:16Z): pin, render, read pp.38-79

Pin verified (sha256 24ab2d89...cb255d match, 1761307 B). Ghostscript installed from the
distribution mirror (reading aid only); glyph repair, pdfwrite, `pdftotext -raw` and `-layout`.
295 PDF pages; printed page = PDF page - 14 (running heads on pp.6, 26, 36, 41). Read every page of
pp.38-79 in the `-raw` rendering. The text layer drops relation signs, overbars and some
subscripts; formulas were restated only where their meaning was fixed by the surrounding words
(e.g. (73)-(75), (89), (123), d_i on p.78). Pages 57-58 (Fig. 117, the trail) are figure-heavy and
were read for the prose only.

### Attempt 2 (to ~23:22Z): condense, check, write

`tools/cs_data.py` holds the condensation: 18 concept records, 113 content items, 50 relations, 48
facets. `tools/write_cs.py` (adapted from `concepts-satisfiability`) checks every MSC2020 code
against the pinned CSV and every ACM CCS code against the pinned SKOS file (both re-fetched
2026-12-07, digests f7c88935... and 49f79117... match), every relation target, every content page
inside pp.38-79, and round-trips the TOML. Three existing records are merged, not replaced:
`dancing-cells` and `sparse-set` (stubs from Knuth's programs page; their relations and Wikidata/
Wikipedia facets kept, their MSC/CCS facets replaced by checked ones of the same codes) and
`dynamic-variable-ordering` (defined in pf5b; its seven pf5b content items, summary and relations
kept; pf7a added to occurs_in, as for `sparse-set`). The writer refuses to drop an old relation.
`software/validate/validate.py`: 0 problems; two baseline rows (xcc-problem and pf5c:7.2.2.1
referring to the missing `constraint-satisfaction-problem`) are now stale, fixed by this work.

Records written: constraint-satisfaction-problem, csp-sat-translation, csp-direct-encoding,
csp-log-encoding, csp-order-encoding, csp-support-encoding, definition-7-2-2-3v (Definition V,
with forward consistency), generalized-arc-consistency (labelled "Domain consistency (DC)", Knuth's
term; the id's literature name is marked as our judgement), domain-filtering, algorithm-7-2-2-3d,
sparse-set, dancing-cells, algorithm-7-2-2-3c (with C+ and B as content), dynamic-variable-ordering
(MRV cost, FRB), dom-wdeg-heuristic (WTD), xcc-supports, algorithm-7-2-2-3s,
mcc-sparse-set-method (Algorithm F). Declared but not written: arc-consistency, domain-wipeout,
csp-benchmark-suite (folded into DC, Algorithm D and the algorithm records as data items).

Self-review fixes before the check: Definition V typed `mathematical-object` (a definition, not a
theorem); MCC Algorithm F's relation to Algorithm 7.2.2.1M dropped (`variant-of` is algorithm to
algorithm; F is recorded as a technique); literature aliases not on the pages (sparse/ladder
encoding, GAC) removed from aliases; the sparse-set deletion-order invariant restated (positions
d-1 down to SIZE(v) in deletion order).

**Accuracy check (frozen rule: >= 20 seeded items).** `tools/accuracy_check.py` against the
independent `-layout` rendering, seeds 20261207 and 7122026, 24 items each. First pass 22/24 and
24/24: one miss was a real mislocation (exercise 7.2.2.2-399 is cited on p.41, not p.47; the
citation was removed from the p.47 item), the other a rendering artifact (1,382,958,545 renders as
'1;382;958;545'). After the fix: 23/24 and 24/24, the remaining miss being that artifact; every
number of every other sampled item occurs on its cited page or a neighbour. The 9 sampled items
without numbers were re-read on their cited pages and agree (9/9).

**Not done (precise continuation).** pp.1-37 (the example applications: statistical mechanics,
line labelling, graph labelling and graceful digraphs, graph embedding and subgraph isomorphism,
Lemma O, Corollary E, Theorems S, H, M) and pp.79-112 (tractable families: Theorems I, R, F, P, D,
Lemmas R, N, M, Algorithms N and V, polymorphisms, clones, the dichotomy theorem) remain to
condense. The unit record `inventory/units/pf7a/7.2.2.3.toml` still has `defines = []`; filling
it needs a hold on that path. The two stale validator baseline rows were removed in the same PR (attempt 3).

### Attempt 3 (~23:30Z): CI repair

PR #105's `inventory` job failed `test_accepts_integrated_records_with_baseline`: the validator
test forbids stale baseline rows, and this work made two stale (the dangling
`constraint-satisfaction-problem` references it resolves). Repair: delete exactly those two rows
from `software/validate/baseline.tsv`; locally `validate.py` reports 0 problems and no stale rows.
The `frontier` job wanted the PR body's first line to be `Claim: <id>`; body corrected.
