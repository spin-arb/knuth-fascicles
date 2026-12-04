# SWAR: SIMD within a register

> SIMD within a register: arithmetic, averages and comparisons on all bytes of a word at once, with high-bit masks preventing carries from crossing fields.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/swar/

Concept `swar`, type technique.

# SWAR: SIMD within a register

SIMD within a register: arithmetic, averages and comparisons on all bytes of a word at once, with high-bit masks preventing carries from crossing fields.

- **Record**: `swar` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/swar.toml))
- **Type**: technique
- **Aliases**: SIMD within a register, multibyte techniques, parallel processing of subwords

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/zero-byte-test/) | (observed) | pf1a p.20 eqs. (90)-(92) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → requires | [Bitwise Boolean operations on integers](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/bitwise-boolean-operations/) | (observed) | pf1a p.19 eq. (89) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-1-3b/) | (provisional) | judgement: step B4 is a field-parallel comparison (p.22) |
| ← generalised by | [Broadword computing](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/broadword-computing/) | (provisional) | judgement: SWAR is the byte-field case of broadword thinking (pp.19-21) |
| ← specialised by | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/zero-byte-test/) | (observed) | pf1a p.20 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`68W10`](https://zbmath.org/classification/?q=cc%3A68W10) | related | (provisional) | code and label 'Parallel algorithms in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/acm-ccs-2012/) | `10003752.10003809.10010170` | related | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Parallel algorithms' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q3460296`](https://www.wikidata.org/wiki/Q3460296) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'SWAR' is about Q3460296 ('SWAR') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:SWAR`](https://en.wikipedia.org/wiki/SWAR) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
