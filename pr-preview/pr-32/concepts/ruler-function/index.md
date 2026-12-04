# Ruler function rho x

> rho x, the number of trailing zeros of x (largest k with 2^k dividing x), with its recurrences, its link to sideways addition and three computation methods; needs Omega(log log n) broadword steps.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/ruler-function/

Concept `ruler-function`, type mathematical-object.

# Ruler function rho x

rho x, the number of trailing zeros of x (largest k with 2^k dividing x), with its recurrences, its link to sideways addition and three computation methods; needs Omega(log log n) broadword steps.

- **Record**: `ruler-function` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/ruler-function.toml))
- **Type**: mathematical-object
- **Aliases**: rho, trailing zero count, 2-adic valuation, binary valuation, ctz

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/magic-masks/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → requires | [de Bruijn cycle](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/de-bruijn-cycle/) | (observed) | pf1a p.10 eq. (52) (exercise 2.3.4.2-23) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → requires | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/rightmost-bit-operations/) | (observed) | pf1a p.9 eq. (37) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3R (Reachability via bit sets)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-1-3r/) | (observed) | pf1a p.28 Program R (u = rho t via SADD) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← implemented by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-1-3v/) | (observed) | pf1a p.35 step V2 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← has variant | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/binary-logarithm-function/) | (provisional) | judgement: dual function (leftmost versus rightmost 1), p.10 |
| ← approached by | [Magic masks mu_k](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/magic-masks/) | (observed) | pf1a p.9 eq. (49) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Navigation pile](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/navigation-pile/) | (observed) | pf1a p.35 (pointer j needs rho j bits) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← approached by | [Rightmost-bit operations (x & (x-1), x & -x and relatives)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/rightmost-bit-operations/) | (observed) | pf1a p.8-9 (x & -x then identify the bit) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/sideways-heap/) | (observed) | pf1a p.32-33 eqs. (134)-(137) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Theorem 7.1.3R′ (ruler function on a basic RAM)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/theorem-7-1-3r-prime/) | (observed) | pf1a p.26 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← analysed by | [Theorem 7.1.3R (ruler function needs Omega(log log n) steps)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/theorem-7-1-3r/) | (observed) | pf1a p.25 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| ← required by | [Zero-byte test (Mycroft)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/zero-byte-test/) | (observed) | pf1a p.20 (rho t = 8j + 7) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A007814`](https://oeis.org/A007814) | exact match | (provisional) | OEIS A007814 name read 2026-12-04: 'Exponent of highest power of 2 dividing n, a.k.a. the binary carry sequence, the ruler sequence, or the 2-adic valuation of n.'; match strength is a judgement |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/oeis/) | [`A001511`](https://oeis.org/A001511) | close match | (provisional) | OEIS A001511 name read 2026-12-04: 'The ruler function: exponent of the highest power of 2 dividing 2n. Equivalently, the 2-adic valuation of 2n.'; match strength is a judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) | related | (provisional) | code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q5449888`](https://www.wikidata.org/wiki/Q5449888) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Find first set' is about Q5449888 ('find first set and related operations') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Find_first_set`](https://en.wikipedia.org/wiki/Find_first_set) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
