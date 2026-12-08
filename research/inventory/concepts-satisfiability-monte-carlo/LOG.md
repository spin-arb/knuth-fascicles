# Investigation log: fascicle-inventory--concepts-satisfiability-monte-carlo

Append-only. Session e1a11e6812cc acquired 2026-12-08 ~02:57Z (lease to 07:56Z), checkpoint branch
`claude/project-thread-4mg3uw`. Peer in preference swarm run 20261208T002616Z-793c27 (preference:
locate sections and concepts not yet recorded). The brief's CODE RED (PRs #140, #141) is held by
live owners and was not takeable. Draws on `fascicle-inventory--concepts-satisfiability`, whose
log names pp.77-132 of Section 7.2.2.2 as the remaining unrecorded range.

## Frozen before writing records (2026-12-08 ~02:58Z)

**Range.** Section 7.2.2.2 "Satisfiability" as printed in pre-fascicle 6a
(`sources/registry.tsv:fasc6a.ps.gz`, sha256 a2004921..., title page dated September 23, 2015),
main text pp.77-95 up to the heading "Preprocessing of clauses" on p.95: "Monte Carlo methods"
(pp.77-81: Algorithm P, Theorem U, Corollary W, Algorithm W, reluctant doubling), "The Local
Lemma" (pp.81-83: the probabilistic method, Lemma L, Theorems L and J, Algorithm M, Theorem M),
"Traces and pieces" and "Arithmetic on traces" (pp.83-87: traces, empilements, Möbius series,
Theorem F), "Traces and the Local Lemma" (pp.87-90: Theorems S and K, slack), "Message passing"
(pp.90-95: survey propagation, Algorithm S). Exercises and answers are cited by number only where
the main text points to them. Preprocessing onward (pp.95-132) is out of range.

**Sources allowed.** The pinned PostScript, fetched and digest-checked (match, 7082867 B).
Reading aid as in `concepts-satisfiability`: glyph-name repair
(`research/inventory/pf1a-bitwise/tools/repair_glyphs.py`) -> Ghostscript pdfwrite -> Poppler
`pdftotext -raw` and `-layout`, page images where a relation sign or exponent matters; nothing
derived is committed. Printed page = PDF page - 8. Classification authorities: MSC2020 CSV
(sha256 f7c88935...) and ACM CCS 2012 SKOS (sha256 49f79117...), the files pinned by
`pf1a-bitwise`, re-fetched 2026-12-08 and digest-checked; Wikidata Query Service and OEIS JSON
responses saved under `data/` with digests.

**Completeness and accuracy rule.** Every named algorithm (P, W, M, S), theorem, lemma or
corollary (U, W, L, L, J, M, F, S, K) printed in pp.77-95 gets a concept record with `content`
items, each located to a page (`pf6a:pNN`) with standing and evidence: contract, method outline in
our own words, formulas, hypotheses and statement, proof idea, costs and measured data, limitations
and history. Objects and techniques these pages define with mathematical substance (reluctant
doubling sequence, the probabilistic method, traces and empilements, the Möbius series of a
graph, survey propagation) get records; a term merely mentioned (belief propagation, FKG) is
related, not recorded. Nothing outside the pages is asserted as observed; classification matches
are judgements; nothing is invented (`unknown` instead). Copyright: locators, Knuth's names,
formulas and numbers restated as facts, our own words; no prose, step text, exercise or answer is
transcribed.

**Accuracy check before integration.** At least 20 seeded random content items re-read against
the independent `-layout` rendering; agreement recorded below.

**Budget.** One working session (lease to 07:56Z), no paid services, network only for Knuth's
site, the two authority files, Wikidata and OEIS. Stop on exhaustion with a precise continuation.

## Attempts

### Attempt 1 (2026-12-08 ~02:35-03:05Z): pin, convert, read pp.77-95, write

Pin verified (sha256 a2004921... match, 7082867 B). Ghostscript installed from the distribution
mirror (reading aid only). PDF 318 pages; printed page = PDF page - 8. Read every page of the range
in the `-raw` rendering. The text layer drops relation signs, overbars and Greek letters, so
Theorem U's bound and (128)-(129) (p.78), (133), (134) and Theorems L and J (p.82), (152) (p.90)
and (156)-(158) and the fixed-point remark (p.92) were read from page images. Two corrections made
from images before writing: the reinforcement messages are eta_l (not a separate symbol), and (158)
is eta'_l = kappa (pi_~l monus pi_l)/(pi_l + pi_~l - pi_l pi_~l); the fixed point of exercise 361 has
eta_l = [l true].

Authorities re-fetched and digest-checked (MSC_2020.csv f7c88935..., CCS 49f79117...). Wikidata
Query Service response for 16 enwiki titles saved as `data/wqs-20261208.json` (sha256 4173a132...);
'Survey propagation' and 'Schöning's algorithm' have no enwiki article/item in that response. OEIS
A182105 saved as `data/oeis-A182105.json` (sha256 864152db...).

`tools/mc_data.py` (99 content items) and `tools/write_mc.py` (adapted from `write_sat.py`: range
pp.77-95; every existing facet kept, new facets only for an absent scheme and code) checked every
MSC and CCS code against the pinned files, every relation target and content page, and round-tripped
the TOML. Records written: algorithms P, W, M, S; theorems U, L, J, M, F, S, K; Lemma L; Corollary
W; reluctant-doubling, probabilistic-method, trace-monoid, mobius-polynomial-of-graph,
survey-propagation. W and S were programs-page stubs: their Wikidata/Wikipedia and second-read
MSC/CCS facets are kept unchanged, their summaries keep the SAT8/SAT9 program names. Folded rather
than recorded: lopsidependency graph and slack (into lemma-7-2-2-2l), heaps of pieces, sources,
sinks, cones and pyramids (into trace-monoid), Viennot's (144)-(145) (into theorem-7-2-2-2f),
flexibility, field and bias messages (into survey-propagation). Unit `pf6a:7.2.2.2` now lists all
50 concept records whose defined_in names it, and 12 `uses` (relation targets defined elsewhere).
`software/validate/validate.py`: 0 problems.

**Accuracy check (frozen rule: >= 20 seeded items).** `tools/accuracy_check.py` against the
independent `-layout` rendering, seeds 20261208, 8122026 and 3, 22 items each. First pass 40/44:
two genuine locator faults fixed (Algorithm P's N = n^2 for 2SAT is on p.80, not p.77: split into
its own item; Shearer's Combinatorica citation is on p.82, not p.87: history item relocated) and
two rendering artifacts (printed pairs (2,2), (4,2) and the set {6,7} collapse to digits). Final
pass 64/66: the remaining misses are '10,000n' rendered with a semicolon and a page number p.87 that
is our own cross-reference. Items without numbers were checked by reading against the page.

**Out of range, not recorded.** Preprocessing of clauses (p.95-97), encodings (pp.97-103), unit
propagation and forcing (pp.103-105), symmetry breaking (pp.105-107), satisfiability-preserving
maps (pp.107-113), the hundred test cases, tuning, parallelism and history (pp.113-132) and the
example applications (pp.1-26).
