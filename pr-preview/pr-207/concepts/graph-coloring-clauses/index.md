# Graph colouring as SAT

> Encode d-colourability of a graph with nd variables v_j ('vertex v has colour j'): a clause per vertex requiring some colour and a binary clause per edge and colour forbidding equal colours; at-most-one-colour clauses are optional.

Source page: https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-coloring-clauses/

Concept `graph-coloring-clauses`, type technique.

# Graph colouring as SAT

Encode d-colourability of a graph with nd variables v_j ('vertex v has colour j'): a clause per vertex requiring some colour and a binary clause per edge and colour forbidding equal colours; at-most-one-colour clauses are optional.

- **Record**: `graph-coloring-clauses` ([TOML](https://github.com/spin-arb/knuth-fascicles/blob/master/inventory/concepts/graph-coloring-clauses.toml))
- **Type**: technique
- **Aliases**: coloring clauses

## Content

Statements in the inventory's own words and notation, each located on a page of its source and carrying its standing and evidence. Formulas and numbers are stated exactly; prose, steps and exercises are summarised, never transcribed.

### How it works

- **construction** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): Variables v_j for v in V and 1 \<= j \<= d; clauses (15) v_1 v ... v v_d for every vertex and (16) ~u_j v ~v_j for every edge u - v and every colour j.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.6

### Results

- **formula** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 6 (draft pagination); observed): The n C(d,2) exclusion clauses (17) ~v_i v ~v_j are optional: a solution giving v several colours yields several legal colourings (exercise 14).
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.6

### Cost and measurements

- **data** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 7 (draft pagination); observed): McGregor's graph of order 10 (110 vertices, 324 edges) with d = 4 gives 110 + 4\*324 = 1406 clauses on 440 variables, quickly solved by a modern SAT solver.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.7

### Examples

- **example** ([pf6a](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/) [§7.2.2.2](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/), p. 7 (draft pagination); observed): Extra constraints extend the encoding, e.g. bounding how many regions receive one colour (Bryant 2010; exercise 17), using cardinality-constraint clauses.
  Evidence: [fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz) p.7

## Where it is treated

| How | Section |
|---|---|
| defined | pf6a [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/pf6a/7.2.2.2/) |
| defined | v4f6 [§7.2.2.2 Satisfiability](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/works/v4f6/7.2.2.2/) |

## Neighbourhood

| Relation | Concept | Standing | Evidence |
|---|---|---|---|
| → applied-to | [Graph coloring](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/graph-coloring/) | (observed) | pf6a p.6 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| → reduces-to | [Satisfiability (SAT)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/satisfiability-problem/) | (observed) | pf6a p.6 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← approached by | [Cardinality constraints as clauses (Sinz and Bailleux-Boufkhad encodings)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/cardinality-constraint-clauses/) | (observed) | pf6a p.8: McGregor colour-count limit ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |
| ← exemplified by | [McGregor graph (map of Gardner's 1975 April Fool hoax)](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/concepts/mcgregor-graph/) | (observed) | pf6a p.7 ([fasc6a.ps.gz](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/sources/#src-fasc6a-ps-gz)) |

Outgoing relations (→) are recorded in this concept's record; incoming ones (←) in the other concept's. Dashed lines in the diagram are provisional.

## Research

Investigations whose working records this concept's record cites as evidence: their findings, checks and executable tools. They are independent research, kept apart from Knuth's text and from the canonical records.

| Investigation | Record | Findings | Tools |
|---|---|---|---|
| [pf6a-sat-applications](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/research/inventory/pf6a-sat-applications/) | `research/inventory/pf6a-sat-applications/` | 5  | 3 |

## Classifications

| Scheme | Code | Match | Standing | Evidence |
|---|---|---|---|---|
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`05C15`](https://zbmath.org/classification/?q=cc%3A05C15) Coloring of graphs and hypergraphs | broader external class | (provisional) | code and label 'Coloring of graphs and hypergraphs' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [MSC2020](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/msc2020/) | [`68R07`](https://zbmath.org/classification/?q=cc%3A68R07) Computational aspects of satisfiability | broader external class | (provisional) | code and label 'Computational aspects of satisfiability' read in MSC_2020.csv (msc2020.org, sha256 f7c889354c20…, fetched 2026-12-08, digest checked); match strength is a classification judgement |
| [ACM CCS 2012](https://spin-arb.github.io/knuth-fascicles/pr-preview/pr-207/classifications/acm-ccs-2012/) | `10002950.10003624.10003633.10003639` | broader external class | (provisional) | concept 'Mathematics of computing → Discrete mathematics → Graph theory → Graph coloring' read in the ACM CCS 2012 SKOS file (dl.acm.org, sha256 49f791172553…, fetched 2026-12-08, digest checked); match strength is a classification judgement |

A provisional mapping is a classification judgement not yet checked against the authority's pinned file; its link is offered for checking, not as a verified entry.
