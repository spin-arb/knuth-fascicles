# Algorithm 7.2.2.1N (counting exact covers by bitwise dynamic programming)

> Algorithm N (exercise 40): count exact covers without listing them, by a dynamic program over n-bit item sets, merging partial covers that cover the same set; a bitwise alternative to dancing links.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/algorithm-7-2-2-1n/

Concept `algorithm-7-2-2-1n`, type algorithm.

# Algorithm 7.2.2.1N (counting exact covers by bitwise dynamic programming)

Algorithm N (exercise 40): count exact covers without listing them, by a dynamic program over n-bit item sets, merging partial covers that cover the same set; a bitwise alternative to dancing links.

- **Record**: `algorithm-7-2-2-1n` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-1n.toml))
- **Type**: algorithm
- **Aliases**: Algorithm N

## Where it is treated

| How | Section |
|---|---|
| defined | pf5c [§7.2.2.1 Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf5c/7.2.2.1/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Exact cover problem (XC)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/exact-cover-problem/) | (observed) | pf5c:7.2.2.1 exercise 40, pp.63-64 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc5c-ps-gz)): counts its solutions |
| → attributed-to | `person:i-rivin` (no concept record yet) | (observed) | pf5c:7.2.2.1 answer 40, p.128 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc5c-ps-gz)): printed as 'I. Rivin, R. Zabih, and J. Lamping' for the n queens case |
| → implements | `bitwise-operations` (no concept record yet) | (observed) | pf5c:7.2.2.1 pp.63-64 ([fasc5c.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc5c-ps-gz)): sets as n-bit vectors, AND/OR tests |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`05A15`](https://zbmath.org/classification/?q=cc%3A05A15) | related | (provisional) | code and label 'Exact enumeration problems, generating functions' verified in MSC_2020.csv (sha256 f7c88935...d3c78c, msc2020.org, retrieved 2026-12-04); placement is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) | broader external class | (provisional) | code and label 'Combinatorics in computer science' verified in the pinned MSC_2020.csv; placement is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
