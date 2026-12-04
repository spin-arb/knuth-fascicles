# Sheep-and-goats operation

> A proposed instruction that stably separates the bits a mask marks from the rest; any bit permutation of 2^d bits is at most d of them.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/sheep-and-goats-operation/

Concept `sheep-and-goats-operation`, type technique.

# Sheep-and-goats operation

A proposed instruction that stably separates the bits a mask marks from the rest; any bit permutation of 2^d bits is at most d of them.

- **Record**: `sheep-and-goats-operation` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/sheep-and-goats-operation.toml))
- **Type**: technique
- **Aliases**: SAG, unshuffle by mask

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.17 (extends (78)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
