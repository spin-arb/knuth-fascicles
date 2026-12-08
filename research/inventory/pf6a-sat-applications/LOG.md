# Investigation log: fascicle-inventory--pf6a-sat-applications

Append-only. Session 38bb763cb974 acquired 2026-12-08 12:58Z (lease to 18:58Z), checkpoint branch
`claude/project-thread-b7hqep`. Peer in swarm run 20261208T125217Z-28d94c (preference:
fascicle-inventory). Draws on `fascicle-inventory--concepts-satisfiability` and
`--concepts-satisfiability-monte-carlo`, whose deltas and the surface row pf6a name pp.1-26 and
pp.95-132 of Section 7.2.2.2 as the only uncondensed ranges; a locator census at 27f536c981
confirmed that no concept record cites any pf6a page below p.27 or above p.95 (except p.254).

Before acquisition, one exploratory pass over pp.1-26 (text layer only) enumerated the concepts
the range defines, because a hold must name every record file it writes. Nothing was written
before the rule below was frozen.

## Frozen at acquisition, before writing any record (2026-12-08 12:58Z)

**Range.** Section 7.2.2.2 "Satisfiability" in pre-fascicle 6a
(`sources/registry.tsv:fasc6a.ps.gz`, sha256 a2004921..., title page September 23, 2015), main
text pp.1-26 up to the heading "Backtracking for SAT" on p.27: the definitions and notation
(pp.1-3), the test clauses R and R' (p.4) and "Example applications" (pp.4-26: a simple example
and van der Waerden numbers, exact covering, coloring a graph with cardinality constraints,
factoring integers, fault testing, learning a Boolean function, bounded model checking with
Conway's Life, applications to mutual exclusion, digital tomography, summary). Exercises and
answers are cited by number only where the text points to them; their content is out of range.

**Sources allowed.** The pinned PostScript, re-fetched and digest-checked (match, 7082867 B).
Reading aid as in `concepts-satisfiability`: glyph repair
(`research/inventory/pf1a-bitwise/tools/repair_glyphs.py`) -> Ghostscript pdfwrite -> Poppler
`pdftotext -raw` and `-layout`, page images where a sign or exponent matters; nothing derived is
committed. Printed page = PDF page - 8. Classification authorities: MSC2020 CSV (sha256
f7c88935..., re-fetched today, match) and ACM CCS 2012 SKOS (sha256 49f79117..., re-fetched today,
match); one Wikidata Query Service response and one OEIS search response saved under `data/`.

**Completeness and accuracy rule.** Every application family the pages introduce, and every
technique or object they define with mathematical substance (named clause families, encodings,
the transition-relation unrolling, the protocols, the reconstruction problem), gets a concept
record with `content` items located to a page (`pf6a:pNN`) with standing and evidence; terms
only mentioned (Methuselah, sequential consistency, integer programming) go into a record's
content or relations, not their own record. Existing records the range uses gain an `occurs_in`
locator only if this investigation holds their file. Every printed number that the pages' own
data determine is recomputed (`tools/recompute.py`); numbers that depend on unpublished runs
(solver timings, the prod(32,32) fault counts) are recorded as reported. Classification matches
are judgements (`provisional`). Copyright: locators, Knuth's names, formulas and numbers restated
as facts in our own words; no prose, protocol step text, exercise or answer transcribed.

**Printed carry.** v4f6:7.2.2.2 is page-for-page identical to pf6a
(`research/inventory/v4f6-v4f7-printed-units`, observed), so every new record is also
`defined_in` v4f6:7.2.2.2 (provisional: the printed text was not read). The v4b carry (segment
7.2.2.2:text:1, +184, observed) is not written: `inventory/units/v4b/7.2.2.2.toml` is held by
ontology-design--unit-lineage, and a v4b concept locator without the unit's inverse entry would
fail the validator's `inverse` rule. It is handed off in `data/locators.tsv`.

**Accuracy check before integration.** At least 20 seeded random content items re-read against
the independent `-layout` rendering (page images for formulas); agreement recorded below.

**Budget.** One working session (lease to 18:58Z); no paid services; network only for Knuth's
site, the two authority files, Wikidata and OEIS.

## Attempts

### Attempt 1 (2026-12-08 ~12:58-14:00Z): pin, read pp.1-26, recompute, write

Pin verified (sha256 a2004921... match, 7082867 B). Ghostscript installed from the distribution
mirror (reading aid only). Printed page = PDF page - 8, as before. Read every page of the range in
the `-raw` rendering; the text layer drops minus signs, overbars and relation signs, so W(2,k)
(p.5) and clauses (18)-(21) (p.8) were read from page images. One reading corrected from an image
before writing: W(2,k) = 2k - [k even] (the text layer gives "2k [keven]").

Recomputation (`tools/recompute.py`, output `data/recompute.tsv`): 51 of 51 checks agree with the
printed values: F and G of (1)-(2); R unsatisfiable, R' forcing {4, ~1, 2} with 3 free, and R's
cyclic symmetry; the six strings of (8), waerden(3,3;9) = 32 clauses and unsatisfiable, W(3,4) =
18, W(1,k) = k, W(2,k) = 2k - [k even] (k = 4, 5); langford(3) = 32 clauses, 30 distinct, unique
solution 312132 from rows 2, 7, 8; the printed 5-variable S1 with one auxiliary encodes S1 exactly;
McGregor 1406 clauses / 440 variables, C(110,8); Sinz 721 variables / 1538 clauses for n = 110,
r = 7 and the encoding exact for n = 6, r = 2; Bailleux-Boufkhad 399 variables / 1216 clauses for
n = 110, r = 7; chain (23) = 49 clauses by (24); z = 21 factorable, z = 19 not; Dadda bin sizes;
exercise 47's fanout and wire formulas for Fig. 34 (15, 50) and prod(32,32) (7008, 21,088 wires,
42,176 faults, 42,150 detectable); the two printed factorizations; the learning instance counts
(224 variables, 1360 clauses, total length 3904; the 100-point instance's 344 variables and 3942
clauses fit exactly one split, 46 positive points); rule (35) = birth on 3, survival on 2 or 3;
Fig. 35's 105 and 315 variables; (42)'s 50 clauses per step and 13 unit clauses; Peterson's 392
states; and, by explicit state search, (40) reaching double occupancy in exactly 6 steps, (45) and
(49) never doing so, and (45) reaching its deadlock. Not recomputed (depend on the author's runs or
unpublished data): solver costs, the prod(32,32) random-pattern and SAT-run counts, Table 2 itself,
Fig. 35-37 images, the W(j,k) table beyond W(3,4).

Records (`tools/write_records.py`): 14 new concept records (rivest-clauses, van-der-waerden-number,
langford-clauses, cardinality-constraint-clauses, graph-coloring-clauses, mcgregor-graph,
tseytin-encoding, factoring-clauses, stuck-at-fault-testing, dnf-learning-clauses,
bounded-model-checking, game-of-life, mutual-exclusion-protocol, digital-tomography), 96 content
items in all with the enrichments; 8 existing records enriched with located content and
occurs_in pf6a/v4f6 (satisfiability-problem, langford-pairs, exact-cover-problem,
n-queens-problem, boolean-chain, cellular-automaton-3x3, boolean-normal-forms,
symmetric-boolean-function). Unit lists: pf6a:7.2.2.2 and v4f6:7.2.2.2 define the 14 and use the
newly occurring ones. graph-coloring.toml (held by classification-crosswalk--wikidata-oeis-pf3b-
pf0a-v1f1) was left unedited: it gains no pf6a locator here. Facets: 49 provisional (MSC2020 30,
ACM CCS 10, Wikidata 12 from one WQS query, OEIS 1: A171081 = the W(3,k) row, whose own reference
cites Fascicle 6 p.5). Wikipedia API calls returned HTTP 429 from the shared address; no Wikipedia
facet recorded.

Accuracy check (seed 20261208, `tools/sample.py`, `data/sample20.tsv`, drawn from the 96 items
before corrections): each item re-read against the `-layout` rendering of its page (images for
formulas). 18 of 20 agree as written; 2 disagree on location only: stuck-at-fault-testing's p.10
item also stated the 44-fault count printed on p.12, and symmetric-boolean-function's p.6 item
also cited the Sinz and Bailleux-Boufkhad clauses printed on p.8. The same audit pass, extended to
every item, found five more cross-page items (the 23,194-clause instance is on p.13 not p.14;
Peterson's invariant results are on p.24 not p.23; "182 black pixels" is on p.26 not p.25; the
SAT-examples summary list is on p.27; langford(3)'s clause list (14) is on p.6 not p.5). All seven
were split or relocated before commit; no fact changed. 18/20 meets the frozen 18-of-20 bar.

Validator 0 problems; backfill --check 0 mismatches; frontier check 0 errors.
