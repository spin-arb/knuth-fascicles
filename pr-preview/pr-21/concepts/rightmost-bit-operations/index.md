# Rightmost-bit operations (x & (x-1), x & -x and relatives)

> Two-operation formulas such as x & (x-1) and x & -x that remove, extract or smear the rightmost 1 bit of any 2-adic integer, derived from the shapes of x, ~x, x-1 and -x.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/rightmost-bit-operations/

Concept `rightmost-bit-operations`, type technique.

# Rightmost-bit operations (x & (x-1), x & -x and relatives)

Two-operation formulas such as x & (x-1) and x & -x that remove, extract or smear the rightmost 1 bit of any 2-adic integer, derived from the shapes of x, ~x, x-1 and -x.

- **Record**: `rightmost-bit-operations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/rightmost-bit-operations.toml))
- **Type**: technique
- **Aliases**: lowest set bit, x & -x

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.8 eqs. (33)-(35) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/ruler-function/) | (observed) | pf1a p.8-9 (x & -x then identify the bit) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Gosper's hack](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/gospers-hack/) | (observed) | pf1a exercise 20 (u = x & -x) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/ruler-function/) | (observed) | pf1a p.9 eq. (37) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/sideways-addition/) | (observed) | pf1a p.12 eq. (63) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Submask and subcube enumeration](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/concepts/submask-enumeration/) | (observed) | pf1a p.18 (first step equals (37)) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/oeis/) | [`A006519`](https://oeis.org/A006519) | related | (provisional) | OEIS A006519 name read 2026-12-04: 'Highest power of 2 dividing n.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikidata/) | [`Q540627`](https://www.wikidata.org/wiki/Q540627) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Bit manipulation' is about Q540627 ('Bit manipulation') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-21/classifications/wikipedia/) | [`en:Bit_manipulation`](https://en.wikipedia.org/wiki/Bit_manipulation) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
