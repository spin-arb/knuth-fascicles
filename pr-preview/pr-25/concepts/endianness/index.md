# Big-endian and little-endian conventions

> Big-endian versus little-endian placement of items in words and memory; the little-endian reading makes packed bit tables equal simple sums such as sum 2^k [2k+1 is prime].

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/endianness/

Concept `endianness`, type notation.

# Big-endian and little-endian conventions

Big-endian versus little-endian placement of items in words and memory; the little-endian reading makes packed bit tables equal simple sums such as sum 2^k [2k+1 is prime].

- **Record**: `endianness` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/endianness.toml))
- **Type**: notation
- **Aliases**: byte order, big-endian, little-endian

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Packing and unpacking of fields ('fractional precision')](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/packing-and-unpacking/) | (observed) | pf1a pp.5-7 eqs. (25)-(31) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Packing and unpacking of fields ('fractional precision')](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/packing-and-unpacking/) | (observed) | pf1a p.5-6 (P versus Q tables) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68M07`](https://zbmath.org/classification/?q=cc%3A68M07) | related | (provisional) | code and label 'Mathematical problems of computer architecture' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/wikidata/) | [`Q339338`](https://www.wikidata.org/wiki/Q339338) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Endianness' is about Q339338 ('endianness') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/wikipedia/) | [`en:Endianness`](https://en.wikipedia.org/wiki/Endianness) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
