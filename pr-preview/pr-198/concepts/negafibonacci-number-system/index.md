# NegaFibonacci number system

> Every integer is uniquely a sum of non-consecutive negaFibonacci numbers F_{-k} = (-1)^(k-1) F_k; the resulting binary codes have 2-adic successor and predecessor formulas.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/negafibonacci-number-system/

Concept `negafibonacci-number-system`, type notation.

# NegaFibonacci number system

Every integer is uniquely a sum of non-consecutive negaFibonacci numbers F_{-k} = (-1)^(k-1) F_k; the resulting binary codes have 2-adic successor and predecessor formulas.

- **Record**: `negafibonacci-number-system` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/negafibonacci-number-system.toml))
- **Type**: notation
- **Aliases**: negaFibonacci codes, NegaFibonacci representation

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 36 (draft pagination); observed): NegaFibonacci numbers F_{-n} = (-1)^(n-1) F_n: F_{-1} = 1, F_{-2} = -1, F_{-3} = 2, F_{-4} = -3, ... (pf1a p.36, eq. (145)). Every integer, positive, negative or zero, has a unique representation as a sum of distinct negaFibonacci numbers F_{-k} (k \>= 1) with no two consecutive indices (eq. (147); e.g. 4 = F_{-5} + F_{-2}); compare the Zeckendorf (Fibonacci) system for nonnegative integers (eq. (146), exercise 1.2.8-34).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz) p.36
- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 37 (draft pagination); observed): Code: binary string alpha = ...a3 a2 a1 with N(alpha) = sum a_k F_{-k}, no two adjacent 1s; table of codes for -14..+15 on p.37 (e.g. 1 = 1, 2 = 100, 4 = 10010, -1 = 10, -2 = 1001). The sign is read from the parity of the code's length (odd length: positive), as in negadecimal.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz) p.37

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/), p. 37 (draft pagination); observed): Predecessor and successor by local rewriting rules (eq. (148), exercise 157) or by ten 2-adic steps on x = (alpha)_2: y = x ^ ~mu0; z = y ^ (y -/+ 1); z = z | (x & (z \<\< 1)); w = x ^ z ^ ((z + 1) \>\> 2) gives the code of the predecessor (with y - 1) or successor (with y + 1) (eq. (149)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz) p.37

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/magic-masks/) | (observed) | pf1a p.37 eq. (149) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/pentagrid/) | (observed) | pf1a p.38 eqs. (150)-(153) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Pentagrid (right-angled pentagon tiling of the hyperbolic plane)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/concepts/pentagrid/) | (observed) | pf1a p.38 eqs. (150)-(151) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/oeis/) | [`A215022`](https://oeis.org/A215022) | exact match | (observed) | OEIS A215022 name 'NegaFibonacci representation code for n.' read 2026-12-08 (oeis.org JSON); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.36: A215022 lists the negaFibonacci representation codes of n >= 0, the system's values on the nonnegative integers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A215022 name read 2026-12-04: 'NegaFibonacci representation code for n.'; match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/oeis/) | [`A215023`](https://oeis.org/A215023) | close match | (observed) | OEIS A215023 name 'NegaFibonacci representation for -n.' read 2026-12-08 (oeis.org JSON); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.36: A215023 lists the representations of the negative integers -n; the system on pp.36-37 represents every integer, so the entry is one half of it (closeMatch, as recorded); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A215023 name read 2026-12-04: 'NegaFibonacci representation for -n.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`11A67`](https://zbmath.org/classification/?q=cc%3A11A67) Other number representations | broader external class | (observed) | code and label 'Other number representations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.36, p.37: the negaFibonacci number system, representing every integer by non-consecutive negaFibonacci numbers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Other number representations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/msc2020/) | [`11B39`](https://zbmath.org/classification/?q=cc%3A11B39) Fibonacci and Lucas numbers and polynomials and generalizations | related | (observed) | code and label 'Fibonacci and Lucas numbers and polynomials and generalizations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.36, p.37: the negaFibonacci number system, representing every integer by non-consecutive negaFibonacci numbers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Fibonacci and Lucas numbers and polynomials and generalizations' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikidata/) | [`Q16254296`](https://www.wikidata.org/wiki/Q16254296) | exact match | (observed) | item Q16254296 'NegaFibonacci coding', enwiki sitelink 'Negafibonacci coding', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.36, p.37: the negaFibonacci number system, representing every integer by non-consecutive negaFibonacci numbers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Negafibonacci coding' is about Q16254296 ('NegaFibonacci coding') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/classifications/wikipedia/) | [`en:Negafibonacci_coding`](https://en.wikipedia.org/wiki/Negafibonacci_coding) | exact match | (observed) | 'Negafibonacci coding' is the enwiki sitelink of Q16254296 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-198/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.36, p.37: the negaFibonacci number system, representing every integer by non-consecutive negaFibonacci numbers; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
