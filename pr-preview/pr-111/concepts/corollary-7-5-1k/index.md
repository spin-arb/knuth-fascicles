# Corollary 7.5.1K (running time of Algorithm H)

> Algorithm 7.5.1H finds a maximum matching of size s in O((M+N+E) sqrt(s)) time for M girls, N boys and E edges: each build-and-dismantle round costs O(M+N+E), L grows every round, and once L exceeds sqrt(s) the matching is within sqrt(s) of maximum, so about sqrt(s) further rounds finish. Inputs tha

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/corollary-7-5-1k/

Concept `corollary-7-5-1k`, type theorem.

# Corollary 7.5.1K (running time of Algorithm H)

Algorithm 7.5.1H finds a maximum matching of size s in O((M+N+E) sqrt(s)) time for M girls, N boys and E edges: each build-and-dismantle round costs O(M+N+E), L grows every round, and once L exceeds sqrt(s) the matching is within sqrt(s) of maximum, so about sqrt(s) further rounds finish. Inputs that force anything like sqrt(s) rounds are hard to construct (exercise 15).

- **Record**: `corollary-7-5-1k` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/corollary-7-5-1k.toml))
- **Type**: theorem

## Where it is treated

| How | Section |
|---|---|
| defined | `pf14a:7.5.1:cor-K` (no unit record yet) |
| defines (unit record) | pf14a [§7.5.1 Bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/works/pf14a/7.5.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → analyses | [Algorithm 7.5.1H (Maximum bipartite matching)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/algorithm-7-5-1h/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc14a-ps-gz)) |
| → requires | [Theorem 7.5.1H (shortest augmenting paths are good augmenters)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/concepts/theorem-7-5-1h/) | (observed) | pf14a:7.5.1 p.5 ([fasc14a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/sources/#src-fasc14a-ps-gz)): the proof applies Theorem H's bound |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`68W40`](https://zbmath.org/classification/?q=cc%3A68W40) Analysis of algorithms | broader external class | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 68W40 Analysis of algorithms |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-111/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) Graph algorithms (graph-theoretic aspects) | related | (provisional) | [`inventory/vocabularies/msc2020/codes.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/vocabularies/msc2020/codes.tsv) (from MSC_2020.csv, sha256 f7c88935...d3c78c, retrieved 2026-12-04): code and label verified there; the match strength is our judgement; 05C85 Graph algorithms (graph-theoretic aspects) |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
