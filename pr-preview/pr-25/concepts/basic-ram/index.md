# Basic RAM (abstract reduced-instruction-set computer)

> An idealised reduced-instruction-set machine with n-bit registers, 2^m memory words, variable shifts, branches and precomputed tables, under which the chain lower bounds still hold.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/basic-ram/

Concept `basic-ram`, type machine.

# Basic RAM (abstract reduced-instruction-set computer)

An idealised reduced-instruction-set machine with n-bit registers, 2^m memory words, variable shifts, branches and precomputed tables, under which the chain lower bounds still hold.

- **Record**: `basic-ram` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/basic-ram.toml))
- **Type**: machine
- **Aliases**: basic n-bit RAM, word RAM model (as defined in 7.1.3)

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → generalises | [2-adic chains and n-bit broadword chains](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/broadword-chain/) | (observed) | pf1a p.26 (goes beyond chains: branches, tables) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Theorem 7.1.3P′ (bit reversal on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/theorem-7-1-3p-prime/) | (observed) | pf1a p.27 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/concepts/theorem-7-1-3r-prime/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/msc2020/) | [`68Q06`](https://zbmath.org/classification/?q=cc%3A68Q06) | related | (provisional) | code and label 'Networks and circuits as models of computation; circuit complexity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/acm-ccs-2012/) | `10003752.10003753.10010622` | related | (provisional) | concept 'Theory of computation → Models of computation → Abstract machines' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/wikidata/) | [`Q48970419`](https://www.wikidata.org/wiki/Q48970419) | close match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Word RAM' is about Q48970419 ('Word RAM') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-25/classifications/wikipedia/) | [`en:Word_RAM`](https://en.wikipedia.org/wiki/Word_RAM) | close match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
