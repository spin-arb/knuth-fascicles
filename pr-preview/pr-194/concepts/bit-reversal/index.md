# Bit reversal x^R

> Reversing the bits of a word by divide-and-conquer swaps with magic masks, by fewer delta-swaps, by two MMIX MOR instructions or by Schroeppel's multiplications; needs Omega(log n) broadword steps.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/bit-reversal/

Concept `bit-reversal`, type technique.

# Bit reversal x^R

Reversing the bits of a word by divide-and-conquer swaps with magic masks, by fewer delta-swaps, by two MMIX MOR instructions or by Schroeppel's multiplications; needs Omega(log n) broadword steps.

- **Record**: `bit-reversal` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/bit-reversal.toml))
- **Type**: technique
- **Aliases**: x^R, bit reverse, mirror image of a word

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/), p. 12 (draft pagination); observed): x^R is the left-right mirror image of a fixed-width word (pf1a p.12). Divide and conquer, since (xy)^R = y^R x^R: swap adjacent bits, then 2-bit 'nyps', nybbles, bytes, ... halves; each stage is (x \>\> 2^k) & mu_k together with (x & mu_k) \<\< 2^k, then OR; six stages for 64 bits (eq. (64)-(65); Strachey 1961 foresaw it, Baumgart 1973 ternary variant (exercise 49), mature form Warren 2002).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz) p.12

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/), p. 13 (draft pagination); observed): Fewer operations with delta-swaps: one 1-swap, then delta-swaps at distances 4, 8, 20 with special masks, then a 34/30 rotation (eq. (70)), saving two of the bitwise operations of (65).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz) p.13, p.12
- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/), p. 12 (draft pagination); observed): MMIX: two MOR instructions with the constant #0102040810204080 reverse the bytes, then the bits within bytes (eq. (66)). With multiplication: Schroeppel's HAKMEM 167 computes g-bit reversal for n = g^2 with two multiplications (eq. (104)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz) p.12, p.26

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/), p. 12 (draft pagination); observed): Lower bounds: at least floor((1/3) lg g) nonshift steps in an n-bit broadword chain (Theorem P), similarly on a basic RAM (Theorem P'). Hence Omega(log n) for general bit permutation.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz) p.12

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/magic-masks/) | (observed) | pf1a p.12 eq. (65) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| → implements | [Delta-swap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/delta-swap/) | (observed) | pf1a p.13 eq. (70) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| → specialises | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/bit-permutation-by-delta-swaps/) | (provisional) | judgement: reversal is one particular bit permutation (p.13); second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader), p.12, p.13: kept provisional: p.13 says the reversal methods 'can be extended' to arbitrary bit permutations, but this record also covers reversal by MOR and by multiplications, so it is not a strict special case of the delta-swap technique |
| ← required by | [Corollary 7.1.3M (multiplication by constants needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/corollary-7-1-3m/) | (observed) | pf1a p.26 eq. (104) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/magic-masks/) | (observed) | pf1a p.12 eq. (65) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [MMIX MOR and MXOR (8x8 Boolean matrix multiplication)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/mor-mxor-instructions/) | (observed) | pf1a p.12 eq. (66) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Theorem 7.1.3P′ (bit reversal on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-1-3p-prime/) | (observed) | pf1a p.27 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Theorem 7.1.3P (bit reversal needs Omega(log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/concepts/theorem-7-1-3p/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-facets-second-reader: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/crosswalk/pf1a-facets-second-reader/) | `research/crosswalk/pf1a-facets-second-reader/` | 5 observation | 5 |
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/oeis/) | [`A030101`](https://oeis.org/A030101) | related | (observed) | OEIS A030101 name 'a(n) is the number produced when n is converted to binary digits, the binary digits are reversed and then converted back into a decimal number.' read 2026-12-08 (oeis.org JSON); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.12, p.13: reversing the bits of a word, x^R, by divide-and-conquer swaps and by delta-swaps (p.13 'an astonishing way to reverse 64 bits'); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: OEIS A030101 name read 2026-12-04: 'a(n) is the number produced when n is converted to binary digits, the binary digits are reversed and then converted back into a decimal number.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/msc2020/) | [`68W01`](https://zbmath.org/classification/?q=cc%3A68W01) General topics in the theory of algorithms | broader external class | (observed) | code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.12, p.13: reversing the bits of a word, x^R, by divide-and-conquer swaps and by delta-swaps (p.13 'an astonishing way to reverse 64 bits'); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'General topics in the theory of algorithms' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikidata/) | [`Q4918660`](https://www.wikidata.org/wiki/Q4918660) | related | (observed) | item Q4918660 'bit-reversal permutation', enwiki sitelink 'Bit-reversal permutation', read in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.12, p.13: reversing the bits of a word, x^R, by divide-and-conquer swaps and by delta-swaps (p.13 'an astonishing way to reverse 64 bits'); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: Wikidata Query Service 2026-12-04: the English Wikipedia article 'Bit-reversal permutation' is about Q4918660 ('bit-reversal permutation') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/classifications/wikipedia/) | [`en:Bit-reversal_permutation`](https://en.wikipedia.org/wiki/Bit-reversal_permutation) | related | (observed) | 'Bit-reversal permutation' is the enwiki sitelink of Q4918660 in the Wikidata wbgetentities answer of 2026-12-08 ([`research/crosswalk/pf1a-facets-second-reader/data/wd-0.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader/data/wd-0.json)) (the Wikipedia API refused this run); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-194/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.12, p.13: reversing the bits of a word, x^R, by divide-and-conquer swaps and by delta-swaps (p.13 'an astonishing way to reverse 64 bits'); match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
