# Algorithm S (XCC with supports)

> Knuth's Algorithm 7.2.2.3S: solves XCC problems like Algorithm C while maintaining full domain consistency, purging options that have lost all support.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-3s/

Concept `algorithm-7-2-2-3s`, type algorithm.

# Algorithm S (XCC with supports)

Knuth's Algorithm 7.2.2.3S: solves XCC problems like Algorithm C while maintaining full domain consistency, purging options that have lost all support.

- **Record**: `algorithm-7-2-2-3s` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-3s.toml))
- **Type**: algorithm
- **Aliases**: Algorithm 7.2.2.3S, XCC with supports

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 72 (draft pagination); observed): Same problems as Algorithm 7.2.2.3C; looks ahead by purging unsupported options. Requires the first item of every option to be primary.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.72

### How it works

- **method** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 72 (draft pagination); observed): Eleven steps S1-S11 with binary branching by stages: initialise as in C1 and establish DC (Algorithm A, exercise 341); in each stage pick an active primary item by any heuristic (forced moves first), trail sizes, choose its first option, block everything incompatible (exercise 347) and fill holes with empty_q (Algorithm E, exercise 340); on failure or after the subtree, untrail and remove that option with opt_out (Algorithm O+, exercise 344) and refill.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.72

### Cost and measurements

- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 56 (draft pagination); observed): (23,24)-modstep: 575 solutions in 29 megamems against 267 gigamems for Algorithm 7.2.2.1C; slow growth permutations, n = 24: 96 gigamems and 42 meganodes against 3 teramems and 3.5 giganodes.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.56
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 73 (draft pagination); observed): Table (130): with MRV, WTD or FRB in step S4, Algorithm S was never faster than the best FC method on the thirteen standard benchmarks (e.g. L: 7.0 T vs 814.7 G; O: 8.2 T and 7.1 meganodes vs 6.1 T and 461.5 meganodes).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.73
- **data** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 74 (draft pagination); observed): Table (131): on eleven FC-hard problems a DC variant wins all but G, e.g. A (alphabet blocks) 13.0 G with WTD vs 59.1 G, P (prime queen attacking) 531.7 G with WTD vs 1.4 T, Z 29.4 M vs 203.7 G.
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.74

### History

- **history** ([pf7a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/) [§7.2.2.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/), p. 76 (draft pagination); observed): Knuth solved two 10 x 10 prime-queen-attacking variants with Algorithm S in 2022 (the closed-tour one after 6.4 T), the first problem he solved with DC that he could not solve with FC; Problem P uses Peter Weigel's refined options exploiting bipartiteness of knight moves (exercise 349).
  Evidence: [fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz) p.76

## Where it is treated

| How | Section |
|---|---|
| defined | pf7a [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf7a/7.2.2.3/) |
| defined | `v4f7:7.2.2.3:alg-S` (no unit record yet) |
| defines (unit record) | v4f7 [§7.2.2.3 Constraint satisfaction](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f7/7.2.2.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact covering with colors (XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/xcc-problem/) | (observed) | pf7a p.72 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| → implements | [Support matrix and trigger stacks for XCC](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/xcc-supports/) | (observed) | pf7a pp.71-72 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| → implements | [Dancing cells](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/dancing-cells/) | (observed) | pf7a p.69 ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |
| → variant-of | [Algorithm C (Exact covering with colors, dancing cells)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/algorithm-7-2-2-3c/) | (observed) | pf7a p.72 (same problems, adds domain consistency) ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-3-7-2-1-7](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/) | `research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/` | 4 observation | 6 |
| [printed-pf7a-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf7a-concept-locators/) | `research/inventory/printed-pf7a-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) Combinatorial aspects of packing and covering | broader external class | (observed) | code and label 'Combinatorial aspects of packing and covering' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.72: 'solves the same problems as Algorithm C' (XCC, exact covering with colours); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.69, p.72: it 'looks ahead' by purging unsupported options, maintaining domain consistency during the search; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | broader external class | (observed) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) p.72: a backtrack search by stages and levels with a TRAIL, as in Algorithm B; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/acm-ccs-2012/) | `10003752.10003790.10003795` | related | (observed) | concept 'Theory of computation → Logic → Constraint and logic programming' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf7a ([fasc7a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc7a-ps-gz), sha256 24ab2d89…) pp.69-70: maintains domain consistency, a constraint-processing technique, on XCC problems; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf7a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf7a-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q388260`](https://www.wikidata.org/wiki/Q388260) | related | (provisional) | Wikidata item 'exact cover' (disjoint family of sets, drawn from a larger collection, with the same union as the whole collection), enwiki sitelink en:Exact_cover, fetched from Special:EntityData rev 1941414171 2026-12-08T12:02:37Z ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); match strength is a classification judgement: the algorithm solves XCC, a generalisation of the item's problem |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Exact_cover`](https://en.wikipedia.org/wiki/Exact_cover) | related | (provisional) | enwiki sitelink of Wikidata Q388260 ([`research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-3-7-2-1-7/data/items-20261208.json)); same match as the item: the algorithm solves XCC, a generalisation of the item's problem |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
