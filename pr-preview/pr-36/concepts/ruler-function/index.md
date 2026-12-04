# Ruler function rho x

> rho x, the number of trailing zeros of x (largest k with 2^k dividing x), with its recurrences, its link to sideways addition and three computation methods; needs Omega(log log n) broadword steps.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/ruler-function/

Concept `ruler-function`, type mathematical-object.

# Ruler function rho x

rho x, the number of trailing zeros of x (largest k with 2^k dividing x), with its recurrences, its link to sideways addition and three computation methods; needs Omega(log log n) broadword steps.

- **Record**: `ruler-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ruler-function.toml))
- **Type**: mathematical-object
- **Aliases**: rho, trailing zero count, 2-adic valuation, binary valuation, ctz

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/7.1.3/), p. 8 (draft pagination); observed): rho x = number of trailing zeros = largest k with 2^k dividing x (x != 0); rho 0 = infinity (pf1a p.8). Recurrence rho(2x+1) = 0, rho(2x) = rho(x) + 1 (eq. (44)); rho(x - y) = rho(x ^ y) (eq. (45)); with sideways addition rho x = 1 + nu(x-1) - nu x, hence sum_{1\<=k\<=n} rho k = n - nu n (p.11, eq. (61)). Dual of lambda (leftmost 1). For a bit set X, rho gives min X.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz) p.8, p.11

### How it works

- **method** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/7.1.3/), p. 9 (draft pagination); observed): Computation (p.9-10): (a) MMIX two instructions SUBU t,x,1; SADD rho,t,x (Dallos; popcount of ~x & (x-1)) (eq. (46)); (b) with y = x & -x, binary search with magic masks: rho x = \[y & mu0 = 0\] + 2\[y & mu1 = 0\] + 4\[y & mu2 = 0\] + ... (eq. (49)), 2^d-bit version in d conditional sets, MMIX (50) or a short table finish (51); (c) de Bruijn multiplication: decode\[((a\*y) mod 2^64) \>\> 58\] with a 64-bit de Bruijn-cycle constant a (e.g. Martin's #03f79d71b4ca8b09) and a 64-byte decode table (eqs. (52)-(53); Lauter 1997, Leiserson-Prokop-Randall, Seal 1994). Anomaly at x = 0 needs correction (exercise 30). Also via Lynch's lambda test and broadword methods.
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz) p.9-10

### Results

- **theorem** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/) [§7.1.3](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/7.1.3/), p. 8 (draft pagination); observed): Lower bounds: more than lg d nonshift steps in an n-bit broadword chain when n = d 2^d (Theorem R); at least lg lg n - e steps on a basic RAM with memory n^(1-2^-e) (Theorem R').
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz) p.8

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/magic-masks/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| → requires | [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/de-bruijn-cycle/) | (observed) | pf1a p.10 eq. (52) (exercise 2.3.4.2-23) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| → requires | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/rightmost-bit-operations/) | (observed) | pf1a p.9 eq. (37) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/algorithm-7-1-3r/) | (observed) | pf1a p.28 Program R (u = rho t via SADD) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.35 step V2 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← has variant | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/binary-logarithm-function/) | (provisional) | judgement: dual function (leftmost versus rightmost 1), p.10 |
| ← approached by | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/magic-masks/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Navigation pile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/navigation-pile/) | (observed) | pf1a p.35 (pointer j needs rho j bits) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/rightmost-bit-operations/) | (observed) | pf1a p.8-9 (x & -x then identify the bit) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/sideways-heap/) | (observed) | pf1a p.32-33 eqs. (134)-(137) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/theorem-7-1-3r-prime/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/theorem-7-1-3r/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/concepts/zero-byte-test/) | (observed) | pf1a p.20 (rho t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/oeis/) | [`A007814`](https://oeis.org/A007814) | exact match | (provisional) | OEIS A007814 name read 2026-12-04: 'Exponent of highest power of 2 dividing n, a.k.a. the binary carry sequence, the ruler sequence, or the 2-adic valuation of n.'; match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/oeis/) | [`A001511`](https://oeis.org/A001511) | close match | (provisional) | OEIS A001511 name read 2026-12-04: 'The ruler function: exponent of the highest power of 2 dividing 2n. Equivalently, the 2-adic valuation of 2n.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) | related | (provisional) | code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/wikidata/) | [`Q5449888`](https://www.wikidata.org/wiki/Q5449888) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Find first set' is about Q5449888 ('find first set and related operations') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-36/classifications/wikipedia/) | [`en:Find_first_set`](https://en.wikipedia.org/wiki/Find_first_set) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
