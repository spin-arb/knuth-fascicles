# Perfect shuffle and the zipper function x zip y

> Interleaving the bits of two numbers (x zip y), useful for 2-dimensional data; done in d-1 delta-swaps on a 2^d-bit register, undone at half cost when one operand suffices.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/perfect-shuffle/

Concept `perfect-shuffle`, type technique.

# Perfect shuffle and the zipper function x zip y

Interleaving the bits of two numbers (x zip y), useful for 2-dimensional data; done in d-1 delta-swaps on a 2^d-bit register, undone at half cost when one operand suffices.

- **Record**: `perfect-shuffle` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/perfect-shuffle.toml))
- **Type**: technique
- **Aliases**: zipper function, bit interleaving, x ‡ y

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/), p. 16 (draft pagination); observed): x zip y = (...x2 y2 x1 y1 x0 y0)_2 interleaves the bits of two 2-adic integers (pf1a p.16, eq. (76)). Small changes in x or y cause small changes in x zip y, which suits 2-dimensional data (exercise 86). mu_k zip mu_k = mu_{k+1} (eq. (77)). A perfect shuffle of a register holding x in its left half and y in its right half produces x zip y.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.16

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/), p. 16 (draft pagination); observed): 0 zip n spreads n's bits onto even positions: the sums of distinct powers of 4.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.16

### Cost and measurements

- **cost** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/), p. 16 (draft pagination); observed): Costs: d-1 delta-swaps shuffle a 2^d-bit register, in several ways (exercise 53); undoing them in reverse order unshuffles. To recover only y from z = x zip y, half the work: y = z & mu0, then y = (y + (y \>\> 2^(k-1))) & mu_k for k = 1..d-1 (p.16). With MMIX MOR and MUX: four MORs and a MUX, six cycles in all, against 30 cycles for five delta-swaps (p.50, eqs. (175)-(178); exercise 204).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz) p.16, p.50

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/magic-masks/) | (observed) | pf1a p.16 eq. (77) and the unshuffle recurrence ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| → specialises | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.16 (d-1 swaps instead of 2d-1) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| → specialises | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.16 (extracting y is the case chi = mu0) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| ← generalised by | [Bit extraction (compress) by delta-shifts](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/bit-extraction-by-delta-shifts/) | (observed) | pf1a p.16 (unshuffle as special case) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mor-mxor-instructions/) | (observed) | pf1a p.50 eq. (178) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/permutation-network/) | (observed) | pf1a p.80 answer 51(b): inner mask sequences combine by the zipper of (76) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Errata

Knuth's corrections that the inventory's structured errata rows attach to this concept, summarised in the inventory's own words; the corrections themselves are in his errata files.

| Erratum | Work | Where | Nature | Summary | Standing |
|---|---|---|---|---|---|
| [`all1-prepre.ps.gz:190`](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/errata/#all1-prepre-ps-gz-190) | [v1](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v1/) | p. 184, in exercise 29 | exercise | Exercise 29 replaces the doubling permutation modulo 2n+1 by the perfect shuffle of {1, ..., 2n}, which takes (1, ..., 2n) to (2, 4, ..., 2n, 1, 3, ..., 2n-1). | (observed) |

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/oeis/) | [`A000695`](https://oeis.org/A000695) | related | (observed) | OEIS A000695 name 'Moser-de Bruijn sequence: sums of distinct powers of 4.' read 2026-12-08 (oeis.org JSON); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.16: x zip 0 spreads the bits of x into even positions, giving exactly the sums of distinct powers of 4; association only; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A000695 name read 2026-12-04: 'Moser-de Bruijn sequence: sums of distinct powers of 4.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05A05`](https://zbmath.org/classification/?q=cc%3A05A05) Permutations, words, matrices | related | (observed) | code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.16: the zipper function x zip y interleaving the bits of x and y (perfect shuffle), useful for 2-dimensional data; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Permutations, words, matrices' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q135766`](https://www.wikidata.org/wiki/Q135766) | related | (observed) | item Q135766 'Z-order curve', enwiki sitelink 'Z-order curve', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.16: bit interleaving for 2-dimensional data is the Z-order (Morton) code; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Z-order curve' is about Q135766 ('Z-order curve') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Z-order_curve`](https://en.wikipedia.org/wiki/Z-order_curve) | related | (observed) | 'Z-order curve' is the enwiki sitelink of Q135766 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.16: bit interleaving for 2-dimensional data is the Z-order (Morton) code; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikidata/) | [`Q28405345`](https://www.wikidata.org/wiki/Q28405345) | related | (observed) | item Q28405345 'Moser–De Bruijn sequence', enwiki sitelink 'Moser–de Bruijn sequence', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.16: x zip 0 gives the Moser-de Bruijn numbers; association only; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Moser–de Bruijn sequence' is about Q28405345 ('Moser–De Bruijn sequence') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/wikipedia/) | [`en:Moser–de_Bruijn_sequence`](https://en.wikipedia.org/wiki/Moser–de_Bruijn_sequence) | related | (observed) | 'Moser–de Bruijn sequence' is the enwiki sitelink of Q28405345 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.16: x zip 0 gives the Moser-de Bruijn numbers; association only; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
