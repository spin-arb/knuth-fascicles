# Range minimum query problem

> Find the position of the minimum of any subarray A_i..A_j; solvable with nearest-common-ancestor queries on a Cartesian tree after O(n) preprocessing.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/range-minimum-query/

Concept `range-minimum-query`, type problem.

# Range minimum query problem

Find the position of the minimum of any subarray A_i..A_j; solvable with nearest-common-ancestor queries on a Cartesian tree after O(n) preprocessing.

- **Record**: `range-minimum-query` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/range-minimum-query.toml))
- **Type**: problem
- **Aliases**: RMQ

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf1a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf1a/) [§7.1.3, exercises](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf1a/7.1.3/exercises/), p. 64 (draft pagination); observed): Given A_1..A_n, determine k(i, j) with A_{k(i,j)} = min(A_i, ..., A_j) for any 1 \<= i \<= j \<= n (pf1a exercise 150 \[25\], p.64). Algorithm 7.1.3V answers it after O(n) preprocessing: build the binary search tree of the keys in order of increasing value (a Cartesian tree, Vuillemin 1980); then k(i, j) is the nearest common ancestor of i and j (answer 150, treating equal elements as pairs (A_j, j)). Conversely any RMQ algorithm solves NCA (exercise 151).
  Evidence: [fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz) p.64

## Where it is treated

| How | Section |
|---|---|
| defined | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/pf1a/7.1.3/) |
| defines (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → reduces-to | [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/nearest-common-ancestor-problem/) | (observed) | pf1a answer 150 (via Cartesian tree) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz)) |
| ← solved by | [Algorithm 7.1.3V (Nearest common ancestors, Schieber-Vishkin)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/algorithm-7-1-3v/) | (observed) | pf1a exercise 150 p.64; answer 150 ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz)) |
| ← reduced from | [Nearest common ancestor problem](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/concepts/nearest-common-ancestor-problem/) | (provisional) | pf1a exercise 151 p.64 (conversely RMQ solves NCA) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf1a-bitwise](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/research/inventory/pf1a-bitwise/) | `research/inventory/pf1a-bitwise/` | 6 observation, 3 next, 1 obstruction | 9 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/msc2020/) | [`68P05`](https://zbmath.org/classification/?q=cc%3A68P05) Data structures | related | (provisional) | code and label 'Data structures' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/msc2020/) | [`68P10`](https://zbmath.org/classification/?q=cc%3A68P10) Searching and sorting | related | (provisional) | code and label 'Searching and sorting' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-04); match strength is a classification judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/wikidata/) | [`Q2130898`](https://www.wikidata.org/wiki/Q2130898) | exact match | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Range minimum query' is about Q2130898 ('Range Minimum Query') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/wikipedia/) | [`en:Range_minimum_query`](https://en.wikipedia.org/wiki/Range_minimum_query) | exact match | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/wikidata/) | [`Q5047286`](https://www.wikidata.org/wiki/Q5047286) | related | (provisional) | Wikidata Query Service 2026-12-04: the English Wikipedia article 'Cartesian tree' is about Q5047286 ('Cartesian tree') ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-107/classifications/wikipedia/) | [`en:Cartesian_tree`](https://en.wikipedia.org/wiki/Cartesian_tree) | related | (provisional) | article title confirmed to exist by the same query ([`research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/inventory/pf1a-bitwise/data/wikidata-enwiki-titles-2026-12-04.json)); match strength is a judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
