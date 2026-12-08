# McGregor graph (map of Gardner's 1975 April Fool hoax)

> A planar map (Fig. 33) that Martin Gardner's April 1975 column claimed needs five colours; it is 4-colourable, and SAT solvers found a 4-colouring using one colour only 7 times.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/mcgregor-graph/

Concept `mcgregor-graph`, type mathematical-object.

# McGregor graph (map of Gardner's 1975 April Fool hoax)

A planar map (Fig. 33) that Martin Gardner's April 1975 column claimed needs five colours; it is 4-colourable, and SAT solvers found a 4-colouring using one colour only 7 times.

- **Record**: `mcgregor-graph` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/mcgregor-graph.toml))
- **Type**: mathematical-object
- **Aliases**: McGregor map

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### What it is

- **definition** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 7 (draft pagination); observed): Fig. 33: the McGregor graph of order 10, regions labelled by two-digit hexadecimal codes; 110 vertices (regions) and 324 edges (adjacencies).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.7

### Results

- **theorem** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 7 (draft pagination); observed): The map is 4-colourable (a colouring is in answer 18). R. Bryant found in 2010 a 4-colouring in which one colour is used only 7 times; it is unique and yields an explicit 4-colouring of the McGregor graphs of every order n \>= 3 (exercises 17, 18).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.7

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 7 (draft pagination); observed): Colouring clauses (15)-(16) with d = 4: 1406 clauses on 440 variables. C(110,8) = 409,705,619,895 eight-region subsets, of which 74,792,876,790 are independent sets.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.7

### History

- **history** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/), p. 7 (draft pagination); observed): Martin Gardner, Scientific American 232,4 (April 1975), 126-130, reported that the map needs five colours, refuting the four-colour conjecture, among other spoof 'discoveries' of 1974; it was an April Fool, and the Four Color Theorem was proved in 1976.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz) p.7

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → exemplifies | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-coloring/) | (observed) | pf6a p.7 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |
| → exemplifies | [Graph colouring as SAT](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/concepts/graph-coloring-clauses/) | (observed) | pf6a p.7 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C15`](https://zbmath.org/classification/?q=cc%3A05C15) Coloring of graphs and hypergraphs | broader external class | (provisional) | code and label 'Coloring of graphs and hypergraphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`05C10`](https://zbmath.org/classification/?q=cc%3A05C10) | related | (provisional) | code and label 'Planar graphs; geometric and topological aspects of graph theory' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-203/classifications/msc2020/) | [`00A08`](https://zbmath.org/classification/?q=cc%3A00A08) Recreational mathematics | related | (provisional) | code and label 'Recreational mathematics' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
