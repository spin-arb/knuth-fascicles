# Perfect shuffle and the zipper function x zip y

> Interleaving the bits of two numbers (x zip y), useful for 2-dimensional data; done in d-1 delta-swaps on a 2^d-bit register, undone at half cost when one operand suffices.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/perfect-shuffle/

Concept `perfect-shuffle`, type technique.

# Perfect shuffle and the zipper function x zip y

Interleaving the bits of two numbers (x zip y), useful for 2-dimensional data; done in d-1 delta-swaps on a 2^d-bit register, undone at half cost when one operand suffices.

- **Record**: `perfect-shuffle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/perfect-shuffle.toml))
- **Type**: technique
- **Aliases**: zipper function, bit interleaving, x ‡ y

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/magic-masks/) | (observed) | pf1a p.16 eq. (77) and the unshuffle recurrence ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| → specialises | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.16 (d-1 swaps instead of 2d-1) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| → specialises | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.16 (extracting y is the case chi = mu0) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.16 (unshuffle as special case) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/mor-mxor-instructions/) | (observed) | pf1a p.50 eq. (178) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/oeis/) | [`A000695`](https://oeis.org/A000695) | related | (provisional) | OEIS A000695 name read 2026-12-04: 'Moser-de Bruijn sequence: sums of distinct powers of 4.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) | related | (provisional) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/wikidata/) | [`Q135766`](https://www.wikidata.org/wiki/Q135766) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Z-order curve' is about Q135766 ('Z-order curve') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/wikipedia/) | [`en:Z-order_curve`](https://en.wikipedia.org/wiki/Z-order_curve) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/wikidata/) | [`Q28405345`](https://www.wikidata.org/wiki/Q28405345) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Moser–de Bruijn sequence' is about Q28405345 ('Moser–De Bruijn sequence') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/wikipedia/) | [`en:Moser–de_Bruijn_sequence`](https://en.wikipedia.org/wiki/Moser–de_Bruijn_sequence) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
