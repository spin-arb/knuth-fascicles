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
