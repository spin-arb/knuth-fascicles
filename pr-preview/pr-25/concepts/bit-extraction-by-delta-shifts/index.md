# Bit extraction (compress) by delta-shifts

> Gathering the bits selected by a mask into a contiguous field with d delta-shifts whose masks depend only on the selection mask (Steele).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/bit-extraction-by-delta-shifts/

Concept `bit-extraction-by-delta-shifts`, type technique.

# Bit extraction (compress) by delta-shifts

Gathering the bits selected by a mask into a contiguous field with d delta-shifts whose masks depend only on the selection mask (Steele).

- **Record**: `bit-extraction-by-delta-shifts` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bit-extraction-by-delta-shifts.toml))
- **Type**: technique
- **Aliases**: compress, delta-shift, bit gather, Steele's extraction

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/perfect-shuffle/) | (observed) | pf1a p.16 (unshuffle as special case) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.16 eq. (79) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/perfect-shuffle/) | (observed) | pf1a p.16 (extracting y is the case chi = mu0) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Sheep-and-goats operation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/sheep-and-goats-operation/) | (observed) | pf1a p.17 (extends (78)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
