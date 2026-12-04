# Binary logarithm lambda x = floor(lg x)

> lambda x = floor(lg x), the position of the leftmost 1, computed by floating-point conversion, binary reduction, smearing or broadword methods; Lynch's test decides lambda x = lambda y in two operations.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/binary-logarithm-function/

Concept `binary-logarithm-function`, type mathematical-object.

# Binary logarithm lambda x = floor(lg x)

lambda x = floor(lg x), the position of the leftmost 1, computed by floating-point conversion, binary reduction, smearing or broadword methods; Lynch's test decides lambda x = lambda y in two operations.

- **Record**: `binary-logarithm-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/binary-logarithm-function.toml))
- **Type**: mathematical-object
- **Aliases**: lambda, floor lg, most significant bit position, clz complement

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf1a/7.1.3/), p. 10 (draft pagination); observed): lambda x = floor(lg x), the position of the leftmost 1, defined for positive integers (pf1a p.10; 4.6.3-(6)). Recurrence lambda 1 = 0, lambda(2x) = lambda(2x+1) = lambda(x) + 1 (eq. (54)). For a bit set X it gives max X.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz) p.10

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf1a/7.1.3/), p. 10 (draft pagination); observed): Computation: float and extract the exponent (MMIX FLOTU, SUB, SR; 6 cycles; eq. (55)); binary reduction on a 2^d-bit word: lambda += 2^k and x \>\>= 2^k whenever x \>\> 2^k != 0, k = d-1 down to 0, finishing with a 256-entry table (eq. (56)); isolate the leftmost 1 by smearing right y |= y \>\> 2^k (0 \<= k \< d) then y ^ (y \>\> 1) (eq. (57), Warren). Lynch's test (2006): for unsigned x, y, lambda x = lambda y iff x ^ y \<= x & y (eq. (58)). Broadword: Fredman-Willard O(1) with multiplications (eq. (95)); Brodal's multiplication-free O(log log n) Algorithm B, based on lambda x = \[lambda x = lambda(x & ~mu0)\] + 2\[lambda x = lambda(x & ~mu1)\] + ... (eq. (96)); Algorithm K (answer 110) computes 1 \<\< lambda x in O(log log n) constant-shift steps.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz) p.10, p.11, p.2, p.22

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf1a/7.1.3/), p. 11 (draft pagination); observed): Lower bound: more than lg d nonshift steps when n = d 2^d \> 2 (Corollary L). No two-operation analogue of x & -x exists for the leftmost 1 (p.11).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz) p.11

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/magic-masks/) | (observed) | pf1a p.22 eq. (96) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz)) |
| → variant-of | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/ruler-function/) | (provisional) | judgement: dual function (leftmost versus rightmost 1), p.10 |
| ← solved by | [Algorithm 7.1.3B (Binary logarithm, Brodal)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/algorithm-7-1-3b/) | (observed) | pf1a p.22 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.35 step V1 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Corollary 7.1.3L (binary logarithm needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/corollary-7-1-3l/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz)) |
| ← solved by | [Fredman-Willard constant-step binary logarithm](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/fredman-willard-msb/) | (observed) | pf1a p.22 eq. (95) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/sideways-heap/) | (observed) | pf1a p.33 eq. (138) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/concepts/zero-byte-test/) | (observed) | pf1a p.20 (lambda t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/oeis/) | [`A000523`](https://oeis.org/A000523) | exact match | (provisional) | OEIS A000523 name read 2026-12-04: 'a(n) = floor(log_2(n)).'; match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/oeis/) | [`A053644`](https://oeis.org/A053644) | related | (provisional) | OEIS A053644 name read 2026-12-04: 'Most significant bit of n, msb(n); largest power of 2 less than or equal to n; write n in binary and change all but the first digit to zero.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) | related | (provisional) | code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/wikidata/) | [`Q5449888`](https://www.wikidata.org/wiki/Q5449888) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Find first set' is about Q5449888 ('find first set and related operations') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/wikipedia/) | [`en:Find_first_set`](https://en.wikipedia.org/wiki/Find_first_set) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/wikidata/) | [`Q581168`](https://www.wikidata.org/wiki/Q581168) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Binary logarithm' is about Q581168 ('binary logarithm') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-42/classifications/wikipedia/) | [`en:Binary_logarithm`](https://en.wikipedia.org/wiki/Binary_logarithm) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
