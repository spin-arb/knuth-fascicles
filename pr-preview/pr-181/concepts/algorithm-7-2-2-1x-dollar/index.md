# Algorithm 7.2.2.1X$ (min-cost exact cover)

> Algorithm X$: the min-cost variant of Algorithm X, finding the K least-cost exact covers; its mechanism is that of Algorithm C$ without colours.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-1x-dollar/

Concept `algorithm-7-2-2-1x-dollar`, type algorithm.

# Algorithm 7.2.2.1X$ (min-cost exact cover)

Algorithm X$: the min-cost variant of Algorithm X, finding the K least-cost exact covers; its mechanism is that of Algorithm C$ without colours.

- **Record**: `algorithm-7-2-2-1x-dollar` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1x-dollar.toml))
- **Type**: algorithm
- **Aliases**: Algorithm X$

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **contract** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 48 (draft pagination); observed): Given an exact cover problem with option costs and K, find the K least-cost solutions; Knuth describes only Algorithm C$, noting that the same changes convert X into X$ (pp.49, 52).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.48

### How it works

- **construction** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 48 (draft pagination); observed): Langford pairs as min-cost exact cover: option 'i s_j s_k' (a_j = a_k = i) gets cost i(j + k), so the cheapest solutions minimise sum_k k a_k (exercise 226).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.48

### Cost and measurements

- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 48 (draft pagination); observed): Langford n = 16: minimum of sum k a_k is 3708, found and proved optimal in 60 G-mems (Algorithm X needs 2.2 T-mems to enumerate all solutions); K = 12500 in 70 G-mems yields all 12,016 optimal pairings and 484 of the next cost, 3720; minimum of sum k^2 a_k is 68880 (28 G-mems); minimum of sum k a_k^2 is 37552, attained by a unique pairing that also minimises the other two (10 G-mems; exercise 229).
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.48
- **data** ([pf5c](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/) [§7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/), p. 49 (draft pagination); observed): 16 queens with cost the Euclidean distance of each queen from the board centre: the minimum (Fig. 74(a), unique up to symmetry) in 3.7 G-mems and the maxima (Figs. 74(b), 74(c)) in 0.8 G-mems with K = 9.
  Evidence: [fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz) p.49

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/pf5c/7.2.2.1/) |
| defined | `v4f5:7.2.2.1:alg-X$` (no unit record yet) |
| defined | `v4b:7.2.2.1:alg-X$` (no unit record yet) |
| defines (unit record) | v4b [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4b/7.2.2.1/) |
| defines (unit record) | v4f5 [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f5/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Minimum-cost exact cover (and min-cost XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/min-cost-exact-cover/) | (observed) | pf5c:7.2.2.1 p.48 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1X (exact cover via dancing links)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-1x/) | (observed) | pf5c:7.2.2.1 p.48 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz)): the min-cost variant of Algorithm X |
| → specialises | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | pf5c:7.2.2.1 p.49 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz)): the modifications converting X to X$ also convert C to C$ |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`err4f5.textxt:157`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/errata/#err4f5-textxt-157) | [v4f5](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/works/v4f5/) | p. 284, replacement for answer 232 | answer | Replaces answer 232: rounding errors make Algorithm X$ find wrong minimum-cost solutions; the figure was prepared with scaled integer costs. | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |
| [printed-pf5-pf6-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/research/inventory/printed-pf5-pf6-concept-locators/) | `research/inventory/printed-pf5-pf6-concept-locators/` | 3  | 2 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/msc2020/) | [`90C27`](https://zbmath.org/classification/?q=cc%3A90C27) Combinatorial optimization | broader external class | (observed) | code and label 'Combinatorial optimization' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.48: Algorithm X$ finds a minimum-cost solution and in fact the K least-cost ones: combinatorial optimisation; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikidata/) | [`Q6424025`](https://www.wikidata.org/wiki/Q6424025) | related | (observed) | item Q6424025, Knuth's Algorithm X: Algorithm for exact cover problem (enwiki 'Knuth's Algorithm X', rev 2570665542), in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.49: the modifications that convert Algorithm X to Algorithm X$; a variant of the item's algorithm, so related; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/classifications/wikipedia/) | [`en:Knuth's_Algorithm_X`](https://en.wikipedia.org/wiki/Knuth's_Algorithm_X) | related | (observed) | article title is the enwiki sitelink of Q6424025 in the saved Special:EntityData answer ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); basis read on pf5c ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-181/sources/#src-fasc5c-ps-gz), sha256 1d0cb9e9…) p.49: as for the Wikidata facet; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader)) |
