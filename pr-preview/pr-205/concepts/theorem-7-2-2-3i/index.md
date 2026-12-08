# Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)

> Every CSP whose constraints are all implicational can be solved or proved unsatisfiable in time linear in the length of its specification, by domain refinement, an implication digraph on bindings, Tarjan's strong components and a reverse topological assignment.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/theorem-7-2-2-3i/

Concept `theorem-7-2-2-3i`, type theorem.

# Theorem 7.2.2.3I (implicational CSPs are solvable in linear time)

Every CSP whose constraints are all implicational can be solved or proved unsatisfiable in time linear in the length of its specification, by domain refinement, an implication digraph on bindings, Tarjan's strong components and a reverse topological assignment.

- **Record**: `theorem-7-2-2-3i` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-2-2-3i.toml))
- **Type**: theorem
- **Aliases**: Theorem I (Section 7.2.2.3)

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 81 (draft pagination); observed): Proof by algorithm: (1) refine each D_v to its intersection with every A_vw (and D_w with B_vw), failing if a domain empties; (2) build a digraph whose vertices are the bindings (v, a) plus a special vertex for 'impossible', with an arc (v,a) -\> (w,b) when a correspondence maps a to b or a two-fan forces w = b because v != its centre a_vw, and an arc to the impossible vertex when the forced value is outside D_w; (3) find strong components with Algorithm 7.4.1.2T; a component is bad if it is the impossible vertex, holds two values of one variable, or reaches a bad component; (4) visit the remaining acyclic component digraph in reverse topological order, assigning a sink component's bindings when its first variable is still unset.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.81

### Results

- **theorem** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 80 (draft pagination); observed): Every CSP whose constraints are all implicational can be solved, or shown unsatisfiable, in linear time.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.80
- **proof** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 82 (draft pagination); observed): Correctness rests on a symmetry of the digraph: if a path leads from (v_1,a_1) to (v_t,a_t) and a'_t != a_t is another value of v_t, then a reverse path leads from (v_t,a'_t) back to some (v_1,a'_1) with every a'_j != a_j; this holds for one step of a correspondence or two-fan and extends by induction (exercise 370).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.82

### Cost and measurements

- **cost** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 82 (draft pagination); observed): Linear means O(sum_v (1 + |D_v|) + sum_vw (1 + |A_vw| + |B_vw|)) with domains and A, B as linked lists, a correspondence given by its table both ways and a two-fan by its centre values; refinement is linear by exercise 371 and Tarjan's algorithm is linear.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.82

### Examples

- **example** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 81 (draft pagination); observed): Four variables w, x in {0..4}, y, z in {0..5}, with C_wz and C_xy complete, C_wy the correspondence and C_xz the two-fan of Fig. 119: refinement gives D_w = {0,2,4}, D_x = {0,3}, D_y = {1,4}, D_z = {1,4,5}; discarding the bad components leaves an acyclic digraph whose rightmost-sink traversal assigns x = 3, z = 5, w = 2, y = 4.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.81; domains and the solution recomputed in [`research/inventory/pf7a-tractable-csp/data/checks-run.txt`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf7a-tractable-csp/data/checks-run.txt)

### Limitations

- **limitation** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/), p. 82 (draft pagination); observed): Knuth's later corrections to the proof as printed in Volume 4 Fascicle 7: the chosen domain element must avoid bad components (line before (140)), and 'connection' should read 'correspondence' (after (140)).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz) p.82; err4f7.textxt:51, err4f7.textxt:52 ([`inventory/errata/err4f7.textxt/p1-112.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/errata/err4f7.textxt/p1-112.tsv))

## Where it is treated

| How | Section |
|---|---|
| defined | `pf7a:7.2.2.3:thm-I` (no unit record yet) |
| defined | `v4f7:7.2.2.3:thm-I` (no unit record yet) |
| defines (unit record) | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/pf7a/7.2.2.3/) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Implicational (0/1/all) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/implicational-constraint/) | (observed) | pf7a p.80 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → requires | [Strong component](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/strong-component/) | (observed) | pf7a p.81: strong components by Algorithm 7.4.1.2T ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |
| → generalises | [2SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/two-sat/) | (provisional) | judgement: the binding digraph with bad components is the implication-digraph method for 2SAT lifted to larger domains (pf7a p.81; Section 7.2.2.2 treats 2SAT that way); Knuth does not say so on these pages |
| ← required by | [Implicational (0/1/all) constraint](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/concepts/implicational-constraint/) | (observed) | pf7a p.80 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [pf7a-tractable-csp](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/pf7a-tractable-csp/) | `research/inventory/pf7a-tractable-csp/` | 4 observation, 1 operation, 1 counterexample | 4 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) Analysis of algorithms and problem complexity | broader external class | (observed) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.80-82: a linear-time decision procedure for a CSP class; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) code and label 'Analysis of algorithms and problem complexity' re-read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.80-82: 'Every CSP whose constraints all are implicational can be solved or proved unsatisfiable in linear time' (p.80), with the running-time argument on p.82; match judged agree (match strength remains a classification judgement) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | broader external class | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming': ACM CCS 2012 concept id and label as already used and verified in the pinned SKOS file by earlier records (e.g. [`inventory/concepts/definition-7-2-2-3v.toml`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/definition-7-2-2-3v.toml)); not re-read here; basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz)) p.80: solving a class of constraint problems; match strength is a classification judgement; second reading 2026-12-08, [`research/crosswalk/pf7a-tractable-csp-facets-second-reader:`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-tractable-csp-facets-second-reader:) concept 'Theory of computation → Logic → Constraint and logic programming' re-read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched afresh, digest checked); read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…, fetched afresh, digest checked) pp.80-81: solving implicational CSPs by domain refinement, an implication digraph and Tarjan's strong components; match judged agree (match strength remains a classification judgement) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikidata/) | [`Q4596967`](https://www.wikidata.org/wiki/Q4596967) | related | (provisional) | Wikidata item '2-satisfiability' (theoretical computer science problem), enwiki sitelink en:2-satisfiability, fetched from Special:EntityData rev 2565954515 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the theorem generalises the linear-time 2SAT algorithm |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-205/classifications/wikipedia/) | [`en:2-satisfiability`](https://en.wikipedia.org/wiki/2-satisfiability) | related | (provisional) | enwiki sitelink of Wikidata Q4596967 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the theorem generalises the linear-time 2SAT algorithm |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
