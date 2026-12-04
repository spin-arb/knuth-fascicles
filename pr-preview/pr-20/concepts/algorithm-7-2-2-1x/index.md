# Algorithm 7.2.2.1X (exact cover via dancing links)

> Algorithm X: visit every solution of an exact cover problem by backtracking on the dancing-links representation, branching on an uncovered primary item and trying each option that covers it.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2-1x/

Concept `algorithm-7-2-2-1x`, type algorithm.

# Algorithm 7.2.2.1X (exact cover via dancing links)

Algorithm X: visit every solution of an exact cover problem by backtracking on the dancing-links representation, branching on an uncovered primary item and trying each option that covers it.

- **Record**: `algorithm-7-2-2-1x` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1x.toml))
- **Type**: algorithm
- **Aliases**: Algorithm X, DLX1 (Knuth's CWEB implementation)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/works/pf5c/7.2.2.1/) |
| defined | `v4b:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)); programs.html entry DLX1 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-programs-html)) |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/dancing-links/) | (observed) | pf5c:7.2.2.1 pp.4-5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/backtracking/) | (observed) | pf5c:7.2.2.1 p.5 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): levels l with backtrack list x_0..x_T |
| → implements | [MRV heuristic (minimum remaining values)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/mrv-heuristic/) | (observed) | pf5c:7.2.2.1 p.5 step X3 and exercise 9 (p.61, answer p.121) ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2B (Basic backtrack)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2b/) | (provisional) | pf5c:7.2.2.1 pp.1-6 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): a backtrack procedure in the framework of Section 7.2.2; Knuth compares it with Algorithms 7.2.2L and 7.2.2W but does not call it a variant of 7.2.2B |
| → attributed-to | `person:donald-e-knuth` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.59 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): general exact cover version in Knuth's 2000 tribute to Hoare |
| ← has variant | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.26 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): almost word-for-word identical to Algorithm X |
| ← has variant | [Algorithm 7.2.2.1X$ (min-cost exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2-1x-dollar/) | (observed) | pf5c:7.2.2.1 p.48 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): the min-cost variant of Algorithm X |
| ← analysed by | [Lemma 7.2.2.1D (dominant nodes of a direct-sum search tree)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/lemma-7-2-2-1d/) | (observed) | pf5c:7.2.2.1 pp.40-41 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| ← analysed by | [Theorem 7.2.2.1E (search-tree size of Algorithm X)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/theorem-7-2-2-1e/) | (observed) | pf5c:7.2.2.1 pp.34-36 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | code and label 'Combinatorics in computer science' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`05B40`](https://zbmath.org/classification/?q=cc%3A05B40) | related | (provisional) | code and label 'Combinatorial aspects of packing and covering' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/wikidata/) | [`Q6424025`](https://www.wikidata.org/wiki/Q6424025) | exact match | (observed) | Wikidata Q6424025 rev 2570665542 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)): label 'Knuth's Algorithm X', description 'Algorithm for exact cover problem' |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/wikipedia/) | [`en:Knuth's_Algorithm_X`](https://en.wikipedia.org/wiki/Knuth's_Algorithm_X) | exact match | (observed) | enwiki sitelink 'Knuth's Algorithm X' of Wikidata Q6424025 ([`research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/concepts-dancing-links/data/wikidata-sparql-2026-12-04.json) (query.wikidata.org, 2026-12-04)) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
