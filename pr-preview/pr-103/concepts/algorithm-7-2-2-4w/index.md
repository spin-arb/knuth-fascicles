# Algorithm 7.2.2.4W (Warnsdorf's rule)

> A greedy heuristic that extends a path by moving to a neighbour of least remaining degree, optionally toward target vertices.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/algorithm-7-2-2-4w/

Concept `algorithm-7-2-2-4w`, type algorithm.

# Algorithm 7.2.2.4W (Warnsdorf's rule)

A greedy heuristic that extends a path by moving to a neighbour of least remaining degree, optionally toward target vertices.

- **Record**: `algorithm-7-2-2-4w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4w.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-W` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4 p.6 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) subsection 'A greedy heuristic' |
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/hamiltonian-cycle-problem/) | (provisional) | pf8a:7.2.2.4 p.7 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) heuristic: may fail to find a path |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/concepts/backtracking/) | (observed) | programs.html entry BACK-WARNSDORF ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-programs-html)) and pf8a:7.2.2.4 p.iv ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/sources/#src-fasc8a-ps-gz)) preface pairs W with BACK-WARNSDORF |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (provisional) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a heuristic for Hamiltonian paths and knight's tours (pf8a 7.2.2.4 pp.6-7) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (provisional) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: a greedy heuristic that may fail (pf8a p.7) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (provisional) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, 2026-12-07); placement is a classification judgement: applied to knight's tours |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010207` | related | (provisional) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Discrete space search' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, 2026-12-07); match strength is a classification judgement: heuristic discrete-space search |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikidata/) | [`Q12524`](https://www.wikidata.org/wiki/Q12524) | related | (provisional) | Wikidata Query Service 2026-12-07: the English Wikipedia article 'Knight's tour' is about Q12524 ('knight's tour') ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: the puzzle the rule was devised for; no separate Wikidata item for Warnsdorf's rule found (entity search, data/wikidata-entitysearch-2026-12-07.json) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-103/classifications/wikipedia/) | `en:Knight's tour` | related | (provisional) | article title confirmed as the enwiki sitelink of Q12524 by the Wikidata Query Service, 2026-12-07 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); match strength is a judgement: enwiki sitelink of Q12524; the rule is treated there in a section, not its own article |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
