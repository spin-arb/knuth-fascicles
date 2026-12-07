# NegaFibonacci number system

> Every integer is uniquely a sum of non-consecutive negaFibonacci numbers F_{-k} = (-1)^(k-1) F_k; the resulting binary codes have 2-adic successor and predecessor formulas.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/negafibonacci-number-system/

Concept `negafibonacci-number-system`, type notation.

# NegaFibonacci number system

Every integer is uniquely a sum of non-consecutive negaFibonacci numbers F_{-k} = (-1)^(k-1) F_k; the resulting binary codes have 2-adic successor and predecessor formulas.

- **Record**: `negafibonacci-number-system` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/negafibonacci-number-system.toml))
- **Type**: notation
- **Aliases**: negaFibonacci codes, NegaFibonacci representation

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf1a/7.1.3/), p. 36 (draft pagination); observed): NegaFibonacci numbers F_{-n} = (-1)^(n-1) F_n: F_{-1} = 1, F_{-2} = -1, F_{-3} = 2, F_{-4} = -3, ... (pf1a p.36, eq. (145)). Every integer, positive, negative or zero, has a unique representation as a sum of distinct negaFibonacci numbers F_{-k} (k \>= 1) with no two consecutive indices (eq. (147); e.g. 4 = F_{-5} + F_{-2}); compare the Zeckendorf (Fibonacci) system for nonnegative integers (eq. (146), exercise 1.2.8-34).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc1a-ps-gz) p.36
- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf1a/7.1.3/), p. 37 (draft pagination); observed): Code: binary string alpha = ...a3 a2 a1 with N(alpha) = sum a_k F_{-k}, no two adjacent 1s; table of codes for -14..+15 on p.37 (e.g. 1 = 1, 2 = 100, 4 = 10010, -1 = 10, -2 = 1001). The sign is read from the parity of the code's length (odd length: positive), as in negadecimal.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc1a-ps-gz) p.37

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf1a/7.1.3/), p. 37 (draft pagination); observed): Predecessor and successor by local rewriting rules (eq. (148), exercise 157) or by ten 2-adic steps on x = (alpha)_2: y = x ^ ~mu0; z = y ^ (y -/+ 1); z = z | (x & (z \<\< 1)); w = x ^ z ^ ((z + 1) \>\> 2) gives the code of the predecessor (with y - 1) or successor (with y + 1) (eq. (149)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc1a-ps-gz) p.37

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/magic-masks/) | (observed) | pf1a p.37 eq. (149) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/pentagrid/) | (observed) | pf1a p.38 eqs. (150)-(153) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/concepts/pentagrid/) | (observed) | pf1a p.38 eqs. (150)-(151) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/oeis/) | [`A215022`](https://oeis.org/A215022) | exact match | (provisional) | OEIS A215022 name read 2026-12-04: 'NegaFibonacci representation code for n.'; match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/oeis/) | [`A215023`](https://oeis.org/A215023) | close match | (provisional) | OEIS A215023 name read 2026-12-04: 'NegaFibonacci representation for -n.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/msc2020/) | [`11A67`](https://zbmath.org/classification/?q=cc%3A11A67) Other number representations | broader external class | (provisional) | code and label 'Other number representations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/msc2020/) | [`11B39`](https://zbmath.org/classification/?q=cc%3A11B39) Fibonacci and Lucas numbers and polynomials and generalizations | related | (provisional) | code and label 'Fibonacci and Lucas numbers and polynomials and generalizations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/wikidata/) | [`Q16254296`](https://www.wikidata.org/wiki/Q16254296) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Negafibonacci coding' is about Q16254296 ('NegaFibonacci coding') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-108/classifications/wikipedia/) | [`en:Negafibonacci_coding`](https://en.wikipedia.org/wiki/Negafibonacci_coding) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
