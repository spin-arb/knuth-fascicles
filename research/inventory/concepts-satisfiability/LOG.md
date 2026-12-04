# Investigation log: fascicle-inventory--concepts-satisfiability

Append-only. Session d91aae7cac29 acquired 2026-12-04 ~15:30Z (lease to 21:30Z), checkpoint
branch `inventory/concepts-satisfiability`. Peer in preference swarm run 20261204T152722Z-865797
(deep mathematical condensation favouring SAT, CSP, Boolean functions, trees, combinatorial
search). Siblings hold pf1b (BDDs) and pf4a (trees); Section 7.2.2.2 had unit and exercise
records (`inventory/units/pf6a/`) but only seven stub concept records taken from Knuth's programs
page, none with located content. Before choosing, this session integrated PR #22 (the brief's
CODE RED integration obstruction), reservation released.

## Frozen before writing records (2026-12-04 ~15:40Z)

**Range.** Section 7.2.2.2 "Satisfiability" as printed in pre-fascicle 6a
(`sources/registry.tsv:fasc6a.ps.gz`, sha256 a2004921..., title page dated September 23, 2015,
alpha test), main text pp.27-77: "Backtracking algorithms" (pp.27-47: Algorithms A, B, D, L, X,
Y and the lookahead machinery), "Random clauses" (pp.47-54: random k-SAT, thresholds, 2SAT,
Theorem C), "Resolution of clauses" (pp.54-60: resolution, Theorem R, Lemma B, Theorem B),
"Clause-learning algorithms" (pp.60-77: Algorithms I and C, Theorem G, certificates, purging,
restarts). Exercises and answers are cited by number only where the main text points to them.

**Sources allowed.** The pinned PostScript fetched into `sources/cache/` and digest-checked
(match, 7082867 B). Reading aid as in `pf1a-bitwise`: glyph-name repair
(`research/inventory/pf1a-bitwise/tools/repair_glyphs.py`) -> Ghostscript pdfwrite -> Poppler
`pdftotext -raw` and `-layout`; nothing derived is committed. Printed page = PDF page - 8.
Classification authorities: MSC2020 CSV and ACM CCS 2012 SKOS, the same URLs and digests
recorded by `pf1a-bitwise`, re-fetched and digest-checked; codes are checked mechanically.

**Completeness and accuracy rule.** Every named algorithm (A, B, D, L, X, Y, I, C) and every
theorem or lemma (C, R, Lemma B, B, G) printed in pp.27-77 gets a concept record with
`content` items, each item located to a page (`pf6a:pNN`) with standing and evidence: contract,
method outline in our own words, invariants, formulas, theorem hypotheses and statement, proof
idea, costs and the measured data Knuth reports (mems, nodes), limitations and history. The
techniques and objects these pages define (conditioning F|l, partial assignment, unit
propagation, watched literals, DPLL, lookahead and its heuristics, autarkies, random k-SAT and
thresholds, 2SAT and implication digraphs, resolution and refutation, clause learning and CDCL,
certificates, purging, restarts) get records when the pages give them mathematical substance;
a term merely mentioned is not recorded. Nothing outside the pages is asserted as observed;
classification matches are `provisional`; nothing is invented (`unknown` instead).
Copyright: locators, Knuth's names, formulas and numbers restated as facts, our own words; no
prose, step text, exercise or answer is transcribed.

**Accuracy check before integration.** At least 20 seeded random content items re-read against
the page text through the independent `-layout` rendering; agreement recorded below.

**Budget.** One working session (lease to 21:30Z), no paid services, network only for Knuth's
site and the two authority files. Stop on exhaustion with a precise continuation (a smaller
completed page range is frozen as the deliverable rather than a thin pass over the whole).

## Attempts

### Attempt 1 (2026-12-04 ~15:30-16:30Z): pin, convert, read pp.27-77

Pin verified (sha256 a2004921... match, 7082867 B). Ghostscript was not installed in this
container; installed from the distribution's package mirror (reading aid only). PDF 318 pages;
printed page = PDF page - 8 (checked on pp.5, 6, 7, 33, 34, 83). Read every page of the range in
the `-raw` rendering. The text layer drops relation and arrow symbols (<=, >=, |-, <>, overbars),
so every formula whose relation sign mattered (eqs. (77)-(79), (82)-(83), (86)-(98), Lemma B and
its proof, Theorem R, (102)-(103), (108)-(110), Table 4 and (127)) was read from a 140-dpi page
image instead. One correction made from an image before writing: Table 4's parameters are
psi = 1/6 and theta = 17/16 with thresholds theta^j psi (a text-layer reading had swapped them).

### Attempt 2 (~16:30-17:10Z): condense, check, write

`tools/sat_data.py` holds the condensation (32 concepts, 228 content items: 34 method, 30
definition, 30 data, 23 theorem, 17 history, 16 construction, 13 example, 13 formula, 11
assumption, 11 limitation, 11 proof, 8 contract, 6 invariant, 5 cost; 86 relations; 89 facets).
`tools/write_sat.py` checks every MSC2020 code against the pinned CSV and every ACM CCS code
against the pinned SKOS file (digests checked; MSC_2020.csv f7c88935..., CCS 49f79117...,
the same files `pf1a-bitwise` pinned, re-fetched 2026-12-04), every relation target, every
content page inside pp.27-77, and round-trips the TOML. Six existing stub records
(satisfiability-problem, algorithm-7-2-2-2{a,b,c,d,l}) are merged, keeping their defined_in,
relations to Knuth's programs page and Wikipedia facets, and replacing their unverified MSC
facets with checked ones; their old labels become aliases. `software/validate/validate.py`:
0 problems.

Records written: algorithms A, B, D, L, X, Y, I, C; theorems C, R, Lemma B, B, G; concepts
satisfiability-problem, dpll-procedure, pure-literal, autarky, watched-literals,
unit-propagation, lookahead-sat-solving, random-k-sat, sat-threshold, implication-digraph,
two-sat, resolution-rule, resolution-refutation, clause-learning,
conflict-driven-clause-learning, rup-certificate, clause-purging, literal-block-distance,
sat-restarts. Declared but not written (folded into other records as content): double-lookahead
(into algorithm-7-2-2-2y), learned-clause-trimming (into clause-learning).

Self-review fixes before the check: the X9 autarky condition is H(l0) = 0 after an exploration
with w = 0 (first draft said only w = 0); a relation watched-literals applied-to
unit-propagation was dropped (applied-to targets problems).

**Accuracy check (frozen rule: >= 20 seeded items).** `tools/accuracy_check.py` against the
independent `-layout` rendering, seeds 20261204 and 4122026, 24 items each: every number of
every sampled item occurs on its cited page or a neighbour, 48/48, after normalising three
rendering artifacts found on the first pass (Knuth's decimal point renders as ':', '.999' has
no leading zero, instance names such as waerden(3,10;97) collapse to digits). The 15 sampled
items without numbers were located by a key term on the cited page (15/15).

**Out of range, not recorded.** Algorithm P (random walk) begins on p.77 under "Monte Carlo
methods", after the frozen range; Algorithms W, M, S and the Local Lemma, message passing,
preprocessing, encodings, symmetry and the 100 test cases (pp.77-132) and the example
applications (pp.1-26) remain to condense.

### Attempt 3 (~17:45Z): CI repair

PR #34's `build` job failed one site locator case (`site/tests/find.test.mjs`, query
"satisfiability" must return satisfiability-problem or the section in the top 5): the eight
records labelled with Knuth's own titles "Satisfiability by ..." tied with it at score 330 and
outranked it by index order. Repair inside this investigation's paths: satisfiability-problem
gets the aliases "Satisfiability" (the section's title, pf6a contents p.viii) and "SAT", which the
search treats as an exact match. Local `site/build.py` + test: 30/30 pass.
