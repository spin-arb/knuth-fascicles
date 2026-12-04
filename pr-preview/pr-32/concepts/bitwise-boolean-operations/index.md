# Bitwise Boolean operations on integers

> AND, OR and XOR applied position by position to integers viewed as infinite two's-complement (2-adic) bit strings; every Boolean identity then holds for whole words, and complement links them to arithmetic by -x = ~x + 1.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/bitwise-boolean-operations/

Concept `bitwise-boolean-operations`, type mathematical-object.

# Bitwise Boolean operations on integers

AND, OR and XOR applied position by position to integers viewed as infinite two's-complement (2-adic) bit strings; every Boolean identity then holds for whole words, and complement links them to arithmetic by -x = ~x + 1.

- **Record**: `bitwise-boolean-operations` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bitwise-boolean-operations.toml))
- **Type**: mathematical-object
- **Aliases**: bitwise and/or/xor, bitwise operations

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf1a/7.1.3/) |
| uses (unit record) | pf5b [§7.2.2 Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf5b/7.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/two-adic-integers/) | (observed) | pf1a p.2 (operators defined on 2-adic numbers) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-1-3r/) | (observed) | pf1a p.28 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.16 eq. (79) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Branchless computation](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/branchless-computation/) | (observed) | pf1a p.49 eq. (174) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/broadword-chain/) | (observed) | pf1a p.23 eq. (99) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Delta-swap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/delta-swap/) | (observed) | pf1a p.13 eq. (69) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Moody-Hollis bitwise maximal-clique algorithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/moody-hollis-maximal-cliques/) | (observed) | pf1a exercise 132 p.62 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← specialised by | [Nim sum (bitwise exclusive or)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/nim-sum/) | (observed) | pf1a p.2 (x ^ y is called the nim sum) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Packing and unpacking of fields ('fractional precision')](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/packing-and-unpacking/) | (observed) | pf1a p.4 eq. (24) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Pixel algebra on bitmaps (one-pixel shifts and custering)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/pixel-algebra/) | (observed) | pf1a p.40 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/rightmost-bit-operations/) | (observed) | pf1a p.8 eqs. (33)-(35) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [SWAR: SIMD within a register](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/swar/) | (observed) | pf1a p.19 eq. (89) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) | related | (provisional) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) | broader external class | (provisional) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/acm-ccs-2012/) | `10010147.10010148.10010149.10010160` | related | (provisional) | concept 'Computing methodologies → Symbolic and algebraic manipulation → Symbolic and algebraic algorithms → Boolean algebra algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q879126`](https://www.wikidata.org/wiki/Q879126) | close match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Bitwise operation' is about Q879126 ('bitwise operation') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Bitwise_operation`](https://en.wikipedia.org/wiki/Bitwise_operation) | close match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
