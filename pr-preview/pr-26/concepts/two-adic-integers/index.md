# 2-adic integers (as the domain of bitwise arithmetic)

> Infinite binary strings with leftward carries, the domain in which Section 7.1.3 defines its bitwise operators; a method is '2-adic' when it is correct at every precision.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/two-adic-integers/

Concept `two-adic-integers`, type mathematical-object.

# 2-adic integers (as the domain of bitwise arithmetic)

Infinite binary strings with leftward carries, the domain in which Section 7.1.3 defines its bitwise operators; a method is '2-adic' when it is correct at every precision.

- **Record**: `two-adic-integers` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/two-adic-integers.toml))
- **Type**: mathematical-object
- **Aliases**: infinite-precision two's complement, 2-adic method

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| ← required by | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.2 (operators defined on 2-adic numbers) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/concepts/magic-masks/) | (observed) | pf1a p.9 eq. (47) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`11E95`](https://zbmath.org/classification/?q=cc%3A11E95) | related | (provisional) | code and label '\(p\)-adic theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/msc2020/) | [`11D88`](https://zbmath.org/classification/?q=cc%3A11D88) | related | (provisional) | code and label '\(p\)-adic and power series fields' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/wikidata/) | [`Q311627`](https://www.wikidata.org/wiki/Q311627) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'P-adic number' is about Q311627 ('p-adic number') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-26/classifications/wikipedia/) | [`en:P-adic_number`](https://en.wikipedia.org/wiki/P-adic_number) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
