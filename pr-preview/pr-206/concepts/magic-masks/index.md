# Magic masks mu_k

> The 2-adic constants mu_k = -1/(2^(2^k)+1), alternating runs of 2^k zeros and ones, which drive every divide-and-conquer bit method of the section.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/magic-masks/

Concept `magic-masks`, type mathematical-object.

# Magic masks mu_k

The 2-adic constants mu_k = -1/(2^(2^k)+1), alternating runs of 2^k zeros and ones, which drive every divide-and-conquer bit method of the section.

- **Record**: `magic-masks` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/magic-masks.toml))
- **Type**: mathematical-object
- **Aliases**: mu_k, mu_{d,k}

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 9 (draft pagination); observed): The 2-adic constants mu_k = -1/(2^(2^k) + 1): mu0 = (...010101)_2 = -1/3, mu1 = (...00110011)_2 = -1/5, mu2 = (...0000111100001111)_2 = -1/17, i.e. alternating blocks of 2^k zeros and 2^k ones starting with ones at the right (pf1a p.9, eq. (47)); (2^(2^k)+1) mu_k = -1 explains the period. On a 2^d-bit machine use mu_{d,k} = (2^(2^d) - 1)/(2^(2^k) + 1) for 0 \<= k \< d (eq. (48)); for 64 bits #5555..., #3333..., #0f0f..., #00ff..., #0000ffff..., #00000000ffffffff.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.9

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 16 (draft pagination); observed): Operative role: the shared constants of every divide-and-conquer bit method in the section: rho (49)-(50), sideways addition (62), bit reversal (65), unshuffling (p.16), Brodal's lambda (Algorithm B), negaFibonacci successor (149).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.16

### Results

- **formula** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/), p. 16 (draft pagination); observed): They are the truth tables of the projection functions x_{d-k} (7.1.2-(7)); for x = 2^j, \[x & mu_k = 0\] equals bit k of j (eq. (49)); mu_k zip mu_k = mu_{k+1} (p.16, eq. (77)).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz) p.16

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/pf1a/7.1.3/) |
| defined | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4f1/7.1.3/) |
| defined | v4a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/works/v4a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [2-adic integers (as the domain of bitwise arithmetic)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/two-adic-integers/) | (observed) | pf1a p.9 eq. (47) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/ruler-function/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/sideways-addition/) | (observed) | pf1a p.11 eq. (62) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| → applied-to | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bit-reversal/) | (observed) | pf1a p.12 eq. (65) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/algorithm-7-1-3b/) | (observed) | pf1a p.22 step B3 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/binary-logarithm-function/) | (observed) | pf1a p.22 eq. (96) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Arbitrary bit permutation by 2d-1 delta-swaps](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bit-permutation-by-delta-swaps/) | (observed) | pf1a p.56 exercise 51 (theta_k, theta^_k contained in mu_{d,k}) and p.80 answers 51-53 (masks written in mu form) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Bit reversal x^R](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/bit-reversal/) | (observed) | pf1a p.12 eq. (65) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [NegaFibonacci number system](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/negafibonacci-number-system/) | (observed) | pf1a p.37 eq. (149) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Perfect shuffle and the zipper function x zip y](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/perfect-shuffle/) | (observed) | pf1a p.16 eq. (77) and the unshuffle recurrence ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Permutation network P(2n) (Duguid-Le Corre / Benes)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/permutation-network/) | (observed) | pf1a p.56 exercise 51: column masks are submasks of mu_{d,k} ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/ruler-function/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways addition nu x (population count)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/concepts/sideways-addition/) | (observed) | pf1a p.11 eq. (62) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [printed-pf0-pf1-concept-locators](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/printed-pf0-pf1-concept-locators/) | `research/inventory/printed-pf0-pf1-concept-locators/` | 4  | 2 |
| [unit-concept-backfill: units' defines/uses and concepts' defined_in/occurs_in, made mutual](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/research/inventory/unit-concept-backfill/) | `research/inventory/unit-concept-backfill/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/classifications/msc2020/) | [`06E30`](https://zbmath.org/classification/?q=cc%3A06E30) Boolean functions | related | (observed) | code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf1a ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-206/sources/#src-fasc1a-ps-gz), sha256 9c86bfde…) p.9: the magic masks mu_k, constants of alternating blocks of 0s and 1s used by the bitwise divide-and-conquer methods; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-08, [`research/crosswalk/pf1a-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf1a-facets-second-reader)); first reading: code and label 'Boolean functions' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
