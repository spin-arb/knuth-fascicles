# Permutation network P(2n) (Duguid-Le Corre / Benes)

> The recursive Duguid-Le Corre/Benes network of crossbars that realises every permutation of 2n lines, routed by following the even cycles that pair inputs with outputs.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/permutation-network/

Concept `permutation-network`, type data-structure.

# Permutation network P(2n) (Duguid-Le Corre / Benes)

The recursive Duguid-Le Corre/Benes network of crossbars that realises every permutation of 2n lines, routed by following the even cycles that pair inputs with outputs.

- **Record**: `permutation-network` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/permutation-network.toml))
- **Type**: data-structure
- **Aliases**: Benes network, rearrangeable network, P(2n)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.13-15 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.13-15 Fig. 12 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/acm-ccs-2012/) | `10010520.10010521.10010528.10010530` | related | (provisional) | concept 'Computer systems organization → Architectures → Parallel architectures → Interconnection architectures' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) | related | (provisional) | code and label 'Mathematical problems of computer architecture' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
