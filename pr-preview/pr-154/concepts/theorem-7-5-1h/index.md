# Theorem 7.5.1H (shortest augmenting paths are good augmenters)

> Let s be the size of a maximum matching. When Algorithm 7.5.1H has exhausted the dag whose augmenting paths have length 2L - 1 (r = 0 in step H11), the current matching has at least L/(L+1) times s edges: there are at least s - s' disjoint augmenting paths, each containing at least L + 1 edges of a 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/theorem-7-5-1h/

Concept `theorem-7-5-1h`, type theorem.

# Theorem 7.5.1H (shortest augmenting paths are good augmenters)

Let s be the size of a maximum matching. When Algorithm 7.5.1H has exhausted the dag whose augmenting paths have length 2L - 1 (r = 0 in step H11), the current matching has at least L/(L+1) times s edges: there are at least s - s' disjoint augmenting paths, each containing at least L + 1 edges of a maximum matching. Label clash in this draft: p.6 says that other sections refer to the marriage theorem as 'Theorem 7.5.1H', while the head printed on p.5 is this bound; the two uses of the label are different statements.

- **Record**: `theorem-7-5-1h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-5-1h.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf14a:7.5.1:thm-H` (no unit record yet) |
| defines (unit record) | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/works/pf14a/7.5.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.5.1H (Maximum bipartite matching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/algorithm-7-5-1h/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc14a-ps-gz)) |
| → requires | [Augmenting paths](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/augmenting-path/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc14a-ps-gz)) |
| ← required by | [Corollary 7.5.1K (running time of Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/concepts/corollary-7-5-1k/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc14a-ps-gz)): the proof applies Theorem H's bound |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | broader external class | (observed) | code and label 'Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.5: bounds the current matching size against the maximum matching; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (observed) | code and label 'Analysis of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf14a ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-154/sources/#src-fasc14a-ps-gz), sha256 02a85abb…) p.5: the bound drives Corollary K's running-time analysis; the theorem itself is about matchings; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf12a-pf14a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf12a-pf14a-facets-second-reader)) |
