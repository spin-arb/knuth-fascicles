# Minimum-cost exact cover (and min-cost XCC)

> Exact cover (or XCC) with a nonnegative cost per option, asking for the minimum-cost solution or the K cheapest; objectives such as products, cut sizes and balance are encoded as additive option costs.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/min-cost-exact-cover/

Concept `min-cost-exact-cover`, type problem.

# Minimum-cost exact cover (and min-cost XCC)

Exact cover (or XCC) with a nonnegative cost per option, asking for the minimum-cost solution or the K cheapest; objectives such as products, cut sizes and balance are encoded as additive option costs.

- **Record**: `min-cost-exact-cover` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/min-cost-exact-cover.toml))
- **Type**: problem
- **Aliases**: min-cost exact cover, weighted exact cover, set partitioning problem (operations research)

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 p.47 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)): costs added to options |
| ← solved by | [Algorithm 7.2.2.1C$ (min-cost covers)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/algorithm-7-2-2-1c-dollar/) | (observed) | pf5c:7.2.2.1 pp.49, 52 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)) |
| ← solved by | [Algorithm 7.2.2.1X$ (min-cost exact cover)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/algorithm-7-2-2-1x-dollar/) | (observed) | pf5c:7.2.2.1 p.48 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc5c-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`90C27`](https://zbmath.org/classification/?q=cc%3A90C27) | broader external class | (provisional) | code and label 'Combinatorial optimization' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`90C09`](https://zbmath.org/classification/?q=cc%3A90C09) | related | (provisional) | code and label 'Boolean programming' verified in the pinned MSC_2020.csv; placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
