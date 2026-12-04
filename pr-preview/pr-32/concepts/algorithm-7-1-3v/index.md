# Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)

> Schieber and Vishkin's constant-time nearest-common-ancestor queries after O(n) preprocessing, by mapping the forest into a sideways heap and combining a few bitwise operations on precomputed codes.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/algorithm-7-1-3v/

Concept `algorithm-7-1-3v`, type algorithm.

# Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)

Schieber and Vishkin's constant-time nearest-common-ancestor queries after O(n) preprocessing, by mapping the forest into a sideways heap and combining a few bitwise operations on precomputed codes.

- **Record**: `algorithm-7-1-3v` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-1-3v.toml))
- **Type**: algorithm
- **Aliases**: Algorithm V (7.1.3), Schieber-Vishkin algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/works/pf1a/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/nearest-common-ancestor-problem/) | (observed) | pf1a p.34 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → implements | [Sideways heap](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/sideways-heap/) | (observed) | pf1a p.33-35 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → implements | [Ruler function rho x](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/ruler-function/) | (observed) | pf1a p.35 step V2 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → implements | [Binary logarithm lambda x = floor(lg x)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/binary-logarithm-function/) | (observed) | pf1a p.35 step V1 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |
| → solves | [Range minimum query problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/concepts/range-minimum-query/) | (observed) | pf1a exercise 150 p.64; answer 150 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/msc2020/) | [`05C85`](https://zbmath.org/classification/?q=cc%3A05C85) | related | (provisional) | code and label 'Graph algorithms (graph-theoretic aspects)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/acm-ccs-2012/) | `10003752.10003809.10010031` | related | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Data structures design and analysis' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikidata/) | [`Q4312352`](https://www.wikidata.org/wiki/Q4312352) | broader external class | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Lowest common ancestor' is about Q4312352 ('lowest common ancestor') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-32/classifications/wikipedia/) | [`en:Lowest_common_ancestor`](https://en.wikipedia.org/wiki/Lowest_common_ancestor) | broader external class | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
