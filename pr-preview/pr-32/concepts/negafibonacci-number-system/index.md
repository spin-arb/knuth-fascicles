# NegaFibonacci number system

> Every integer is uniquely a sum of non-consecutive negaFibonacci numbers F_{-k} = (-1)^(k-1) F_k; the resulting binary codes have 2-adic successor and predecessor formulas.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/negafibonacci-number-system/

Concept `negafibonacci-number-system`, type notation.

# NegaFibonacci number system

Every integer is uniquely a sum of non-consecutive negaFibonacci numbers F_{-k} = (-1)^(k-1) F_k; the resulting binary codes have 2-adic successor and predecessor formulas.

- **Record**: `negafibonacci-number-system` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/negafibonacci-number-system.toml))
- **Type**: notation
- **Aliases**: negaFibonacci codes, NegaFibonacci representation

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/magic-masks/) | (observed) | pf1a p.37 eq. (149) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/pentagrid/) | (observed) | pf1a p.38 eqs. (150)-(153) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/pentagrid/) | (observed) | pf1a p.38 eqs. (150)-(151) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A215022`](https://oeis.org/A215022) | exact match | (provisional) | OEIS A215022 name read 2026-12-04: 'NegaFibonacci representation code for n.'; match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A215023`](https://oeis.org/A215023) | close match | (provisional) | OEIS A215023 name read 2026-12-04: 'NegaFibonacci representation for -n.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`11A67`](https://zbmath.org/classification/?q=cc%3A11A67) | broader external class | (provisional) | code and label 'Other number representations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`11B39`](https://zbmath.org/classification/?q=cc%3A11B39) | related | (provisional) | code and label 'Fibonacci and Lucas numbers and polynomials and generalizations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q16254296`](https://www.wikidata.org/wiki/Q16254296) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Negafibonacci coding' is about Q16254296 ('NegaFibonacci coding') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Negafibonacci_coding`](https://en.wikipedia.org/wiki/Negafibonacci_coding) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
