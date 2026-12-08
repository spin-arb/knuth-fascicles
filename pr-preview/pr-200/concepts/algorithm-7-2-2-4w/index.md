# Algorithm 7.2.2.4W (Warnsdorf's rule)

> A greedy heuristic that extends a path by moving to a neighbour of least remaining degree, optionally toward target vertices.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/algorithm-7-2-2-4w/

Concept `algorithm-7-2-2-4w`, type algorithm.

# Algorithm 7.2.2.4W (Warnsdorf's rule)

A greedy heuristic that extends a path by moving to a neighbour of least remaining degree, optionally toward target vertices.

- **Record**: `algorithm-7-2-2-4w` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/algorithm-7-2-2-4w.toml))
- **Type**: algorithm

## Where it is treated

| How | Section |
|---|---|
| defined | `pf8a:7.2.2.4:alg-W` (no unit record yet) |
| defines (unit record) | pf8a [§7.2.2.4 Hamiltonian paths and cycles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/works/pf8a/7.2.2.4/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Knight's tour](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/knights-tour/) | (observed) | pf8a:7.2.2.4 p.6 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc8a-ps-gz)) subsection 'A greedy heuristic' |
| → solves | [Hamiltonian path and cycle problems](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/hamiltonian-cycle-problem/) | (provisional) | pf8a:7.2.2.4 pp.7-8 ([fasc8a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-fasc8a-ps-gz)): a heuristic whose path is only 'hopefully' Hamiltonian (p.7) and which can fail (p.8); 'solves' is our reading |
| → implements | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/concepts/backtracking/) | (provisional) | programs.html entry BACK-WARNSDORF ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/sources/#src-programs-html)) and pf8a:7.2.2.4 p.iv pair W with that program; but the printed steps W1-W7 (p.7) make one greedy pass in linear time with no backtracking, so the relation holds of the program's name, not of Algorithm W as printed (second reading 2026-12-07) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [facetless-first-placements: log](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/research/crosswalk/facetless-first-placements/) | `research/crosswalk/facetless-first-placements/` | – | 1 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`05C45`](https://zbmath.org/classification/?q=cc%3A05C45) Eulerian and Hamiltonian graphs | broader external class | (observed) | code and label 'Eulerian and Hamiltonian graphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.7: finds a path that is hopefully Hamiltonian; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`68T20`](https://zbmath.org/classification/?q=cc%3A68T20) Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.) | related | (observed) | code and label 'Problem solving in the context of artificial intelligence (heuristics, search strategies, etc.)' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.8: greedy rule; p.8 says it can fail; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (observed) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…); basis read on pf8a p.6: devised for knight's tours; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/acm-ccs-2012/) | `10010147.10010178.10010205.10010207` | related | (observed) | concept 'Computing methodologies → Artificial intelligence → Search methodologies → Discrete space search' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…); basis read on pf8a p.7: heuristic discrete search; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikidata/) | [`Q12524`](https://www.wikidata.org/wiki/Q12524) | related | (observed) | item Q12524 labelled knight's tour (enwiki 'Knight's tour'; [`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)) in the saved Wikidata Query Service answer; basis read on pf8a p.6: the puzzle the rule was devised for; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-200/classifications/wikipedia/) | `en:Knight's tour` | related | (observed) | article title is the enwiki sitelink of Q12524 ([`research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/facetless-first-placements/data/wikidata-enwiki-titles-2026-12-07.json)); basis read on pf8a p.6: enwiki sitelink of Q12524; match strength is a classification judgement, agreed by a second reader (second reading 2026-12-07, [`research/crosswalk/pf8a-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf8a-second-reader)) |
