# Fredman-Willard constant-step binary logarithm

> A 29-step broadword computation of floor(lg x) for any width n = g^2, constant in n but impractical because five steps are multiplications.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/fredman-willard-msb/

Concept `fredman-willard-msb`, type algorithm.

# Fredman-Willard constant-step binary logarithm

A 29-step broadword computation of floor(lg x) for any width n = g^2, constant in n but impractical because five steps are multiplications.

- **Record**: `fredman-willard-msb` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/fredman-willard-msb.toml))
- **Type**: algorithm
- **Aliases**: fusion-tree MSB, eq. 7.1.3-(95)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/binary-logarithm-function/) | (observed) | pf1a p.22 eq. (95) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| → implements | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/broadword-computing/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68Q25`](https://zbmath.org/classification/?q=cc%3A68Q25) | related | (provisional) | code and label 'Analysis of algorithms and problem complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
