# Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)

> Applying an arbitrary function (not just a permutation) of bit positions to a word in O(d) steps: cyclic delta-shifts replicate bits to the needed counts, then a permutation finishes (Chung and Wong).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-mapping-by-cyclic-delta-shifts/

Concept `bit-mapping-by-cyclic-delta-shifts`, type technique.

# Arbitrary bit mappings by cyclic delta-shifts (Chung-Wong)

Applying an arbitrary function (not just a permutation) of bit positions to a word in O(d) steps: cyclic delta-shifts replicate bits to the needed counts, then a permutation finishes (Chung and Wong).

- **Record**: `bit-mapping-by-cyclic-delta-shifts` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bit-mapping-by-cyclic-delta-shifts.toml))
- **Type**: technique
- **Aliases**: cyclic delta-shift, Chung-Wong bit mapping

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.17 (mappings, not only permutations) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |
| → requires | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.17 (final permutation step uses (71)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-33/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
