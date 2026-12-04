# Algorithm 7.2.2.1C$ (min-cost covers)

> Algorithm C$: Algorithm C with option costs, finding the K least-cost solutions by keeping a heap of the K best costs as a moving cutoff and never walking list entries too expensive to help.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2-1c-dollar/

Concept `algorithm-7-2-2-1c-dollar`, type algorithm.

# Algorithm 7.2.2.1C$ (min-cost covers)

Algorithm C$: Algorithm C with option costs, finding the K least-cost solutions by keeping a heap of the K best costs as a moving cutoff and never walking list entries too expensive to help.

- **Record**: `algorithm-7-2-2-1c-dollar` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1c-dollar.toml))
- **Type**: algorithm
- **Aliases**: Algorithm C$, DLX5 (Knuth's CWEB implementation)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/works/pf5c/7.2.2.1/) |
| defined | `v4b:7.2.2.1` (no unit record yet); same section number recorded in [pf5c §7.2.2.1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Minimum-cost exact cover (and min-cost XCC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/min-cost-exact-cover/) | (observed) | pf5c:7.2.2.1 pp.49, 52 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| → variant-of | [Algorithm 7.2.2.1C (exact covering with colors)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2-1c/) | (observed) | pf5c:7.2.2.1 p.52 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)); programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)): extension to min-cost covers |
| → implements | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/dancing-links/) | (observed) | programs.html entry DLX5 ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-programs-html); [`research/inventory/initial-research-surface/data/programs-oracle.tsv`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/initial-research-surface/data/programs-oracle.tsv)); pf5c:7.2.2.1 p.53 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)) |
| → implements | `branch-and-bound` (no concept record yet) | (provisional) | pf5c:7.2.2.1 pp.53-54 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): cutoff T with lower bounds; the name 'branch and bound' is our classification, not Knuth's word here |
| → requires | `heap` (no concept record yet) | (observed) | pf5c:7.2.2.1 p.53 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): BEST table heap-ordered as in Eq. 5.2.3, sifted as in Algorithm 5.2.3H |
| ← specialised by | [Algorithm 7.2.2.1X$ (min-cost exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/concepts/algorithm-7-2-2-1x-dollar/) | (observed) | pf5c:7.2.2.1 p.49 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/sources/#src-fasc5c-ps-gz)): the modifications converting X to X$ also convert C to C$ |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`90C27`](https://zbmath.org/classification/?q=cc%3A90C27) | broader external class | (provisional) | code and label 'Combinatorial optimization' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-20/classifications/msc2020/) | [`90C57`](https://zbmath.org/classification/?q=cc%3A90C57) | related | (provisional) | code and label 'Polyhedral combinatorics, branch-and-bound, branch-and-cut' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
