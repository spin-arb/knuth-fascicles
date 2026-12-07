# Algorithm 7.2.2.8P (Perfect digital invariants)

> Search over digit multisets for perfect digital invariants (Knuth's related program BACK-PDI is on his programs page).

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2-8p/

Concept `algorithm-7-2-2-8p`, type algorithm.

# Algorithm 7.2.2.8P (Perfect digital invariants)

Search over digit multisets for perfect digital invariants (Knuth's related program BACK-PDI is on his programs page).

- **Record**: `algorithm-7-2-2-8p` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-8p.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf9b:7.2.2.8:alg-P` (no unit record yet) |
| defines (unit record) | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/works/pf9b/7.2.2.8/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → solves | [Perfect digital invariant (PDI)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/perfect-digital-invariant/) | (observed) | pf9b:7.2.2.8 p.13 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc9b-ps-gz)) |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/backtracking/) | (provisional) | pf9b p.12 margin index hints: backtrack algorithm |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |
| [oeis-facets-second-reader](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/research/crosswalk/oeis-facets-second-reader/) | `research/crosswalk/oeis-facets-second-reader/` | 3 observation, 1 operation | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`11A63`](https://zbmath.org/classification/?q=cc%3A11A63) Radix representation; digital problems | broader external class | (provisional) | code and label 'Radix representation; digital problems' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: finds perfect digital invariants, numbers x with pi_m x = x for the sum of mth powers of decimal digits (pf9b 7.2.2.8 p.11) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`68R05`](https://zbmath.org/classification/?q=cc%3A68R05) Combinatorics in computer science | related | (provisional) | code and label 'Combinatorics in computer science' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: backtrack over digit multisets (multicombinations), pf9b pp.11-12 |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/acm-ccs-2012/) | `10003752.10003809.10011254.10011255` | related | (provisional) | concept 'Theory of computation → Design and analysis of algorithms → Algorithm design techniques → Backtracking' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: pf9b p.12 calls it 'a nice backtrack algorithm' |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikidata/) | [`Q85792806`](https://www.wikidata.org/wiki/Q85792806) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Perfect digital invariant' is about Q85792806 ('perfect digital invariant') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the numbers the algorithm finds |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikipedia/) | `en:Perfect digital invariant` | related | (provisional) | article title confirmed as the enwiki sitelink of Q85792806 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q85792806 |
| [OEIS](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/oeis/) | [`A023052`](https://oeis.org/A023052) | related | (observed) | OEIS A023052 name read 2026-12-07: 'Perfect Digital Invariants: numbers that are the sum of some fixed power of their digits.' ([`research/crosswalk/facetless-first-placements/data/oeis/A023052.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/oeis/A023052.json)); pf9b p.11 prints 153, 370, 371, 407 (order 3) and 8208 (order 4) as perfect digital invariants; all are terms of A023052 (data/oeis/A023052.json); OEIS counts each number once across orders and lists Knuth's order-100 example only if within its terms (not checked); second reading 2026-12-07 ([`research/crosswalk/oeis-facets-second-reader/README.md`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/oeis-facets-second-reader/README.md)): 153, 370, 371, 407 and 8208 read on pf9b p.11 (fasc9b.ps.gz digest matches the registry) and all five are terms of A023052 in the oeisdata record |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
