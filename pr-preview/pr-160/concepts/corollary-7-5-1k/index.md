# Corollary 7.5.1K (running time of Algorithm H)

> Algorithm 7.5.1H finds a maximum matching of size s in O((M+N+E) sqrt(s)) time for M girls, N boys and E edges: each build-and-dismantle round costs O(M+N+E), L grows every round, and once L exceeds sqrt(s) the matching is within sqrt(s) of maximum, so about sqrt(s) further rounds finish. Inputs tha

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/corollary-7-5-1k/

Concept `corollary-7-5-1k`, type theorem.

# Corollary 7.5.1K (running time of Algorithm H)

Algorithm 7.5.1H finds a maximum matching of size s in O((M+N+E) sqrt(s)) time for M girls, N boys and E edges: each build-and-dismantle round costs O(M+N+E), L grows every round, and once L exceeds sqrt(s) the matching is within sqrt(s) of maximum, so about sqrt(s) further rounds finish. Inputs that force anything like sqrt(s) rounds are hard to construct (exercise 15).

- **Record**: `corollary-7-5-1k` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-5-1k.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf14a:7.5.1:cor-K` (no unit record yet) |
| defines (unit record) | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/works/pf14a/7.5.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.5.1H (Maximum bipartite matching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/algorithm-7-5-1h/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc14a-ps-gz)) |
| → requires | [Theorem 7.5.1H (shortest augmenting paths are good augmenters)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/concepts/theorem-7-5-1h/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc14a-ps-gz)): the proof applies Theorem H's bound |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.5: a running-time bound O((M+N+E) sqrt s) for Algorithm H; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (observed) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-160/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.5: the analysed algorithm is a graph algorithm; the corollary itself is analysis; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
