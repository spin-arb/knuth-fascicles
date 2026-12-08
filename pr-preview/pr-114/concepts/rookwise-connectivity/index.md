# Rookwise connectivity

> Connectivity of a pixel set through edge-adjacent cells, as opposed to kingwise (diagonal) adjacency.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/rookwise-connectivity/

Concept `rookwise-connectivity`, type mathematical-object.

# Rookwise connectivity

Connectivity of a pixel set through edge-adjacent cells, as opposed to kingwise (diagonal) adjacency.

- **Record**: `rookwise-connectivity` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/rookwise-connectivity.toml))
- **Type**: mathematical-object
- **Aliases**: 4-connectivity

## Where it is treated

| How | Section |
|---|---|
| occurs | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf9b/7.2.2.8/) |
| uses (unit record) | pf1a [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/pf1a/7.1.3/) |
| uses (unit record) | v4f1 [§7.1.3 Bitwise tricks and techniques](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/works/v4f1/7.1.3/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/discrete-dissection/) | (observed) | pf9b:7.2.2.8 p.21 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc9b-ps-gz)) |
| ← required by | [Discrete dissections](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/discrete-dissection/) | (observed) | pf9b:7.2.2.8 p.21 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc9b-ps-gz)) |
| ← required by | [Surroundedness tree of a bitmap's components](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/concepts/surroundedness-tree/) | (observed) | pf1a p.41 (white components are rookwise connected) ([fasc1a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/sources/#src-fasc1a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/msc2020/) | [`05C40`](https://zbmath.org/classification/?q=cc%3A05C40) Connectivity | broader external class | (provisional) | code and label 'Connectivity' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a connectivity notion on a grid graph (pf9b 7.2.2.8 p.21) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/msc2020/) | [`05B50`](https://zbmath.org/classification/?q=cc%3A05B50) Polyominoes | related | (provisional) | code and label 'Polyominoes' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: pieces of discrete dissections are polyomino-like cell sets (pf9b p.21) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003640` | related | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Paths and connectivity problems' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: connectivity problems |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/wikidata/) | [`Q7199712`](https://www.wikidata.org/wiki/Q7199712) | broader external class | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Pixel connectivity' is about Q7199712 ('Pixel connectivity') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: pixel connectivity covers 4-connectivity (edge-adjacent, rookwise) and 8-connectivity (kingwise), the contrast pf9b p.21 draws |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-114/classifications/wikipedia/) | `en:Pixel connectivity` | broader external class | (provisional) | article title confirmed as the enwiki sitelink of Q7199712 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q7199712 |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
