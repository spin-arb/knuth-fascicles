# Theorem 7.5.1H (shortest augmenting paths are good augmenters)

> Let s be the size of a maximum matching. When Algorithm 7.5.1H has exhausted the dag whose augmenting paths have length 2L - 1 (r = 0 in step H11), the current matching has at least L/(L+1) times s edges: there are at least s - s' disjoint augmenting paths, each containing at least L + 1 edges of a 

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/theorem-7-5-1h/

Concept `theorem-7-5-1h`, type theorem.

# Theorem 7.5.1H (shortest augmenting paths are good augmenters)

Let s be the size of a maximum matching. When Algorithm 7.5.1H has exhausted the dag whose augmenting paths have length 2L - 1 (r = 0 in step H11), the current matching has at least L/(L+1) times s edges: there are at least s - s' disjoint augmenting paths, each containing at least L + 1 edges of a maximum matching. Label clash in this draft: p.6 says that other sections refer to the marriage theorem as 'Theorem 7.5.1H', while the head printed on p.5 is this bound; the two uses of the label are different statements.

- **Record**: `theorem-7-5-1h` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/theorem-7-5-1h.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf14a:7.5.1:thm-H` (no unit record yet) |
| defines (unit record) | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/works/pf14a/7.5.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.5.1H (Maximum bipartite matching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/algorithm-7-5-1h/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/sources/#src-fasc14a-ps-gz)) |
| → requires | [Augmenting paths](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/augmenting-path/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/sources/#src-fasc14a-ps-gz)) |
| ← required by | [Corollary 7.5.1K (running time of Algorithm H)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/concepts/corollary-7-5-1k/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/sources/#src-fasc14a-ps-gz)): the proof applies Theorem H's bound |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/classifications/msc2020/) | [`05C70`](https://zbmath.org/classification/?q=cc%3A05C70) Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C70 Edge subsets with special properties (factorization, matching, partitioning, covering and packing, etc.) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-102/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 68W40 Analysis of algorithms |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
