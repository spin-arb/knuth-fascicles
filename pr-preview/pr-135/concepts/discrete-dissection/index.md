# Discrete dissections

> Cut one pixel shape into a few pieces that reassemble into another, e.g. a square into two smaller squares.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/discrete-dissection/

Concept `discrete-dissection`, type problem.

# Discrete dissections

Cut one pixel shape into a few pieces that reassemble into another, e.g. a square into two smaller squares.

- **Record**: `discrete-dissection` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/discrete-dissection.toml))
- **Type**: problem

## Where it is treated

| How | Section |
|---|---|
| defined | pf9b [§7.2.2.8 A potpourri of puzzles](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/works/pf9b/7.2.2.8/) |
| occurs | `pf9b:7.2.2.8:ex-89` (no unit record yet) |
| occurs | `pf9b:7.2.2.8:ex-95` (no unit record yet) |
| occurs | `pf9b:7.2.2.8:ex-96` (no unit record yet) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → requires | [Rookwise connectivity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/rookwise-connectivity/) | (observed) | pf9b:7.2.2.8 p.21 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9b-ps-gz)) |
| → exemplifies | [Backtrack programming](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/backtracking/) | (observed) | programs.html entry BACK-DISSECT ([programs.html](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-programs-html)) |
| → requires | [Maximum bipartite matching](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/bipartite-matching/) | (provisional) | pf9b p.19 margin index hints: bipartite matching |
| ← approached by | [Dancing links](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/dancing-links/) | (observed) | read on pf9b ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9b-ps-gz), sha256 d8ebee21…) p.20: the five dissection cases that need it use a rudimentary bipartite matching algorithm, such as dancing links (second reading 2026-12-08, [`research/crosswalk/pf5c-facets-second-reader`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/pf5c-facets-second-reader); first reading: pf9b p.20 margin index hints: dancing links) |
| ← approached by | [Rookwise connectivity](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/concepts/rookwise-connectivity/) | (observed) | pf9b:7.2.2.8 p.21 ([fasc9b.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/sources/#src-fasc9b-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [wikidata-oeis-7-2-2-backtracking](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/research/crosswalk/wikidata-oeis-7-2-2-backtracking/) | `research/crosswalk/wikidata-oeis-7-2-2-backtracking/` | 5 observation, 1 obstruction | 7 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/classifications/msc2020/) | [`52C20`](https://zbmath.org/classification/?q=cc%3A52C20) Tilings in \(2\) dimensions (aspects of discrete geometry) | related | (provisional) | classification judgement; verify against a pinned MSC2020 file |
| [Wikidata](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/classifications/wikidata/) | [`Q5282744`](https://www.wikidata.org/wiki/Q5282744) | close match | (provisional) | Wikidata item 'dissection puzzle' (tiling puzzle where a set of pieces can be assembled in different ways to produce two or more distinct geometric shapes), enwiki sitelink en:Dissection_puzzle, fetched from Special:EntityData rev 2537694473 2026-12-08T00:39:59Z ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); match strength is a classification judgement: the item is the dissection puzzle (pieces reassembled into another shape); the record is its pixel form |
| [Wikipedia](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-135/classifications/wikipedia/) | [`en:Dissection_puzzle`](https://en.wikipedia.org/wiki/Dissection_puzzle) | close match | (provisional) | enwiki sitelink of Wikidata Q5282744 ([`research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json`](https://github.com/spin-arb/knuth-fascicles/blob/master/research/crosswalk/wikidata-oeis-7-2-2-backtracking/data/items-20261208.json)); same match as the item: the item is the dissection puzzle (pieces reassembled into another shape); the record is its pixel form |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
