# Delta-swap

> Exchanging every masked pair of bits a fixed distance delta apart with two shifts and four Boolean operations, by XORing in the pairwise differences.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/delta-swap/

Concept `delta-swap`, type technique.

# Delta-swap

Exchanging every masked pair of bits a fixed distance delta apart with two shifts and four Boolean operations, by XORing in the pairwise differences.

- **Record**: `delta-swap` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/delta-swap.toml))
- **Type**: technique
- **Aliases**: δ-swap, bit swapping

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.13 eq. (69) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.13 eq. (71) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/bit-reversal/) | (observed) | pf1a p.13 eq. (70) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
